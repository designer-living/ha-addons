# Home Assistant App: HEOS Link Bridge

Control a non Denon/Marantz amplifier from the HEOS app.

![Supports aarch64 Architecture][aarch64-shield] ![Supports amd64 Architecture][amd64-shield] ![Supports armhf Architecture][armhf-shield] ![Supports armv7 Architecture][armv7-shield] ![Supports i386 Architecture][i386-shield]

## About

A Denon HEOS Link can control a Denon/Marantz receiver over the network: power it on, switch it
to the input the Link is plugged into, and set its volume. This app speaks the receiver side of
that protocol on TCP port 23 and turns each command into a call on a Home Assistant
`media_player`, so the same controls work for any amplifier Home Assistant can drive.

See [DOCS.md](DOCS.md) for configuration.

[aarch64-shield]: https://img.shields.io/badge/aarch64-yes-green.svg
[amd64-shield]: https://img.shields.io/badge/amd64-yes-green.svg
[armhf-shield]: https://img.shields.io/badge/armhf-yes-green.svg
[armv7-shield]: https://img.shields.io/badge/armv7-yes-green.svg
[i386-shield]: https://img.shields.io/badge/i386-yes-green.svg
