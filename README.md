# Home Assistant Add-ons: The unofficial repository

Add-ons for Home Assistant, allow you to extend the functionality around your Home Assistant setup. 

## Installation

Adding this add-ons repository to your Home Assistant instance is
pretty easy. Follow [the official instructions][third-party-addons] on the
website of Home Assistant, and use the following URL:

```txt
https://github.com/designer-living/ha-addons
```

Or add it in one click:

[![Open your Home Assistant instance and show the add repository dialog with this repository URL pre-filled.](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fdesigner-living%2Fha-addons)


## Add-ons provided by this repository

- **[NGINX Home Assistant SSL proxy](/nginx_proxy/README.md)**

    Sets up an SSL proxy with NGINX and redirects traffic from port 80 to 443. Forked from the official repo with additional configuration options.

- **[Alexa Generic RTSP Doorbell](/alexa_rtsp_doorbell/README.md)**

    Set up a Generic RTSP Camera and a binary sensor to get video notifications to Amazon devices that support live view. Eg. Echo Show.

- **[HEOS Link Bridge](/heos_link_bridge/README.md)**

    Control a non Denon/Marantz amplifier from the HEOS app: a HEOS Link's power, source and volume commands are passed to a Home Assistant media player.

[third-party-addons]: https://www.home-assistant.io/common-tasks/os#installing-a-third-party-add-on-repository
