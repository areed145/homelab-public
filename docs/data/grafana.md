# InfluxDB and Grafana

**What it's for:** one place to look at everything both homes measure, over days, months and years. [Home Assistant](../automation/home-assistant.md) keeps only about ten days of history and is built for controlling things, not for long charts. InfluxDB keeps every reading for good, and Grafana turns it into dashboards you can open on a phone, a laptop or a wall tablet.

Both run as **Proxmox containers**, not Home Assistant add-ons, so history never bloats HA's backups and survives an HA rebuild. One InfluxDB and one Grafana serve both homes.

## How it works

```mermaid
flowchart LR
  subgraph W["Weekend home"]
    HA1["Home Assistant"]:::ha
    PVE["Proxmox<br/>metric server"]:::compute
    RADIO["Radio Pis<br/>ADS-B · APRS"]:::compute
    ENT["Entity service"]:::svc
  end
  subgraph M["Main home"]
    HA2["Home Assistant"]:::ha
    SKY["Sky Cam tracker"]:::compute
  end
  HA1 -- "every state change" --> DB[("InfluxDB 2")]:::store
  PVE -- "CPU, memory, disk" --> DB
  RADIO -- "ADS-B, APRS" --> DB
  ENT -- "things and connections" --> DB
  HA2 -- "over Tailscale" --> DB
  SKY -- "passes, storms, live map" --> DB
  DB -- "hourly task" --> DS[("1-hour<br/>downsampled")]:::store
  DB --> G["Grafana"]:::graf
  DS --> G
  G --> NG["nginx<br/>shared header, kiosk"]:::graf
  NG --> LAN["LAN and Tailscale"]:::user
  NG --> CF["Cloudflare Access<br/>sign-in"]:::cloud --> OUT["Phone, anywhere"]:::user
  DB -- "read-only token" --> DIG["Daily digest"]:::svc
  classDef ha fill:#bbdefb,stroke:#0d47a1,color:#0d47a1
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#311b92
  classDef store fill:#b2dfdb,stroke:#004d40,color:#004d40
  classDef graf fill:#ffccbc,stroke:#bf360c,color:#4e1a00
  classDef svc fill:#fff9c4,stroke:#f57f17,color:#5d4037
  classDef cloud fill:#e1f5fe,stroke:#0277bd,color:#01579b
  classDef user fill:#eceff1,stroke:#546e7a,color:#263238
  classDef opt fill:#f5f5f5,stroke:#9e9e9e,color:#616161,stroke-dasharray:4 3
```

Nothing in Grafana is clicked together by hand. Dashboards, data sources and alert rules live in Git and are applied by a timer:

```mermaid
flowchart LR
  ED["Edit the generator<br/>or a panel plugin"]:::user --> GIT["Git repo"]:::gh
  GIT -- "push" --> SYNC["Sync timer on Proxmox<br/>every 10 min"]:::compute
  SYNC --> GEN["Python script<br/>writes dashboard JSON"]:::svc
  GEN --> PROV["Grafana provisioning<br/>folder"]:::graf
  SYNC --> PLUG["Custom panel plugins<br/>built and copied"]:::graf
  PROV --> G["Grafana reloads"]:::graf
  PLUG --> G
  classDef gh fill:#e0e0e0,stroke:#24292f,color:#24292f
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#311b92
  classDef svc fill:#fff9c4,stroke:#f57f17,color:#5d4037
  classDef graf fill:#ffccbc,stroke:#bf360c,color:#4e1a00
  classDef user fill:#eceff1,stroke:#546e7a,color:#263238
```

That means a broken dashboard is fixed with `git revert`, and a rebuilt Grafana container comes back with every dashboard after one sync.

## InfluxDB 2

| Bucket | Written by | Notes |
| --- | --- | --- |
| `homeassistant` | [Weekend home](../houses/weekend-house.md) HA | Every state change, filtered by an include/exclude list |
| `homeassistant_1h`, `main_1h` | Two hourly downsampling tasks, one per home | Hourly mean and max kept forever, after the raw data ages out at 400 days; long-range charts stay fast |
| `proxmox` | The weekend home's Proxmox metric server | Per-guest CPU, memory, disk, network |
| `proxmox_main` | The main home's Proxmox metric server, over Tailscale | Since Dec 13, 2026. Its own bucket because both houses have a VM called `homeassistant` |
| `main` | [Main home](../houses/main-house.md) HA, over [Tailscale](../platform/remote-access.md) | Live since Dec 13, 2026; same schema as `homeassistant`, tagged with the house. Two small HA packages also write each entity's Area and floor (`ha_area`) and the device registry (`ha_device`) here, as the weekend home's do |
| `main_sky` | The [Sky Cam](sky-cam.md) tracker, over Tailscale | The live map: the planes it sees and where the camera will aim. Passes and storms go to `main` |
| `adsb`, `aprs` | Telegraf and a small Python logger on the radio Pis | Live since Dec 12, 2026 |

**Tokens:** one write token per writer, one read token for Grafana, and a separate **read-only** token for the [digest](digests.md). A setup script creates all of them and writes each straight into the service that uses it, without printing it. InfluxDB can't add a bucket to an existing token, so adding a bucket means a new Grafana read token: a small script makes it, restarts Grafana and deletes the old one.

## Grafana

- Data sources, alert rules and dashboards are **provisioned from the repo**. A Python script generates the dashboard JSON, and a timer on the Proxmox host pulls the repo and applies changes every 10 minutes (or immediately on push).
- **The site is called Trends,** so its name and address don't get mixed up with the product. Grafana is the software that runs it.
- **nginx in front** of Grafana adds a shared header (logo, links to the other services, Edit/Kiosk toggle) and kiosk view by default.
- **Custom panel plugins** in the repo, plain JavaScript with no build step: a topology map, a house timeline (with camera pictures on hover), a wind rose, a network graph, a treemap, a lights treemap, an aircraft map and a kriged coverage map. Bump a plugin's version whenever its code changes, or browsers keep the cached copy.
- **Signed in by [Cloudflare Access](../platform/public-access.md)** from outside (`auth.proxy` with the email header); open on the LAN and Tailscale.
- Anonymous access and public dashboards are off.

## Dashboards

Each shows both homes where both have the data. **Weather, Climate and Home Assistant** have a House dropdown at the top that switches the same panels between the homes (Dec 13, 2026): two hidden variables follow it, the bucket and the weather station's serial, so one set of queries serves both. Rooms are named from each home's Home Assistant Areas, written to InfluxDB as a lookup, so no room names live in Grafana.

| Dashboard | What |
| --- | --- |
| **Home** | Headline numbers for both homes and a link to every dashboard |
| **Weather** | Every [Tempest](weather.md) sensor: temperature and humidity, pressure, wind, rain and lightning, sun and sky, day-by-day views, sunrise, sunset and the moon |
| **Climate** | Thermostats and room sensors, outdoor temperature, feels-like, dew point and wet bulb, HVAC runtime, camera battery temperatures |
| **Power** | The UPS, solar-charged batteries, every device battery with a replace-soon list and forecast; plugs and whole-house energy when installed |
| **Water** | Sprinkler zones, hose timer, rain at both homes; leak sensors when installed |
| **Timeline** | The alarm, camera detections and every motion, occupancy, door and lock sensor over 24 hours; who's home; motion by hour |
| **Live** | Every sensor's current state and when it changed, by room |
| **Device** | Everything about one thing (from the [entity service](entities.md)): maker, model, room, house, status, neighbors, every entity's history. A main-home thing reads that house's buckets |
| **Device map** | Every thing as a network graph, colored by connection, integration, room, status or house. A House choice shows both homes or one home plus the shared things (Dec 13, 2026) |
| **Topology** | A live map of every system at both homes, colored by up/down, each home in its own labeled container with shared services outside both. The main home's network, Proxmox host, HA, weather hub and sprinkler controller run along the bottom (Dec 13, 2026) |
| **Homelab** | Proxmox, HA and backups; the NAS (space, CPU, memory, temperature); the web apps; the main home's HA and internet (as the weekend home's Tailscale integration sees them) and its HA and VM backups; and since Dec 13, 2026 a main-home section with its Proxmox host's CPU and memory, its HA VM's CPU, and response times from its own Ping checks |
| **Internet** | The router's own speed test every 6 hours, ping and outages |
| **Home Assistant** | HA's own health: load, database, automations, unavailable devices. One home at a time (House dropdown) |
| **Media** | What's playing in each home |
| **Lights** | Every light by room: dark when off, colored by brightness when on, history on hover; lights that aren't reporting are outlined |
| **[Sky Cam](sky-cam.md)** | A live map of the planes and the camera's aim, every pass's burst with what ADS-B predicted and the review answer, and each storm's video with the radar beside it |
| **Radio** | Aircraft now, farthest and planes today; a live aircraft map with recent tracks; receiver coverage over the chosen time range as kriged contours; every APRS packet the iGate hears, mapped |

## What it looks like

These use **sample data**: the layouts are the real dashboards, the numbers are made up.

=== "Homelab"

    Proxmox, backups, response times and the NAS on one page. The tiles turn amber or red before anything breaks.

    ![Homelab dashboard](../assets/grafana/homelab.png){ loading=lazy }

=== "Weather"

    Every sensor on the Tempest, with the wind rose plugin.

    ![Weather dashboard](../assets/grafana/weather.png){ loading=lazy }

=== "Climate"

    Every room against outdoor temperature, dew point and wet bulb.

    ![Climate dashboard](../assets/grafana/climate.png){ loading=lazy }

=== "Timeline"

    The house timeline plugin: alarm, motion, doors and locks as bars. Hovering a camera event shows the pictures it took (placeholders here).

    ![House timeline](../assets/grafana/timeline.png){ loading=lazy }

=== "Topology"

    A live map of every system, colored by up, pending or down. The boxes and links come from the [entity service](entities.md); each box's color comes from a Home Assistant status sensor. Since Dec 13, 2026 the map also draws the main home along the bottom, colored from that home's own status sensors in its InfluxDB bucket. Each home's boxes sit in a dashed, labeled container; shared services (the internet, Tailscale, cloud backup, the public sites) sit outside both. Both homes show hubs, infrastructure and their sprinkler controllers, not cameras. The sample picture shows only the weekend home.

    ![Topology dashboard](../assets/grafana/topology.png){ loading=lazy }

=== "Activity"

    The alarm, motion by hour, and hours away from home per day, from the Timeline dashboard.

    ![Activity panels](../assets/grafana/activity.png){ loading=lazy }

=== "Water"

    Rain, sprinkler runtime per zone and week, and when each zone ran.

    ![Water dashboard](../assets/grafana/water.png){ loading=lazy }

=== "Lights"

    The lights plugin: each room a box, each light a tile colored by brightness. Dashed tiles are lights that aren't reporting.

    ![Lights dashboard](../assets/grafana/lights.png){ loading=lazy }

=== "Radio"

    The coverage plugin: aircraft positions per grid cell over the chosen time range, kriged into smooth contours (drawn here without its basemap).

    ![Radio coverage map](../assets/grafana/radio-coverage.png){ loading=lazy }

=== "Media"

    What's playing where, and listening hours per day.

    ![Media dashboard](../assets/grafana/media.png){ loading=lazy }

=== "Internet"

    The router's own speed test, an HA speed test for comparison, ping and outages.

    ![Internet dashboard](../assets/grafana/internet.png){ loading=lazy }

=== "Power"

    Rack draw, UPS load and runtime, and what the rack costs a month.

    ![Power dashboard](../assets/grafana/power.png){ loading=lazy }

=== "Home Assistant"

    HA's own health: version, database size, automations run, unavailable entities.

    ![Home Assistant dashboard](../assets/grafana/home-assistant.png){ loading=lazy }

!!! tip "Pace yourself"
    Turn on data collection right away so history builds. Build three or four dashboards you'll actually look at a couple of weeks later; leave the rest until you miss them.
