import logging
from typing import Any

from heos_link_control_proxy.messages import PowerMessage, VolumeMessage, SourceMessage
from heos_link_control_proxy.translation.translation import Translator


class HeosTranslator(Translator):

    encoding = "UTF-8"

    def __init__(self, heos_source="CD"):
        self.heos_source = heos_source

    def to_power(self, message: Any) -> PowerMessage:
        if message == "ZMON":
            return PowerMessage(True)
        elif message == "ZMOFF":
            return PowerMessage(False)
        else:
            logging.warning(f"Unexpected message {message}")

    def to_volume(self, message: Any) -> VolumeMessage:
        # Message like b'MV78\r'
        if message.startswith("MV"):
            vol = int(message.strip().strip("MV"))
            return VolumeMessage(vol)
        else:
            logging.warning(f"Unexpected message {message}")

    def to_source(self, message: Any) -> SourceMessage:
        if message.startswith("SI"):
            source = message.strip().strip("SI")
            return SourceMessage(self.heos_source)

        else:
            logging.warning(f"Unexpected message {message}")

    def from_power(self, power: PowerMessage) -> Any:
        if power.power:
            return self._to_bytearray("ZMON")
        else:
            return self._to_bytearray("ZMOFF")

    def from_source(self, source: SourceMessage) -> Any:
        return self._to_bytearray(f"SI{self.heos_source}")

    def from_volume(self, volume: VolumeMessage) -> Any:
        return self._to_bytearray(f"MV{volume.volume}")

    def _to_bytearray(self, message: str):
        return bytearray(message, self.encoding)
