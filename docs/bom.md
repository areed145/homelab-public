# Bill of materials

Everything at both homes: what's installed, what's bought and waiting, and what's still to buy. Prices were checked in late November and early December 2026 and move often. Phones, laptops and tablets aren't listed. Individual bulbs, sensors and sprinkler zones are counted, not named.

Pictures come from the makers' sites and are there to show what each thing looks like; items without a specific model have an icon instead. The rack itself, with everything in place, is on the [weekend home](houses/weekend-house.md#rack) page.

!!! tip "If you're starting from scratch"
    You don't need all of this. The [minimum viable version](#minimum-viable-version) at the bottom lists the core pieces.

## Weekend home (the hub)

### Network and rack

| Qty | Item | Role | Price |
| --- | --- | --- | --- |
| 1 | ![](assets/products/tecmojo-20u.jpg){ .bom-thumb loading=lazy } Tecmojo 20U open-frame network rack | Holds everything | owned |
| 1 | :material-router-network:{ .bom-icon } Fiber router from the ISP | Bridge mode, Wi-Fi off | ISP |
| 1 | ![](assets/products/eero-max-7.jpg){ .bom-thumb loading=lazy } [eero](platform/network.md) Max 7 | Router, Wi-Fi 7, Thread border router | owned |
| 1 | ![](assets/products/eero-pro-6.jpg){ .bom-thumb loading=lazy } eero Pro 6 | Mesh node, Thread border router | owned |
| 1 | ![](assets/products/tl-sg1024s.jpg){ .bom-thumb loading=lazy } TP-Link TL-SG1024S | 24-port unmanaged gigabit switch | owned |
| 1 | :material-ethernet:{ .bom-icon } 24-port patch panel | In-rack devices only | owned |
| 1 | :material-air-filter:{ .bom-icon } Vent panel, brush panel | Airflow and cable tidy | owned |
| 1 | ![](assets/products/ac-infinity-fan.jpg){ .bom-thumb loading=lazy } AC Infinity rack fan (1U) | Cooling | owned |
| 1 | ![](assets/products/raspberry-pi-4.jpg){ .bom-thumb loading=lazy } 5× Raspberry Pi 1U mount | Pis in the rack | owned |
| 1 | ![](assets/products/cyberpower-ups.jpg){ .bom-thumb loading=lazy } CyberPower CP1500PFCRM2U | 2U pure-sine UPS, USB to the Proxmox host | owned |
| 1 | ![](assets/products/anker-solix.jpg){ .bom-thumb loading=lazy } Anker SOLIX power station | Wall → SOLIX → UPS, for long outages | owned |

### Compute and storage

| Qty | Item | Role | Price |
| --- | --- | --- | --- |
| 1 | ![](assets/products/nuc-15-pro.jpg){ .bom-thumb loading=lazy } **ASUS NUC 15 Pro Slim** barebone, Core Ultra 5 225H (RNUC15CRKU50000U) | The Proxmox host since Dec 12, 2026 (replaced the NUC 7) | $519 |
| 1 | ![](assets/products/crucial-ddr5.jpg){ .bom-thumb loading=lazy } Crucial 32 GB DDR5-5600 SO-DIMM (CT32G56C46S5) | NUC 15 memory; second slot free for 64 GB | $585 (RAM prices were high) |
| 1 | ![](assets/products/samsung-990-pro.jpg){ .bom-thumb loading=lazy } Samsung 990 Pro 1 TB M.2 2280 (MZ-V9P1T0B/AM) | NUC 15 boot and VM disk (ZFS) | $248 |
| 1 | ![](assets/products/uctronics-mount.jpg){ .bom-thumb loading=lazy } UCTRONICS 19" 1U NUC rack mount | Test-fit; not listed for the NUC 15 | $40 |
| 1 | ![](assets/products/nuc-7.jpg){ .bom-thumb loading=lazy } Intel NUC 7 (NUC7i5BNK: i5-7260U, 16 GB DDR4, 500 GB M.2 SATA) | Old Proxmox host, retired Dec 12, 2026; now at the [main home](houses/main-house.md), with 32 GB | owned |
| 1 | ![](assets/products/mac-mini.jpg){ .bom-thumb loading=lazy } Mac mini (M4, 16 GB, 256 GB) | Admin station, backup [Tailscale](platform/remote-access.md) route, Time Machine, local AI | owned |
| 2 | ![](assets/products/jetkvm.jpg){ .bom-thumb loading=lazy } JetKVM | Remote screen, keyboard and BIOS for the NUC and the Mac mini | owned |
| 1 | ![](assets/products/ugreen-dxp2800.jpg){ .bom-thumb loading=lazy }![](assets/products/toshiba-n300.jpg){ .bom-thumb loading=lazy } UGREEN DXP2800 NAS + Toshiba N300 8 TB | Backups, Time Machine; bay 2 free for a mirror | owned |
| 5 | ![](assets/products/raspberry-pi-4.jpg){ .bom-thumb loading=lazy } Raspberry Pi (4) | DNS ×2, radio ×2, one spare | owned |

**NUC 15 total:** $1,391.62.

### Hubs and devices

| Qty | Item | Notes |
| --- | --- | --- |
| 1 | ![](assets/products/hue-bridge.jpg){ .bom-thumb loading=lazy } Philips Hue Bridge + ~25 innr and Hue bulbs | Paired straight to [Apple Home](automation/apple-home.md) and to HA (local) |
| 1 | ![](assets/products/tempest.jpg){ .bom-thumb loading=lazy } [Tempest](data/weather.md) weather station + hub | Local UDP into HA, plus a cloud cross-check |
| 1 | ![](assets/products/abode-iota.jpg){ .bom-thumb loading=lazy } Abode alarm hub, door and motion sensors, key fob | HA integration |
| 1 | ![](assets/products/eufy-homebase-3.jpg){ .bom-thumb loading=lazy }![](assets/products/eufy-solocam-e42.jpg){ .bom-thumb loading=lazy } [eufy](data/cameras.md) HomeBase 3 + SoloCam E42, Indoor Cam S350, E30, C120 | Local storage, no subscription |
| 1 | ![](assets/products/rachio-3.jpg){ .bom-thumb loading=lazy }![](assets/products/rachio-hose.jpg){ .bom-thumb loading=lazy } Rachio 3 (8 zones) | The hose timer died in Dec 2026 |
| 2 | ![](assets/products/ecobee.jpg){ .bom-thumb loading=lazy } ecobee thermostats + 5 room sensors | |
| 1 | ![](assets/products/yale-lock.jpg){ .bom-thumb loading=lazy } Yale lock | Apple Home direct |
| 1 | ![](assets/products/eve-water-guard.jpg){ .bom-thumb loading=lazy } Eve Water Guard | Garage leak sensor (Thread) |
| 5 / 2 | ![](assets/products/homepod-mini.jpg){ .bom-thumb loading=lazy }![](assets/products/apple-tv.jpg){ .bom-thumb loading=lazy } HomePods / Apple TVs | Home hubs |
| — | ![](assets/products/sonos.jpg){ .bom-thumb loading=lazy } Sonos, TVs | |
| 1 | ![](assets/products/roku-streambar.jpg){ .bom-thumb loading=lazy } TCL 75" Roku TV + Roku Streambar Pro + 4 Roku wireless speakers | Surround via the Streambar |
| 1 | ![](assets/products/vocolinc.jpg){ .bom-thumb loading=lazy } VOCOlinc humidifier | |
| 1 | ![](assets/products/nest-protect.jpg){ .bom-thumb loading=lazy } Nest Protect | Stays on Google Home (no supported integration) |

### Bought, waiting to install

| Qty | Item | Replaces | Price |
| --- | --- | --- | --- |
| 3 | ![](assets/products/eve-energy.jpg){ .bom-thumb loading=lazy } [Eve Energy](https://www.evehome.com/en-us/eve-energy) (Matter over Thread, metering) | Wemo Mini plugs | ~$95–110 for 3 |
| 10 | ![](assets/products/tapo-s505.jpg){ .bom-thumb loading=lazy } [Tapo S505](https://www.tapo.com/us/product/smart-switch/tapo-s505/) Matter wall switch (single-pole, needs neutral) | Meross switches (6 used, 4 spare) | ~$54–72 for 10 |
| 2 | ![](assets/products/wiim-mini.jpg){ .bom-thumb loading=lazy } [WiiM Mini](https://www.wiimhome.com/wiimmini/overview) | AirPort Express, Belkin Soundform | ~$89 each |
| 1 | ![](assets/products/govee-pathway.jpg){ .bom-thumb loading=lazy } Govee Outdoor Cylinder Pathway Lights, 8-pack (Matter) | New | |
| 1 | ![](assets/products/emporia-vue-3.jpg){ .bom-thumb loading=lazy } [Emporia Vue 3](https://www.emporiaenergy.com/), 16 sensors | New: whole-house and per-circuit energy (needs an electrician) | ~$199 |
| 1 | ![](assets/products/adsbx-blue.jpg){ .bom-thumb loading=lazy } [ADSBexchange Blue SDR](https://store.adsbexchange.com/) (1090 MHz, amp + filter) | New: [ADS-B](extras/radio.md) on radio1 | $49.99 |
| 1 | ![](assets/products/adsbx-antenna.jpg){ .bom-thumb loading=lazy } ADSBexchange 5.5 dBi 1090/978 antenna (N female) | New | $44.95 |
| 2 | ![](assets/products/nooelec-smart.jpg){ .bom-thumb loading=lazy } [Nooelec NESDR SMArt v5](https://www.nooelec.com/store/sdr/sdr-receivers/smart.html) | New: APRS and 433 MHz on radio2 | ~$38–44 each |

### Ordered, on the way (Dec 13, 2026)

| Qty | Item | For | Price | Arrives |
| --- | --- | --- | --- | --- |
| 1 | :material-antenna:{ .bom-icon } Tram pre-tuned 2 m/70 cm dual-band base antenna (black fiberglass) | [APRS](extras/radio.md) iGate on radio2 | $78.99 | Thu Dec 17 |
| 1 | :material-cable-data:{ .bom-icon } RG-8 coax, 25 ft, PL-259 male/male | The 2 m antenna | $28.99 | Tue Dec 15 |
| 2 | :material-cable-data:{ .bom-icon } SMA male to SO-239 pigtail, RG316, 6 in | The 2 m coax to the SDR stick (one spare) | $14.99 for 2 | Dec 30–Jan 2 |
| 1 | :material-cable-data:{ .bom-icon } N male to SMA male low-loss coax (LMR-240 class), 25 ft | The 1090/978 antenna to the ADS-B stick | $17.96 | Tue Dec 15 |
| 1 | :material-flash-alert:{ .bom-icon } N female/female bulkhead lightning arrestor (90 V gas tube, DC–3 GHz) | The 1090 line, if that antenna goes outside | $17.99 | Tue Dec 15 |
| 1 | :material-power-plug:{ .bom-icon } Anker PowerPort 6 (60 W, 6× USB-A) | Powers the micro-USB Pis from one outlet | $29.99 | Sun Dec 13 |
| 5 | :material-usb:{ .bom-icon } Right-angle USB-A to micro-USB cables, 9 in | Pi power from that charger | $5.40 for 5 | Tue Dec 15 |

### Still to buy

| Qty | Item | Why | Price |
| --- | --- | --- | --- |
| 1 | ![](assets/products/ratgdo32.jpg){ .bom-thumb loading=lazy } [ratgdo32](https://paulwieland.github.io/ratgdo) (ESPHome) | Replaces MyQ; check the opener isn't Security+ 3.0 first | ~$68 |
| 1 | ![](assets/products/tapo-p400m.jpg){ .bom-thumb loading=lazy } Tapo P400M outdoor plug (optional) | Replaces a Meross outdoor plug | ~$29 |
| 1 | :material-harddisk:{ .bom-icon } 1 TB M.2 **2242** NVMe (optional) | Mirror the NUC 15's ZFS disk | ~$230 |
| 1 | ![](assets/products/crucial-ddr5.jpg){ .bom-thumb loading=lazy } Second 32 GB DDR5 SO-DIMM (optional) | 64 GB, once prices ease | |
| 1 | ![](assets/products/adsbx-orange.jpg){ .bom-thumb loading=lazy } ADSBexchange Orange SDR (optional) | 978 MHz UAT on radio1 | $34.99 |
| — | :material-cable-data:{ .bom-icon } A 2 m arrestor and an N male/male jumper for the 1090 arrestor (only if an antenna goes outside), an SMA splitter (optional) | Radio | ~$30–50 |

### Retiring

- ~~Homebridge Pi~~: retired Dec 12, 2026; the Pi 4 is now the ADS-B receiver
- 3 Wemo Mini plugs, 6 Meross wall switches, a Meross outdoor plug
- AirPort Express and Belkin Soundform
- MyQ hub
- ~~An old Pi-hole Pi~~: switched off Dec 12, 2026; reflashed as the APRS iGate

## Main home

### Have

| Qty | Item | Notes |
| --- | --- | --- |
| 1 | :material-router-network:{ .bom-icon } ISP fiber gateway | Bridge mode, Wi-Fi off |
| 1 + 1 | ![](assets/products/eero-max-7.jpg){ .bom-thumb loading=lazy } eero Max 7 + eero Beacon | Router and mesh; the Beacon gives the outdoor lights' Wi-Fi a stronger signal |
| 1 | ![](assets/products/tecmojo-20u.jpg){ .bom-thumb loading=lazy } Tecmojo 12U open-frame rack with 2 shelves | ~10U usable |
| 1 | ![](assets/products/apple-homeview.jpg){ .bom-thumb loading=lazy } Apple HomeView | Kitchen; third home hub |
| 1 + 1 | ![](assets/products/apple-tv.jpg){ .bom-thumb loading=lazy }![](assets/products/homepod-mini.jpg){ .bom-thumb loading=lazy } Apple TV, HomePod mini | Home hubs, Thread border routers |
| 1 | ![](assets/products/ecobee.jpg){ .bom-thumb loading=lazy } ecobee thermostat + 3 room sensors | |
| 1 | ![](assets/products/rachio-3.jpg){ .bom-thumb loading=lazy } Rachio 3 (8 zones) | |
| 1 | ![](assets/products/roku-streambar.jpg){ .bom-thumb loading=lazy } TCL Roku TV + Roku Streambar Pro; outdoor TV + Roku Soundbar | |
| 1 | ![](assets/products/eufy-solocam-e42.jpg){ .bom-thumb loading=lazy } eufy camera | Shed |
| 1 | :material-cctv:{ .bom-icon } Reolink TrackMix WiFi | The [Sky Cam](data/sky-cam.md), on the shed |
| 1 | :material-chip:{ .bom-icon } Raspberry Pi 5 (2 GB) with a PoE HAT | In the shed; runs the Sky Cam's tracker |
| 1 | ![](assets/products/adsbx-blue.jpg){ .bom-thumb loading=lazy } [ADSBexchange Blue SDR](https://store.adsbexchange.com/) | The Sky Cam's ADS-B receiver, on that Pi |
| 1 | ![](assets/products/tempest.jpg){ .bom-thumb loading=lazy } Tempest weather station + hub | Hub moves into the rack |
| 2 | ![](assets/products/pura.jpg){ .bom-thumb loading=lazy } Pura diffusers | Stay in their own app |
| 1 | ![](assets/products/govee-permanent.jpg){ .bom-thumb loading=lazy } Govee Permanent Outdoor Lights Pro, 200 ft (Matter) | Eaves |
| 1 | ![](assets/products/nuc-7.jpg){ .bom-thumb loading=lazy } Intel NUC 7 (32 GB, with a second 16 GB DDR4 stick added here) | From the weekend home (retired there Dec 12, 2026); reset in place here and running Proxmox with the HA VM since Dec 13 |

### To buy

| Qty | Item | Price |
| --- | --- | --- |
| 3 | ![](assets/products/eve-water-guard.jpg){ .bom-thumb loading=lazy } [Eve Water Guard](https://www.evehome.com/en-us/eve-water-guard) (Thread, 2 m sensing cable, siren): water heater, washer, kitchen sink | ~$100 each |
| 1 | :material-switch:{ .bom-icon } 8–16-port unmanaged switch (1U) | model to pick |
| 1 | :material-ethernet:{ .bom-icon } 12-port patch panel (1U) | model to pick |
| 1 | :material-power-socket-us:{ .bom-icon } Rack power strip (1U) | model to pick |
| 1 | :material-battery-charging-high:{ .bom-icon } 2U rack UPS **with USB** (check the rack's depth) | model to pick |
| — | :material-cable-data:{ .bom-icon } Patch cables and labels | |

The original plan was a [Home Assistant](automation/home-assistant.md) Green here (~$130). Reusing the NUC 7 instead gives the same Proxmox setup as the weekend home, so the same scripts and habits work, and Proxmox can back the whole VM up.

## Minimum viable version

If you want the core of this at one home:

| Item | Why | Price |
| --- | --- | --- |
| ![](assets/products/nuc-15-pro.jpg){ .bom-thumb loading=lazy } A small PC with 16–32 GB RAM and an NVMe SSD (a used NUC is fine) | Proxmox: Home Assistant + [InfluxDB](data/grafana.md) + Grafana | varies |
| ![](assets/products/cyberpower-ups.jpg){ .bom-thumb loading=lazy } A UPS with USB | Clean shutdowns, power-out alerts | varies |
| ![](assets/products/ugreen-dxp2800.jpg){ .bom-thumb loading=lazy } A 2-bay NAS + one large CMR drive | Local backups | varies |
| :material-cloud-upload:{ .bom-icon } [Backblaze B2](platform/backups.md) | Off-site backups | under $1/month |
| :material-vpn:{ .bom-icon } Tailscale (free) | Remote access with no open ports | $0 |
| ![](assets/products/jetkvm.jpg){ .bom-thumb loading=lazy } A JetKVM (optional, if the house isn't where you live) | Remote screen and BIOS | $70 |
| :material-cellphone-screenshot:{ .bom-icon } Screenshots and setup-code photos of Apple Home | Enough to rebuild Apple Home by hand | $0 |
