# InfluxDB and Grafana

Both run as **Proxmox containers**, not Home Assistant add-ons, so history never bloats HA's backups and survives an HA rebuild. One InfluxDB and one Grafana serve both houses.

## InfluxDB 2

| Bucket | Written by | Notes |
| --- | --- | --- |
| `homeassistant` | Weekend house HA | Every state change, filtered by an include/exclude list |
| `homeassistant_1h` | An hourly downsampling task | Long-range charts stay fast |
| `proxmox` | Proxmox's built-in metric server | Per-guest CPU, memory, disk, network |
| `main` | Main house HA, over Tailscale | |
| `adsb`, `aprs` | Telegraf and a small Python logger on the radio Pis | Planned |

**Tokens:** one write token per writer, one read token for Grafana, and a separate **read-only** token for the digest. A setup script creates all of them and writes each straight into the service that uses it, without printing it.

## Grafana

- Data sources, alert rules and dashboards are **provisioned from the repo**. A Python script generates the dashboard JSON, and a timer on the Proxmox host pulls the repo and applies changes every 10 minutes (or immediately on push).
- **nginx in front** of Grafana adds a shared header (logo, links to the other services, Edit/Kiosk toggle) and kiosk view by default.
- **Custom panel plugins** in the repo: a topology map, a house timeline (with camera pictures on hover), a wind rose, a network graph and a treemap.
- **Signed in by Cloudflare Access** from outside (`auth.proxy` with the email header); open on the LAN and Tailscale.
- Anonymous access and public dashboards are off.

## Dashboards

Each shows both houses where both have the data.

| Dashboard | What |
| --- | --- |
| **Home** | Headline numbers for both houses and a link to every dashboard |
| **Weather** | Every Tempest sensor: temperature and humidity, pressure, wind, rain and lightning, sun and sky, day-by-day views, sunrise, sunset and the moon |
| **Climate** | Thermostats and room sensors, outdoor temperature, feels-like, dew point and wet bulb, HVAC runtime, camera battery temperatures |
| **Power** | The UPS, solar-charged batteries, every device battery with a replace-soon list and forecast; plugs and whole-house energy when installed |
| **Water** | Sprinkler zones, hose timer, rain at both houses; leak sensors when installed |
| **Timeline** | The alarm, camera detections and every motion, occupancy, door and lock sensor over 24 hours; who's home; motion by hour |
| **Live** | Every sensor's current state and when it changed, by room |
| **Device** | Everything about one thing (from the [entity service](entities.md)): maker, model, room, status, neighbours, every entity's history |
| **Device map** | Every thing as a network graph, coloured by connection, integration, room or status |
| **Topology** | A live map of every system, coloured by up/down |
| **Homelab** | Proxmox, HA and backups; the NAS (space, CPU, memory, temperature); the web apps |
| **Internet** | The router's own speed test every 6 hours, ping and outages |
| **Home Assistant** | HA's own health: load, database, automations, unavailable devices |
| **Media** | What's playing in each house |

!!! tip "Pace yourself"
    Turn on data collection right away so history builds. Build three or four dashboards you'll actually look at a couple of weeks later; leave the rest until you miss them.
