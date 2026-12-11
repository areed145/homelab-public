# Weekend house (the hub)

The weekend house has the bigger rack and runs everything that's shared: Home Assistant for this house, InfluxDB and Grafana for both houses, a NAS for backups, DNS, radio receivers and a small web stack.

## Rack, top to bottom

A 20U open-frame rack in a small room. On top of the rack sit the eero router, the camera base station, the alarm hub and the NAS.

| Position | Device |
| --- | --- |
| 1U | Vent panel |
| 2U | CyberPower CP1500PFCRM2U UPS (USB to the Proxmox host) |
| 1U | 24-port patch panel (in-rack devices only) |
| 1U | TP-Link TL-SG1024S 24-port unmanaged switch |
| Shelf | Fiber router (bridge mode, Wi-Fi off) |
| 1U | AC Infinity rack fan |
| 1U | 5× Raspberry Pi mount |
| 1U | Brush panel |
| Shelf | JetKVM, Proxmox NUC, Mac mini, JetKVM |
| Shelf | Weather station hub, hose timer hub, Hue Bridge |
| Floor | Anker SOLIX power station |

**Power:** wall → Anker SOLIX power station → CyberPower UPS → rack. The UPS's USB cable goes to the Proxmox host, which runs NUT: it shuts itself down cleanly at low battery, Home Assistant reads load and runtime, and the NAS follows as a network UPS client.

**Out-of-band access:** a JetKVM on the NUC (its only remote screen and BIOS) and another on the Mac mini (to type the FileVault password after a power cut). JetKVM Cloud, with 2FA, is the break-glass path if both Tailscale routes are down.

## Compute and storage

| Box | What it does |
| --- | --- |
| **Proxmox NUC** | VM 100: Home Assistant OS. CT 110: InfluxDB 2. CT 111: Grafana (behind nginx) and the [entity service](../data/entities.md). CT 112: the web container (Docker Compose, Cloudflare Tunnel, the [digest](../data/digests.md)). Nightly backups of every guest to the NAS. |
| **UGREEN DXP2800 NAS** | One 8 TB Toshiba N300 (bay 2 empty). Shares for Proxmox and HA backups and Time Machine; Backrest copies the backup shares to B2; Glances reports its stats to HA. |
| **Mac mini (M4, 16 GB)** | Admin station, backup Tailscale subnet router, Time Machine client, and a candidate for local AI (Ollama). |
| **Raspberry Pis ×5** | Two become `dns1`/`dns2` (AdGuard Home); the rest are for [radio](../extras/radio.md); one is kept as a spare. |

The NUC 7 (i5-7260U, 16 GB) turned out to be the bottleneck once the web apps moved in, so it's being replaced by a NUC 15 Pro Slim (Core Ultra 5 225H, 32 GB, 1 TB NVMe on ZFS) and the NUC 7 moves to the main house. See [Moving to a new Proxmox host](../runbooks/host-swap.md).

## Hubs and devices

- **Lighting:** Hue Bridge (Ethernet) with about 25 innr and Hue bulbs. Paired straight to Apple Home and to HA.
- **Climate:** two ecobee thermostats with five room sensors.
- **Security:** Abode alarm hub with door and motion sensors; Yale lock (Apple Home direct); eufy HomeBase 3 with four cameras.
- **Water:** Rachio 3 (8 zones) plus a hose timer; an Eve Water Guard leak sensor in the garage.
- **Weather:** Tempest station and hub.
- **Media:** Sonos, Apple TVs, a TCL Roku TV with Roku Streambar Pro and four Roku wireless speakers; WiiM Minis replacing an AirPort Express and a Belkin Soundform.
- **Home hubs and Thread:** five HomePods and three Apple TVs; three eeros are also Thread border routers.
- **Power:** a UPS behind a power station; an Emporia Vue 3 energy monitor is bought but waiting on an electrician.
- **Stays on its own app:** a Nest Protect smoke/CO alarm (no supported integration).

## What's done and what's left

The full checklist is the [weekend house runbook](../runbooks/weekend-house.md).

- [x] 1 Prep and backups
- [x] 2 Proxmox on the NUC
- [x] 3 Tailscale remote access
- [x] 4 Home Assistant
- [x] 5 Backups and power (with a tested restore)
- [ ] 6 Integrations and Apple Home: done remotely; Hue pairing, HomeKit Bridge codes and retiring Homebridge need a visit
- [ ] 7 DNS Pis (monitoring and GitHub alerts are done)
- [x] 8 Off-site backup to B2 (a few hardening items left)
- [ ] 9 Device swaps (parts bought)
- [x] 10 InfluxDB and Grafana
- [x] Web apps moved in from a paid host, behind Cloudflare
- [x] Push-to-deploy, entity service, Cloudflare Access, camera pictures in the digest
- [ ] Move to the NUC 15 (parts arrived; next visit)
