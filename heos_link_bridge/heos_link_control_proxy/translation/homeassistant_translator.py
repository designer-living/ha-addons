from typing import Any

from heos_link_control_proxy.messages import PowerMessage, VolumeMessage, SourceMessage
from heos_link_control_proxy.translation.translation import Translator


class HaTranslator(Translator):

    def __init__(self, ha_source="HEOS"):
        self.ha_source = ha_source

    def to_power(self, message: Any) -> PowerMessage:
        power = message.get("state", "off")
        return PowerMessage(
            power == "on"
        )

    def to_volume(self, message: Any) -> VolumeMessage:
        volume = message.get("attributes", {}).get("volume_level", 0.0)
        return VolumeMessage(
            int(volume * 100)
        )

    def to_source(self, message: Any) -> SourceMessage:
        source = self.ha_source
        return SourceMessage(
            source
        )

    def from_power(self, power: PowerMessage) -> Any:
        service = "turn_off"
        if power.power:
            service = "turn_on"

        return {
            "domain": "media_player",
            "service": service,
            "service_data": {
            }
        }

    def from_source(self, source: SourceMessage) -> Any:
        return {
            "domain": "media_player",
            "service": "select_source",
            "service_data": {
                "source": self.ha_source
            }
        }

    def from_volume(self, volume: VolumeMessage) -> Any:
        return {
            "domain": "media_player",
            "service": "volume_set",
            "service_data": {
                "volume_level": volume.volume / 100
            }
        }
