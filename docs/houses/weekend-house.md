# Weekend home (the hub)

The weekend home has the bigger rack and runs everything that's shared: [Home Assistant](../automation/home-assistant.md) for this house, [InfluxDB](../data/grafana.md) and Grafana for both homes, a NAS for backups, DNS, radio receivers and a small web stack.

## Rack

A 20U Tecmojo open-frame rack, front view, top to bottom.

<div class="grid" markdown>

```mermaid
block-beta
  columns 4
  t1["eero Max 7<br/>router"] t2["eufy HomeBase 3"] t3["Abode hub"] t4["UGREEN DXP2800<br/>NAS"]
  space:4
  u1["1U · Vent panel"]:4
  u2["2U · CyberPower CP1500PFCRM2U UPS"]:4
  u3["1U · 24-port patch panel (in-rack only)"]:4
  u4["1U · TP-Link TL-SG1024S 24-port switch"]:4
  u5["Shelf · Fiber router (bridge mode)"]:4
  u6["1U · AC Infinity fan · temperature display"]:4
  u7["1U · 5× Raspberry Pi mount<br/>radio1 · radio2 · dns1 · dns2 (later) · spare"]:4
  u8["1U · Brush panel"]:4
  s1["JetKVM"] s2["NUC<br/>Proxmox"] s3["Mac mini"] s4["JetKVM"]
  h1["Tempest hub"] h2["Rachio<br/>hose timer hub"] h3["Hue Bridge"]:2
  f1["Floor · Anker SOLIX power station<br/>wall → SOLIX → UPS → rack"]:4

  class t1,u3,u4,u5 net
  class t2 top
  class t3 top
  class t4 storage
  class u2,f1 power
  class u1,u8 blank
  class u6 cool
  class u7,s1,s2,s3,s4 compute
  class h1,h2,h3 hub
  classDef top fill:#ffb74d,stroke:#e65100,color:#263238
  classDef net fill:#90caf9,stroke:#0d47a1,color:#263238
  classDef storage fill:#80cbc4,stroke:#004d40,color:#263238
  classDef power fill:#a5d6a7,stroke:#1b5e20,color:#263238
  classDef blank fill:#cfd8dc,stroke:#455a64,color:#263238
  classDef cool fill:#b2ebf2,stroke:#00838f,color:#263238
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#263238
  classDef hub fill:#ffe082,stroke:#e65100,color:#263238
```

![The weekend home's rack](../assets/rack-front.jpg){ loading=lazy }

</div>

The same, as a table. On top of the rack sit the [eero](../platform/network.md) router, the camera base station, the alarm hub and the NAS.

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

**Out-of-band access:** a JetKVM on the NUC (its only remote screen and BIOS) and another on the Mac mini (to type the FileVault password after a power cut). JetKVM Cloud, with 2FA, is the break-glass path if both [Tailscale](../platform/remote-access.md) routes are down.

## Compute and storage

| Box | What it does |
| --- | --- |
| **Proxmox NUC** | VM 100: Home Assistant OS. CT 110: InfluxDB 2. CT 111: Grafana (behind nginx) and the [entity service](../data/entities.md). CT 112: the web container (Docker Compose, [Cloudflare Tunnel](../platform/public-access.md), the [digest](../data/digests.md)). Nightly backups of every guest to the NAS. |
| **UGREEN DXP2800 NAS** | One 8 TB Toshiba N300 (bay 2 empty). Shares for Proxmox and HA backups and Time Machine; [Backrest](../platform/backups.md) copies the backup shares to B2; Glances reports its stats to HA. |
| **Mac mini (M4, 16 GB)** | Admin station, backup Tailscale subnet router, Time Machine client, and a candidate for local AI (Ollama). |
| **Raspberry Pis ×5** | Two are [radio](../extras/radio.md) receivers since Dec 12, 2026 (`radio1` ADS-B, `radio2` APRS iGate); two become `dns1`/`dns2` (AdGuard Home) once there's another power supply (a 6-port USB charger is on the way); one is the spare. |

The NUC 7 (i5-7260U, 16 GB) turned out to be the bottleneck once the web apps moved in, so a NUC 15 Pro Slim (Core Ultra 5 225H, 32 GB, 1 TB NVMe on ZFS) replaced it on Dec 12, 2026. The NUC 7 went to the [main home](main-house.md) the same day. See [Moving to a new Proxmox host](../runbooks/host-swap.md).

## Hubs and devices

- **Lighting:** Hue Bridge (Ethernet) with about 25 innr and Hue bulbs. Paired straight to [Apple Home](../automation/apple-home.md) and to HA.
- **Climate:** two ecobee thermostats with five room sensors.
- **Security:** Abode alarm hub with door and motion sensors; Yale lock (Apple Home direct); [eufy](../data/cameras.md) HomeBase 3 with four cameras.
- **Water:** Rachio 3 (8 zones); an Eve Water Guard leak sensor in the garage.
- **Weather:** [Tempest](../data/weather.md) station and hub.
- **Media:** Sonos, Apple TVs, a TCL Roku TV with Roku Streambar Pro and four Roku wireless speakers; WiiM Minis replacing an AirPort Express and a Belkin Soundform.
- **Home hubs and Thread:** five HomePods and two Apple TVs (the HomePods are also media players in HA); three eeros are also Thread border routers.
- **Power:** a UPS behind a power station; an Emporia Vue 3 energy monitor is bought but waiting on an electrician.
- **Stays on its own app:** a Nest Protect smoke/CO alarm (no supported integration).

## What's done and what's left

The full checklist is the [weekend home runbook](../runbooks/weekend-house.md).

- [x] 1 Prep and backups
- [x] 2 Proxmox on the NUC
- [x] 3 Tailscale remote access
- [x] 4 Home Assistant
- [x] 5 Backups and power (with a tested restore)
- [ ] 6 Integrations and Apple Home: Homebridge retired and Hue in Apple Home over Matter (Dec 12); the Apple TVs' PINs need a visit
- [ ] 7 DNS Pis (monitoring and GitHub alerts are done; the Pis wait on a power supply, ordered Dec 13)
- [x] 8 Off-site backup to B2 (a few hardening items left)
- [ ] 9 Device swaps (parts bought)
- [x] 10 InfluxDB and Grafana
- [x] Web apps moved in from a paid host, behind Cloudflare
- [x] Push-to-deploy, entity service, Cloudflare Access, camera pictures in the digest
- [x] Move to the NUC 15 (Dec 12, 2026)
- [x] Radio: ADS-B and an APRS iGate into InfluxDB and Grafana (Dec 12, 2026; antennas still to come)
