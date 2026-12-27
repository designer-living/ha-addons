

DEFAULT_HEOS_SOURCE = "CD"
DEFAULT_NON_HEOS_SOURCE = "TV"

DEFAULT_HA_SOURCE = "HEOS"
DEFAULT_NON_HA_SOURCE = "TV"


class VolumeMessage:

    def __init__(self, volume: int):
        self.volume = volume


class PowerMessage:

    def __init__(self, power: bool):
        self.power = power


class SourceMessage:

    def __init__(self, source: str):
        self.source = source

    def to_ha_source(self, heos_source, ha_source, non_ha_source=None):
        if self.source == heos_source:
            return SourceMessage(ha_source)
        else:
            if non_ha_source is None:
                return SourceMessage(DEFAULT_NON_HA_SOURCE)
            else:
                return SourceMessage(non_ha_source)

    def to_heos_source(self, ha_source, heos_source, non_heos_source=None):
        if self.source == ha_source:
            return SourceMessage(heos_source)
        else:
            if non_heos_source is None:
                return SourceMessage(DEFAULT_NON_HEOS_SOURCE)
            else:
                return SourceMessage(non_heos_source)
