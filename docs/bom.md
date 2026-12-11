# Bill of materials

Everything at both houses: what's installed, what's bought and waiting, and what's still to buy. Prices were checked in late November and early December 2026 and move often. Phones, laptops and tablets aren't listed. Individual bulbs, sensors and sprinkler zones are counted, not named.

!!! tip "If you're starting from scratch"
    You don't need all of this. The [minimum viable version](#minimum-viable-version) at the bottom lists the core pieces.

## Weekend house (the hub)

### Network and rack

| Qty | Item | Role | Price |
| --- | --- | --- | --- |
| 1 | Tecmojo 20U open-frame network rack | Holds everything | owned |
| 1 | Fiber router from the ISP | Bridge mode, Wi-Fi off | ISP |
| 1 | eero Max 7 | Router, Wi-Fi 7, Thread border router | owned |
| 1 | eero Pro 6 | Mesh node, Thread border router | owned |
| 1 | TP-Link TL-SG1024S | 24-port unmanaged gigabit switch | owned |
| 1 | 24-port patch panel | In-rack devices only | owned |
| 1 | Vent panel, brush panel | Airflow and cable tidy | owned |
| 1 | AC Infinity rack fan (1U) | Cooling | owned |
| 1 | 5× Raspberry Pi 1U mount | Pis in the rack | owned |
| 1 | CyberPower CP1500PFCRM2U | 2U pure-sine UPS, USB to the Proxmox host | owned |
| 1 | Anker SOLIX power station | Wall → SOLIX → UPS, for long outages | owned |

### Compute and storage

| Qty | Item | Role | Price |
| --- | --- | --- | --- |
| 1 | **ASUS NUC 15 Pro Slim** barebone, Core Ultra 5 225H (RNUC15CRKU50000U) | New Proxmox host (replaces the NUC 7) | $519 |
| 1 | Crucial 32 GB DDR5-5600 SO-DIMM (CT32G56C46S5) | NUC 15 memory; second slot free for 64 GB | $585 (RAM prices were high) |
| 1 | Samsung 990 Pro 1 TB M.2 2280 (MZ-V9P1T0B/AM) | NUC 15 boot and VM disk (ZFS) | $248 |
| 1 | UCTRONICS 19" 1U NUC rack mount | Test-fit; not listed for the NUC 15 | $40 |
| 1 | Intel NUC 7 (NUC7i5BNK: i5-7260U, 16 GB DDR4, 500 GB M.2 SATA) | Old Proxmox host; moves to the main house | owned |
| 1 | Mac mini (M4, 16 GB, 256 GB) | Admin station, backup Tailscale route, Time Machine, local AI | owned |
| 2 | JetKVM | Remote screen, keyboard and BIOS for the NUC and the Mac mini | owned |
| 1 | UGREEN DXP2800 NAS + Toshiba N300 8 TB | Backups, Time Machine; bay 2 free for a mirror | owned |
| 5 | Raspberry Pi (4) | DNS ×2, radio ×2, one spare | owned |

**NUC 15 total:** $1,391.62.

### Hubs and devices

| Qty | Item | Notes |
| --- | --- | --- |
| 1 | Philips Hue Bridge + ~25 innr and Hue bulbs | Paired straight to Apple Home and to HA (local) |
| 1 | Tempest weather station + hub | Local UDP into HA, plus a cloud cross-check |
| 1 | Abode alarm hub, door and motion sensors, key fob | HA integration |
| 1 | eufy HomeBase 3 + SoloCam E42, Indoor Cam S350, E30, C120 | Local storage, no subscription |
| 1 | Rachio 3 (8 zones) + hose timer and its Wi-Fi hub | |
| 2 | ecobee thermostats + 5 room sensors | |
| 1 | Yale lock | Apple Home direct |
| 1 | Eve Water Guard | Garage leak sensor (Thread) |
| 5 / 3 | HomePods / Apple TVs | Home hubs |
| — | Sonos, TVs | |
| 1 | TCL 75" Roku TV + Roku Streambar Pro + 4 Roku wireless speakers | Surround via the Streambar |
| 1 | VOCOlinc humidifier | |
| 1 | Nest Protect | Stays on Google Home (no supported integration) |

### Bought, waiting to install

| Qty | Item | Replaces | Price |
| --- | --- | --- | --- |
| 3 | [Eve Energy](https://www.evehome.com/en-us/eve-energy) (Matter over Thread, metering) | Wemo Mini plugs | ~$95–110 for 3 |
| 10 | [Tapo S505](https://www.tapo.com/us/product/smart-switch/tapo-s505/) Matter wall switch (single-pole, needs neutral) | Meross switches (6 used, 4 spare) | ~$54–72 for 10 |
| 2 | [WiiM Mini](https://www.wiimhome.com/wiimmini/overview) | AirPort Express, Belkin Soundform | ~$89 each |
| 1 | Govee Outdoor Cylinder Pathway Lights, 8-pack (Matter) | New | |
| 1 | [Emporia Vue 3](https://www.emporiaenergy.com/), 16 sensors | New: whole-house and per-circuit energy (needs an electrician) | ~$199 |
| 1 | [ADSBexchange Blue SDR](https://store.adsbexchange.com/) (1090 MHz, amp + filter) | New: ADS-B on radio1 | $49.99 |
| 1 | ADSBexchange 5.5 dBi 1090/978 antenna (N female) | New | $44.95 |
| 2 | [Nooelec NESDR SMArt v5](https://www.nooelec.com/store/sdr/sdr-receivers/smart.html) | New: APRS and 433 MHz on radio2 | ~$38–44 each |

### Still to buy

| Qty | Item | Why | Price |
| --- | --- | --- | --- |
| 1 | [ratgdo32](https://paulwieland.github.io/ratgdo) (ESPHome) | Replaces MyQ; check the opener isn't Security+ 3.0 first | ~$68 |
| 1 | Controller for HomeKit Pro (iPhone app) | Apple Home backup and restore | ~$9 |
| 1 | Yale lock batteries | | ~$10 |
| 1 | Tapo P400M outdoor plug (optional) | Replaces a Meross outdoor plug | ~$29 |
| 1 | 1 TB M.2 **2242** NVMe (optional) | Mirror the NUC 15's ZFS disk | ~$230 |
| 1 | Second 32 GB DDR5 SO-DIMM (optional) | 64 GB, once prices ease | |
| 1 | ADSBexchange Orange SDR (optional) | 978 MHz UAT on radio1 | $34.99 |
| 1 | 2 m outdoor vertical antenna (optional) | APRS iGate | ~$50 |
| — | Coax (LMR-240/400), pigtails, lightning arrestors, an SMA splitter (optional) | Radio | ~$100–150 |

### Retiring

- Homebridge Pi (after its devices move to Apple Home and HA's HomeKit Bridge)
- 3 Wemo Mini plugs, 6 Meross wall switches, a Meross outdoor plug
- AirPort Express and Belkin Soundform
- MyQ hub
- An unused Pi-hole Pi (reflashed as DNS)

## Main house

### Have

| Qty | Item | Notes |
| --- | --- | --- |
| 1 | ISP fiber gateway | Bridge mode, Wi-Fi off |
| 1 + 1 | eero Pro + eero Beacon | Router and mesh |
| 1 | Tecmojo 12U open-frame rack with 2 shelves | ~10U usable |
| 1 | Apple HomeView | Kitchen; third home hub |
| 1 + 1 | Apple TV, HomePod mini | Home hubs, Thread border routers |
| 1 | ecobee thermostat + 3 room sensors | |
| 1 | Rachio 3 (8 zones) | |
| 1 | TCL Roku TV + Roku Streambar Pro; outdoor TV + Roku Soundbar | |
| 1 | eufy camera | Shed |
| 1 | Tempest weather station + hub | Hub moves into the rack |
| 2 | Pura diffusers | Stay in their own app |
| 1 | Govee Permanent Outdoor Lights Pro, 200 ft (Matter) | Eaves |
| 1 | Intel NUC 7 | Arrives from the weekend house after the swap |

### To buy

| Qty | Item | Price |
| --- | --- | --- |
| 3 | [Eve Water Guard](https://www.evehome.com/en-us/eve-water-guard) (Thread, 2 m sensing cable, siren): water heater, washer, kitchen sink | ~$100 each |
| 1 | 8–16-port unmanaged switch (1U) | model to pick |
| 1 | 12-port patch panel (1U) | model to pick |
| 1 | Rack power strip (1U) | model to pick |
| 1 | 2U rack UPS **with USB** (check the rack's depth) | model to pick |
| — | Patch cables and labels | |

The original plan was a Home Assistant Green here (~$130). Reusing the NUC 7 instead gives the same Proxmox setup as the weekend house, so the same scripts and habits work, and Proxmox can back the whole VM up.

## Minimum viable version

If you want the core of this at one house:

| Item | Why | Price |
| --- | --- | --- |
| A small PC with 16–32 GB RAM and an NVMe SSD (a used NUC is fine) | Proxmox: Home Assistant + InfluxDB + Grafana | varies |
| A UPS with USB | Clean shutdowns, power-out alerts | varies |
| A 2-bay NAS + one large CMR drive | Local backups | varies |
| Backblaze B2 | Off-site backups | under $1/month |
| Tailscale (free) | Remote access with no open ports | $0 |
| A JetKVM (optional, if the house isn't where you live) | Remote screen and BIOS | $70 |
| Controller for HomeKit Pro | Apple Home backups | $9 |
