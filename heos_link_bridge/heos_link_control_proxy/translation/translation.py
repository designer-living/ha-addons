from abc import ABC
from typing import Any

from heos_link_control_proxy.messages import VolumeMessage, SourceMessage, PowerMessage


class Translator(ABC):

    def to_volume(self, message: Any) -> VolumeMessage:
        """
        Converts the incoming data to a VolumeMessage
        """
        raise NotImplemented()

    def to_source(self, message: Any) -> SourceMessage:
        """
        Converts the incoming data to a VolumeMessage
        """
        raise NotImplemented()

    def to_power(self, message: Any) -> PowerMessage:
        """
        Converts the incoming data to a VolumeMessage
        """
        raise NotImplemented()

    def from_volume(self, volume: VolumeMessage) -> Any:
        """
        Converts the VolumeMessage
        """
        raise NotImplemented()

    def from_source(self, source: SourceMessage) -> Any:
        """
        Converts the SourceMessage
        """
        raise NotImplemented()

    def from_power(self, power: PowerMessage) -> Any:
        """
        Converts the power message
        """
        raise NotImplemented()
