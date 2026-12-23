# Main home

The main home stays an **Apple Home** house. The Apple TV and HomePod mini already run it, and nothing replaces them. What it adds is a small rack with a Proxmox box running [Home Assistant](../automation/home-assistant.md), so the house gets the same alerts, history and backups as the [weekend home](weekend-house.md) without duplicating the heavy services.

## End state

- Apple Home works as before, rebuilt as a home you own, with a **HomeView** in the kitchen as a third home hub.
- The ISP's fiber gateway is in **bridge mode** with its Wi-Fi off, so the [eero](../platform/network.md) is the only router and Wi-Fi (no double NAT).
- A **12U rack** in the office holds the network gear, a small UPS, and the **NUC 7** from the weekend home (moved by the [new Proxmox host runbook](../runbooks/host-swap.md)) running Proxmox with a Home Assistant VM. *Since Dec 13, 2026 the NUC 7 runs Proxmox and Home Assistant, cabled to the eero in the living room until the office has Ethernet.*
- Home Assistant adds **leak sensors**, the **weather station**, the **shed camera** and the **TVs**, sends phone alerts for leaks, freezing and the shed at night, and opens a [GitHub issue](../platform/alerts.md) (labeled for this site) when something breaks.
- It joins the tailnet as this house's subnet router, sends history to [InfluxDB](../data/grafana.md) at the weekend home, backs up to B2, and Proxmox backs the whole VM up to the weekend home's NAS.
- The UPS's USB goes to the NUC for a "power out" alert and a clean shutdown.
- **No Nabu Casa needed:** Apple Home already works remotely through the home hubs, and [Tailscale](../platform/remote-access.md) reaches Home Assistant.

## Rack (planned)

A 12U Tecmojo open-frame rack in the office, front view, top to bottom. Nothing is mounted yet; the NUC 7 runs beside the eero in the meantime.

```mermaid
block-beta
  columns 4
  u1["1U · 12-port patch panel"]:4
  u2["1U · 8–16-port unmanaged switch"]:4
  s1["Shelf · ISP gateway<br/>bridge mode, if moved here"]:2 s2["eero Max 7<br/>if moved here"]:2
  s3["Shelf · NUC 7<br/>Proxmox · Home Assistant VM"]:2 s4["Tempest hub<br/>Wi-Fi only"]:2
  u3["1U · Power strip"]:4
  free["Free · room to grow (~3–5U)"]:4
  u4["2U · Small UPS with USB"]:4

  class u1,u2,s1,s2 net
  class s3 compute
  class s4 hub
  class u3,u4 power
  class free blank
  classDef top fill:#ffb74d,stroke:#e65100,color:#263238
  classDef net fill:#90caf9,stroke:#0d47a1,color:#263238
  classDef storage fill:#80cbc4,stroke:#004d40,color:#263238
  classDef power fill:#a5d6a7,stroke:#1b5e20,color:#263238
  classDef blank fill:#cfd8dc,stroke:#455a64,color:#263238
  classDef cool fill:#b2ebf2,stroke:#00838f,color:#263238
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#263238
  classDef hub fill:#ffe082,stroke:#e65100,color:#263238
```

| Position | Device |
| --- | --- |
| 1U | 12-port patch panel |
| 1U | 8–16-port unmanaged switch |
| Shelf | Fiber gateway and eero, if the fiber can reach the office |
| Shelf | NUC 7 (Proxmox, HA VM) and the weather station hub |
| 1U | Power strip |
| Free | Room to grow (3–5U) |
| 2U | Rack UPS with USB |

The weather hub is Wi-Fi only, so in the rack it just needs power and a good signal to both the eero and the station. After moving it, watch the signal readings for a day.

## Devices

| Kind | Devices |
| --- | --- |
| Network | eero Max 7 (router) + one eero Beacon (for the outdoor lights' Wi-Fi) |
| Climate | ecobee thermostat + 3 room sensors |
| Water | Rachio 3 (8 zones); 3 Eve Water Guards planned (attic water heater, washer, kitchen sink) |
| Media | TCL Roku TV, Roku Streambar Pro, outdoor TV with a Roku Soundbar |
| Cameras | One [eufy](../data/cameras.md) camera in the shed; the [Sky Cam](../data/sky-cam.md), a Reolink TrackMix on the shed, driven by a Raspberry Pi 5 with its own ADS-B receiver |
| Weather | [Tempest](../data/weather.md) station and hub |
| Lighting | Govee Permanent Outdoor Lights Pro along the eaves (Matter) |
| Hubs | Apple TV and HomePod mini (Thread border routers), HomeView |

## Phases

The full checklist is the [main home runbook](../runbooks/main-house.md).


- [x] 1 Prep and Apple Home rebuild (see [Rebuilding a home you don't own](../automation/apple-home.md#rebuilding-a-home-you-dont-own))
- [ ] 2 Rack and network: bridge mode is done and the LAN has moved to its own range; the rack parts are on order
- [x] 3 Proxmox and Home Assistant on the NUC 7 (Dec 13, 2026: reset in place, no monitor needed; the companion app and a BIOS check are left)
- [x] 4 Tailscale, B2 backups, Proxmox backups to the weekend home's NAS (Dec 13); the UPS and Proxmox alerts are left
- [ ] 5 Integrations: the weather station, camera, Apple TV, HomePod and ecobee are in (Dec 13); the TVs, the camera check and the eave lights are waiting
- [ ] 6 Leak sensors (not bought yet)
- [ ] 7 Alerts: GitHub alerts and the one that watches the weekend home are on (Dec 13); phone alerts and Ping checks wait on the devices
- [x] 8 History in Grafana (Dec 13; panels for devices not yet in HA stay hidden)

!!! tip "The other house watches this one, and this one watches the other"
    Both are on since Dec 13, 2026. The weekend home's Home Assistant follows this house's two Tailscale nodes (the Proxmox host and HA's own Tailscale app) through its Tailscale integration, and opens a GitHub issue if both drop off the tailnet for 10 minutes (internet or power out) or just HA does. Its Grafana also alerts when this house's Home Assistant stops sending data for an hour. This house's Home Assistant opens a GitHub issue *directly* if the weekend home is unreachable for 10 minutes, because that's the one alert that can't depend on the weekend home being up.
