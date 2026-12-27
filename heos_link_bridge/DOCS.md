# HEOS Link Bridge

The app listens on TCP port 23 for the receiver-control commands a HEOS Link sends, and maps them
onto a Home Assistant `media_player`:

| HEOS Link command | Home Assistant action |
|---|---|
| Power (`ZM`) | `media_player.turn_on` / `turn_off` |
| Source (`SI`) | `media_player.select_source` with the configured HEOS source |
| Volume (`MV`) | `media_player.volume_set` |

Changes made on the amplifier in Home Assistant are reported back to the HEOS Link.

## Configuration

Add one entry to `heos_links` per HEOS Link. The app identifies each Link by the IP address it
connects from, so give every Link a fixed IP (a DHCP reservation).

```yaml
heos_links:
  - heos_link_ip: 192.168.1.210
    ha_media_player_entity_id: media_player.kitchen_amplifier
    ha_media_player_heos_source: HEOS
log_level: info
```

| Option | Required | Description |
|---|---|---|
| `heos_link_ip` | yes | IP address of the HEOS Link. |
| `ha_media_player_entity_id` | yes | The `media_player` this Link controls. |
| `ha_media_player_heos_source` | yes | The source on that `media_player` the Link is plugged into. |
| `ha_media_player_non_heos_source` | no | A source on the `media_player` the Link isn't plugged into. Defaults to `TV`; change it only if the Link is plugged into `TV`. |
| `heos_source` | no | The source the HEOS app selects. Defaults to `CD`. |
| `non_heos_source` | no | The source reported to HEOS while the amplifier is on another input. Defaults to `TV`. |
| `log_level` | no | `trace`, `debug`, `info`, `notice`, `warning`, `error` or `fatal`. |

## Network

Port 23 must stay mapped to 23 on the host: the HEOS Link connects to that port.
