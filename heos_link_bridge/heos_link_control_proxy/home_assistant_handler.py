import logging
from time import sleep
from typing import Dict, Any

from py_ha_ws_client.client import HomeAssistantWsClient

from heos_link_control_proxy.messages import VolumeMessage, PowerMessage, SourceMessage
from heos_link_control_proxy.translation.homeassistant_translator import HaTranslator


class HomeAssistantHandler:

    def __init__(self, client):
        self.client = client
        self.listener_list = {}
        self.last_state = {}
        self.translator = HaTranslator()

    def connect(self):
        while not self.client.connected():
            self.client.connect()
            sleep(1)

    def subscribe(self, entity_id, callback):
        logging.info(f"Subscribing to {entity_id}")
        state = self.client.get_state(entity_id)
        self.last_state[entity_id] = state
        self.client.subscribe_to_trigger(
            entity_id=entity_id,
            callback=self._callback,
        )
        self.listener_list[entity_id] = callback
        self._send_to_heos(entity_id, state, None)

    def _callback(self, entity_id, message):
        previous_state, new_state = self.extract_states(message)
        self.last_state[entity_id] = new_state
        self._send_to_heos(entity_id, new_state, previous_state)

    def _send_to_heos(self, entity_id, new_state, previous_state):
        if not new_state:
            logging.warning(f"No new state sent")
            return
        logging.info(f"Received update for {new_state.get('entity_id', 'Not Found')}")
        listener = self.listener_list.get(entity_id, None)
        if listener:

            old_volume = None
            old_power = None
            old_source = None

            if previous_state is not None:
                old_volume = self.translator.to_volume(previous_state)
                old_power = self.translator.to_power(previous_state)
                old_source = self.translator.to_source(previous_state)

            new_volume = self.translator.to_volume(new_state)
            new_power = self.translator.to_power(new_state)
            new_source = self.translator.to_source(new_state)

            if old_power and old_power.power != new_power.power:
                # Send Power message to client
                listener.send_power_message(new_power)

            if old_volume and old_volume.volume != new_volume.volume:
                # Send Volume message to client
                listener.send_volume_message(new_volume)

            if old_source and old_source.source != new_source.source:
                # Send Source message to client
                listener.send_source_message(new_source)

            # listener.send_ha_state_message(new_state, previous_state)

    def extract_states(self, event_message):
        trigger = event_message.get("event", {}).get("variables", {}).get("trigger", {})
        from_state = trigger.get("from_state", None)
        to_state = trigger.get("to_state", None)
        return from_state, to_state

    def set_current_volume(self, entity_id: str, volume: VolumeMessage):
        ha_message = self.translator.from_volume(volume)
        self._send_to_ha(entity_id, ha_message)

    def set_current_power(self, entity_id: str, power: PowerMessage):
        ha_message = self.translator.from_power(power)
        self._send_to_ha(entity_id, ha_message)

    def set_current_source(self, entity_id: str, source: SourceMessage):
        ha_message = self.translator.from_source(source)
        self._send_to_ha(entity_id, ha_message)

    def _send_to_ha(self, entity_id: str, ha_message):
        self.client.call_service(
            domain=ha_message['domain'],
            service=ha_message['service'],
            entity_id=entity_id,
            service_data=ha_message['service_data']
        )

    def get_current_volume(self, entity_id) -> VolumeMessage:
        state = self.last_state.get(entity_id, None)
        if state:
            return self.translator.to_volume(state)
        else:
            return VolumeMessage(0)

    def get_current_power(self, entity_id) -> PowerMessage:
        state = self.last_state.get(entity_id, None)
        if state:
            return self.translator.to_power(state)
        else:
            return PowerMessage(False)

    def get_current_source(self, entity_id) -> SourceMessage:
        state = self.last_state.get(entity_id, None)
        if state:
            return self.translator.to_source(state)
        else:
            return SourceMessage("Unknown")
