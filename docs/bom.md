# Bill of materials

Everything at both homes: what's installed, what's bought and waiting, and what's still to buy. Prices were checked in late November and early December 2026 and move often. Phones, laptops and tablets aren't listed. Individual bulbs, sensors and sprinkler zones are counted, not named.

Pictures come from the makers' and retailers' sites and are there to show what each thing looks like. The rack itself, with everything in place, is on the [weekend home](houses/weekend-house.md#rack) page.

!!! tip "If you're starting from scratch"
    You don't need all of this. The [minimum viable version](#minimum-viable-version) at the bottom lists the core pieces.

## Weekend home (the hub)

### Network and rack

<div class="bom-gallery">
<figure class="bom-pic"><img src="https://dlcdnwebimgs.asus.com/gain/be4f450f-0080-45d6-bad6-81171ebff654//w184" alt="ASUS NUC 15 Pro Slim" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>ASUS NUC 15 Pro Slim</strong><br>Proxmox host</figcaption></figure>
<figure class="bom-pic"><img src="https://www.bhphotovideo.com/images/fb/samsung_mz_v9p1t0b_am_1tb_990_pro_pcie_1726547.jpg" alt="Samsung 990 Pro" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Samsung 990 Pro</strong><br>Boot and VM disk</figcaption></figure>
<figure class="bom-pic"><img src="https://www.apple.com/v/mac-mini/specs/a/images/meta/mac-mini__dvce2jrm11w2_og.jpg?202406250225" alt="Mac mini" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Mac mini</strong><br>Admin station</figcaption></figure>
<figure class="bom-pic"><img src="https://jetkvm.com/assets/jetkvm-DxPWUPOO.jpeg" alt="JetKVM" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>JetKVM</strong><br>Remote screen and BIOS</figcaption></figure>
<figure class="bom-pic"><img src="https://c1.neweggimages.com/ProductImage/BR2DD25110715IJZ25B.jpg" alt="CyberPower CP1500PFCRM2U" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>CyberPower CP1500PFCRM2U</strong><br>2U UPS</figcaption></figure>
<figure class="bom-pic"><img src="https://contentful.prod.eero.com/contentful/o8zdilputr65/3zHZUw4QGUNo71Mn0BSgDc/32ea429492ea535ed9695f4b90c6703f/Hero_Small_Fallback.webp" alt="eero Max 7" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>eero Max 7</strong><br>Router, Thread</figcaption></figure>
<figure class="bom-pic"><img src="https://static.tp-link.com/TL-SG1024S(UN)1_large_1506507697035r.jpg" alt="TP-Link TL-SG1024S" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>TP-Link TL-SG1024S</strong><br>24-port switch</figcaption></figure>
</div>

| Qty | Item | Role | Price |
| --- | --- | --- | --- |
| 1 | Tecmojo 20U open-frame network rack | Holds everything | owned |
| 1 | Fiber router from the ISP | Bridge mode, Wi-Fi off | ISP |
| 1 | [eero](platform/network.md) Max 7 | Router, Wi-Fi 7, Thread border router | owned |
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
| 1 | Intel NUC 7 (NUC7i5BNK: i5-7260U, 16 GB DDR4, 500 GB M.2 SATA) | Old Proxmox host; moves to the [main home](houses/main-house.md) | owned |
| 1 | Mac mini (M4, 16 GB, 256 GB) | Admin station, backup [Tailscale](platform/remote-access.md) route, Time Machine, local AI | owned |
| 2 | JetKVM | Remote screen, keyboard and BIOS for the NUC and the Mac mini | owned |
| 1 | UGREEN DXP2800 NAS + Toshiba N300 8 TB | Backups, Time Machine; bay 2 free for a mirror | owned |
| 5 | Raspberry Pi (4) | DNS ×2, radio ×2, one spare | owned |

**NUC 15 total:** $1,391.62.

### Hubs and devices

<div class="bom-gallery">
<figure class="bom-pic"><img src="https://www.assets.signify.com/is/image/Signify/046677458478-929001180603-Hue-Bridge-v2-NAM-RTP-Award" alt="Philips Hue Bridge" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Philips Hue Bridge</strong><br>Lights</figcaption></figure>
<figure class="bom-pic"><img src="https://cdn.shopify.com/s/files/1/0012/8512/8294/files/Shopify-white-background_7e208657-7859-4ce3-9849-0af3e72ad353.png?v=1764036862&width=600" alt="Tempest weather station" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Tempest</strong><br>Weather station</figcaption></figure>
<figure class="bom-pic"><img src="https://cdn.sanity.io/images/1d0v1es1/production/72ba868ae16160209b615321abd91ae32069e405-2400x1670.png" alt="Rachio 3" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Rachio 3</strong><br>Sprinklers</figcaption></figure>
<figure class="bom-pic"><img src="https://images.ctfassets.net/a3qyhfznts9y/tAhx9GbLSgvREJlzikx3U/67ac2db737af000f102a095ba0c3544c/Smart_Thermostat_Premium_-_US.png" alt="ecobee" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>ecobee</strong><br>Thermostats</figcaption></figure>
<figure class="bom-pic"><img src="https://www.evehome.com/sites/default/files/social_media/sm-eve-water-guard.jpg" alt="Eve Water Guard" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Eve Water Guard</strong><br>Leak sensor</figcaption></figure>
</div>

| Qty | Item | Notes |
| --- | --- | --- |
| 1 | Philips Hue Bridge + ~25 innr and Hue bulbs | Paired straight to [Apple Home](automation/apple-home.md) and to HA (local) |
| 1 | [Tempest](data/weather.md) weather station + hub | Local UDP into HA, plus a cloud cross-check |
| 1 | Abode alarm hub, door and motion sensors, key fob | HA integration |
| 1 | [eufy](data/cameras.md) HomeBase 3 + SoloCam E42, Indoor Cam S350, E30, C120 | Local storage, no subscription |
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

<div class="bom-gallery">
<figure class="bom-pic"><img src="https://www.evehome.com/sites/default/files/social_media/sm-eve-energy-family.png" alt="Eve Energy" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Eve Energy</strong><br>Matter plugs</figcaption></figure>
<figure class="bom-pic"><img src="https://static.tp-link.com/upload/image-line/Tapo-S500_normal_20221228061503u.jpg" alt="Tapo S505" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Tapo S505</strong><br>Matter wall switch (S500 shown)</figcaption></figure>
<figure class="bom-pic"><img src="https://www.wiimhome.com/assets/mini-hero-pc-XfbrneOd.webp" alt="WiiM Mini" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>WiiM Mini</strong><br>AirPlay audio</figcaption></figure>
<figure class="bom-pic"><img src="https://www.emporiaenergy.com/assets/images/home/Monitor_90_001-e1750099281248.webp" alt="Emporia Vue" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Emporia Vue</strong><br>Energy monitor</figcaption></figure>
<figure class="bom-pic"><img src="https://www.nooelec.com/store/media/wysiwyg/100700-small.png" alt="Nooelec NESDR SMArt" loading="lazy" referrerpolicy="no-referrer"><figcaption><strong>Nooelec NESDR SMArt</strong><br>SDR for radio2</figcaption></figure>
</div>

| Qty | Item | Replaces | Price |
| --- | --- | --- | --- |
| 3 | [Eve Energy](https://www.evehome.com/en-us/eve-energy) (Matter over Thread, metering) | Wemo Mini plugs | ~$95–110 for 3 |
| 10 | [Tapo S505](https://www.tapo.com/us/product/smart-switch/tapo-s505/) Matter wall switch (single-pole, needs neutral) | Meross switches (6 used, 4 spare) | ~$54–72 for 10 |
| 2 | [WiiM Mini](https://www.wiimhome.com/wiimmini/overview) | AirPort Express, Belkin Soundform | ~$89 each |
| 1 | Govee Outdoor Cylinder Pathway Lights, 8-pack (Matter) | New | |
| 1 | [Emporia Vue 3](https://www.emporiaenergy.com/), 16 sensors | New: whole-house and per-circuit energy (needs an electrician) | ~$199 |
| 1 | [ADSBexchange Blue SDR](https://store.adsbexchange.com/) (1090 MHz, amp + filter) | New: [ADS-B](extras/radio.md) on radio1 | $49.99 |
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

## Main home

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
| 1 | Intel NUC 7 | Arrives from the weekend home after the swap |

### To buy

| Qty | Item | Price |
| --- | --- | --- |
| 3 | [Eve Water Guard](https://www.evehome.com/en-us/eve-water-guard) (Thread, 2 m sensing cable, siren): water heater, washer, kitchen sink | ~$100 each |
| 1 | 8–16-port unmanaged switch (1U) | model to pick |
| 1 | 12-port patch panel (1U) | model to pick |
| 1 | Rack power strip (1U) | model to pick |
| 1 | 2U rack UPS **with USB** (check the rack's depth) | model to pick |
| — | Patch cables and labels | |

The original plan was a [Home Assistant](automation/home-assistant.md) Green here (~$130). Reusing the NUC 7 instead gives the same Proxmox setup as the weekend home, so the same scripts and habits work, and Proxmox can back the whole VM up.

## Minimum viable version

If you want the core of this at one home:

| Item | Why | Price |
| --- | --- | --- |
| A small PC with 16–32 GB RAM and an NVMe SSD (a used NUC is fine) | Proxmox: Home Assistant + [InfluxDB](data/grafana.md) + Grafana | varies |
| A UPS with USB | Clean shutdowns, power-out alerts | varies |
| A 2-bay NAS + one large CMR drive | Local backups | varies |
| [Backblaze B2](platform/backups.md) | Off-site backups | under $1/month |
| Tailscale (free) | Remote access with no open ports | $0 |
| A JetKVM (optional, if the house isn't where you live) | Remote screen and BIOS | $70 |
| Controller for HomeKit Pro | Apple Home backups | $9 |
