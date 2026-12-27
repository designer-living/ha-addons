# Changelog

## 0.1.0

- First release in the public `designer-living/ha-addons` repository.
- Removed the unused port 8000 mapping.
- Installs `heos-link-control-proxy` 0.5 from PyPI instead of carrying a copy of it.
- Drops `armhf` and `i386`: the library's `aiohttp` dependency has no prebuilt wheels for them.
