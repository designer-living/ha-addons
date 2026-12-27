import asyncio
import logging

from heos_link_control_proxy.home_assistant_handler import HomeAssistantHandler
from heos_link_control_proxy.messages import VolumeMessage, SourceMessage, PowerMessage
from heos_link_control_proxy.translation.heos_translator import HeosTranslator


class HeosProtocol(asyncio.Protocol):

    ha_ws_client: HomeAssistantHandler

    def __init__(self, ha_ws_client, heos_link_to_ha_entity):
        self.ha_ws_client = ha_ws_client
        self.heos_link_to_ha_entity = heos_link_to_ha_entity
        self.translator = HeosTranslator()
        self.ha_entity_id = None
        self.heos_source = None
        self.non_heos_source = None
        self.ha_source = None
        self.non_ha_source = None
        self.transport = None
        self.peer_host = None

    def connection_made(self, transport):
        self.peer_host, peer_port = transport.get_extra_info('peername')
        logging.info(f"Client Connected: {self.peer_host}")
        self.transport = transport



        self.ha_entity_id = self._get_entity_id(self.peer_host)
        if self.ha_entity_id:
            self.heos_source = self._get_heos_source(self.peer_host)
            self.non_heos_source = self._get_non_heos_source(self.peer_host)
            self.ha_source = self._get_ha_source(self.peer_host)
            self.non_ha_source = self._get_non_ha_source(self.peer_host)
            self.ha_ws_client.subscribe(self.ha_entity_id, self)
        else:
            logging.warning(f"No config for {self.peer_host}")

    def data_received(self, data):
        try:
            messages = data.decode().split("\n")
            logging.info('Data received: {!r}'.format(messages))

            for message in messages:
                message = message.strip()

                if message.startswith("MV"):
                    # Vol request
                    vol_message = message.strip("MV")
                    if vol_message == "?":
                        v = self.ha_ws_client.get_current_volume(self.ha_entity_id)
                        v = self.translator.from_volume(v)
                        self._send_to_client(v)
                    else:
                        vol_message = self.translator.to_volume(message)
                        self.ha_ws_client.set_current_volume(self.ha_entity_id, vol_message)

                elif message.startswith("ZM"):
                    # Power request
                    source_message = message.strip("ZM")
                    if source_message == "?":
                        v = self.ha_ws_client.get_current_power(self.ha_entity_id)
                        v = self.translator.from_power(v)
                        self._send_to_client(v)
                    else:
                        source_message = self.translator.to_power(message)
                        self.ha_ws_client.set_current_power(self.ha_entity_id, source_message)

                elif message.startswith("SI"):
                    # Power request
                    source_message = message.strip("SI")
                    if source_message == "?":
                        logging.warning("Source request isn't implemented yet")
                    else:
                        source_message = self.translator.to_source(message)
                        source_message = source_message.to_ha_source(
                            self.heos_source,
                            self.ha_source,
                            self.non_ha_source
                        )
                        self.ha_ws_client.set_current_source(self.ha_entity_id, source_message)
                else:
                    logging.error(f"Unexpected message: {message}")

            # Translate into a command to send to HA
        except UnicodeDecodeError as e:
            logging.error(f"Error decoding {data} - {e}")

    def send_volume_message(self, volume_message: VolumeMessage):
        self._send_to_client(self.translator.from_volume(volume_message))

    def send_source_message(self, ha_source_message: SourceMessage):
        heos_source_message = ha_source_message.to_heos_source(
            self.ha_source,
            self.heos_source,
            self.non_heos_source
        )
        self._send_to_client(self.translator.from_source(heos_source_message))

    def send_power_message(self, power_message: PowerMessage):
        self._send_to_client(self.translator.from_power(power_message))

    def _send_to_client(self, message):
        if self.transport:
            logging.info('Send: {!r}'.format(message))
            self.transport.write(message)
        else:
            logging.info(f'Client disconnected: {self.peer_host}')

    def connection_lost(self, exc):
        logging.info(f"Lost connection from {self.peer_host}")
        # TODO unsubscribe WS Client? Or just keep subs open all the time?
        # self.ha_ws_client.unsubscribe(ha_entity_id)
        self.transport = None
        self.peer_host = None
        self.ha_entity_id = None

    def _get_entity_id(self, peer_host):
        return self.heos_link_to_ha_entity.get(peer_host, {}).get("entity_id", None)

    def _get_heos_source(self, peer_host):
        return self.heos_link_to_ha_entity.get(peer_host, {}).get("heos_source", None)

    def _get_non_heos_source(self, peer_host):
        return self.heos_link_to_ha_entity.get(peer_host, {}).get("non_heos_source", None)

    def _get_ha_source(self, peer_host):
        return self.heos_link_to_ha_entity.get(peer_host, {}).get("ha_source", None)

    def _get_non_ha_source(self, peer_host):
        return self.heos_link_to_ha_entity.get(peer_host, {}).get("non_ha_source", None)

