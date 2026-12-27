# Changelog

## 0.1.2

- `heos-link-control-proxy` 0.7: the power-on the HEOS Link sends when playback starts is passed to Home Assistant (it arrives bundled with source commands and was being dropped).

## 0.1.1

- `heos-link-control-proxy` 0.6: a HEOS Link asking for volume or power right after it connects gets the media player's real state instead of volume 0 / power off.

## 0.1.0

- First release in the public `designer-living/ha-addons` repository.
- Removed the unused port 8000 mapping.
- Installs `heos-link-control-proxy` 0.5 from PyPI instead of carrying a copy of it.
- Drops `armhf` and `i386`: the library's `aiohttp` dependency has no prebuilt wheels for them.
