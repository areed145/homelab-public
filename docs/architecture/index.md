
# Architecture

Every diagram on this page is drawn with Mermaid, so you can copy the source into your own docs and edit it. Where a subnet matters it's written as `<weekend-lan>` or `<main-lan>`.

**Color key:** orange with a thick border is [Home Assistant](../automation/home-assistant.md), purple is compute, teal is storage, blue is network and cloud, light orange is hubs, green is power, gray is [Apple Home](../automation/apple-home.md) and GitHub. Dashed boxes are planned.

## Both homes

```mermaid
flowchart TB
  subgraph main["Main home"]
    sky["Sky Cam tracker<br/>Raspberry Pi 5 in the shed<br/>own ADS-B receiver"]:::compute
    mapple["Apple Home<br/>HomeView · Apple TV · HomePod mini"]:::apple
    mha["Proxmox on the NUC 7<br/>Home Assistant VM<br/>subnet router · since Dec 13, 2026"]:::core
    mapple --- mha
  end
  subgraph shared["Shared"]
    phone["Your phone · laptop"]:::cloud
    ts["Tailscale<br/>one tailnet, both homes"]:::cloud
    gh["GitHub<br/>alert issues, labeled per home<br/>repos: homelab · one HA config per home"]:::gh
    b2["Backblaze B2"]:::cloud
    phone --- ts
  end
  subgraph wk["Weekend home · 20U rack"]
    pve["Proxmox on the NUC 15<br/>subnet router"]:::compute
    wha["Home Assistant VM"]:::core
    wapple["Apple Home<br/>HomePods · Apple TVs"]:::apple
    influx["InfluxDB<br/>HA and Proxmox buckets per home · radio"]:::compute
    ent["Entity service<br/>things at both homes"]:::compute
    graf["Grafana<br/>one set of dashboards, both homes<br/>House choice · rooms from HA Areas"]:::compute
    web["Web container<br/>personal site · digest"]:::compute
    nas["NAS · Backrest"]:::storage
    pve --- wha
    wapple --- wha
    wha --> influx --> graf
    wha --> nas
    ent --> influx
  end
  cf["Cloudflare Tunnel + Access"]:::cloud
  ts --- mha
  ts --- pve
  mha -->|alerts| gh
  wha -->|alerts| gh
  graf ==>|"HA stopped sending"| gh
  mha -->|HA backups| b2
  mha ==>|"VM backups · SMB only"| nas
  nas -->|encrypted| b2
  mha ==>|"history · InfluxDB port only"| influx
  mha -->|"lightning · rain"| sky
  sky -->|"heartbeat · health"| mha
  sky -->|"passes · storms"| influx
  sky -->|"pictures"| nas
  mha -.->|"watches the weekend home"| influx
  wha -.->|"watches the main home · Tailscale integration"| ts
  ent -.->|"reads HA · web port only"| mha
  cf -->|"outbound only"| web
  cf -->|"behind Access"| graf

  classDef cloud fill:#bbdefb,stroke:#1565c0,color:#0d47a1
  classDef core fill:#ffccbc,stroke:#bf360c,color:#4e1a00,stroke-width:3px
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#311b92
  classDef storage fill:#b2dfdb,stroke:#004d40,color:#004d40
  classDef apple fill:#eceff1,stroke:#546e7a,color:#263238
  classDef gh fill:#e0e0e0,stroke:#24292f,color:#24292f,stroke-width:2px
```

## Weekend home: today and planned

```mermaid
flowchart LR
  fiber["Fiber router<br/>bridge mode"]:::net --> eero["eero Max 7<br/>router · Thread BR"]:::net
  eero -. mesh .- eero2["eero Pro 6<br/>mesh · Thread BR"]:::net
  eero --> sw["24-port<br/>unmanaged switch"]:::net
  sw --> nuc["Proxmox NUC"]:::compute
  sw --> mac["Mac mini<br/>admin · backup route"]:::compute
  sw --> nas["UGREEN NAS · 8 TB"]:::storage
  sw --> pis["Raspberry Pis"]:::compute
  sw --> kvm["JetKVM ×2"]:::compute
  sw --> hue["Hue Bridge · ~25 bulbs"]:::hub
  sw --> eufy["eufy HomeBase 3 · 4 cameras"]:::hub
  eero -.- abode["Abode alarm"]:::hub
  eero -. Wi-Fi .- tempest["Tempest hub"]:::hub
  eero -.- rachio["Rachio 3"]:::hub
  solix["Anker SOLIX"]:::power --> ups["CyberPower 2U UPS"]:::power
  ups -. "USB · NUT" .-> nuc
  pis -.-> dns["dns1 · dns2<br/>AdGuard Home"]:::optional
  pis --> radio["radio1 ADS-B<br/>radio2 APRS iGate"]:::compute

  classDef net fill:#bbdefb,stroke:#0d47a1,color:#0d47a1
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#311b92
  classDef storage fill:#b2dfdb,stroke:#004d40,color:#004d40
  classDef hub fill:#ffe0b2,stroke:#e65100,color:#5d2a00
  classDef power fill:#c8e6c9,stroke:#1b5e20,color:#1b5e20
  classDef optional fill:#ede7f6,stroke:#7e57c2,color:#4527a0,stroke-dasharray: 5 5
```

What runs on the Proxmox host, and how it ties into Apple Home:

```mermaid
flowchart LR
  nuc["Proxmox NUC"]:::compute --> ha["VM 100<br/>Home Assistant OS"]:::core
  nuc --> ct110["CT 110<br/>InfluxDB 2"]:::compute
  nuc --> ct111["CT 111<br/>Grafana + nginx<br/>entity service"]:::compute
  nuc --> ct112["CT 112 web<br/>Docker · cloudflared<br/>digest"]:::compute
  ha -->|history| ct110 --> ct111
  ct110 --> ct112
  hubs["Hue · eufy · Abode<br/>Tempest · Rachio · ecobee"]:::hub --> ha
  ha -. "HomeKit Bridge" .-> apple["Apple Home"]:::apple
  hue["Hue Bridge"]:::hub -. direct .-> apple
  matter["Matter devices"]:::hub -. direct .-> apple
  matter -. shared .-> ha

  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#311b92
  classDef core fill:#ffccbc,stroke:#bf360c,color:#4e1a00,stroke-width:3px
  classDef hub fill:#ffe0b2,stroke:#e65100,color:#5d2a00
  classDef apple fill:#eceff1,stroke:#546e7a,color:#263238
```

**Planned changes** (see the [roadmap](../roadmap.md)): two more Pis become DNS; the Wi-Fi plugs and switches become Matter devices; a ratgdo replaces MyQ. Homebridge is already retired, two Pis are already [radio](../extras/radio.md) receivers, and the NUC 7, replaced by the NUC 15 on Dec 12, 2026, has run the [main home](../houses/main-house.md) since Dec 13.

## Main home: today and planned

```mermaid
flowchart LR
  gw["ISP fiber gateway<br/>bridge mode, Wi-Fi off"]:::net --> eero["eero Max 7<br/>router"]:::net
  eero -. mesh .- outdoor["eero Outdoor 7"]:::net
  eero -->|"Ethernet, for now"| nuc["NUC 7 · Proxmox<br/>since Dec 13, 2026"]:::compute
  eero -.-> sw["Small switch<br/>12U rack · planned"]:::optional
  sw -.-> nuc
  ups["2U UPS · planned"]:::optional -. "USB · NUT" .-> nuc
  nuc --> ha["Home Assistant VM"]:::core
  ha --- tempest["Tempest"]:::hub
  ha --- cam["Shed camera"]:::hub
  ha -.- roku["Roku TV · Streambar<br/>Soundbar · waiting"]:::optional
  ha -. "ecobee cloud" .- eco["ecobee + 3 sensors"]:::apple
  ha -. "Matter, shared" .- leak["Eve Water Guard ×3"]:::optional
  ha -. "Matter, shared" .- govee["Govee eave lights · waiting"]:::optional
  subgraph apple["Apple Home (unchanged)"]
    direction TB
    atv["Apple TV · HomePod mini<br/>Thread border routers"]:::apple
    hv["HomeView"]:::apple
    rachio["Rachio 3"]:::apple
  end
  atv -. Thread .- leak

  classDef net fill:#bbdefb,stroke:#0d47a1,color:#0d47a1
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#311b92
  classDef core fill:#ffccbc,stroke:#bf360c,color:#4e1a00,stroke-width:3px
  classDef hub fill:#ffe0b2,stroke:#e65100,color:#5d2a00
  classDef power fill:#c8e6c9,stroke:#1b5e20,color:#1b5e20
  classDef apple fill:#eceff1,stroke:#546e7a,color:#263238
  classDef optional fill:#ede7f6,stroke:#7e57c2,color:#4527a0,stroke-dasharray: 5 5
```

## Remote and public access

Two separate paths. **[Tailscale](../platform/remote-access.md)** is for you: your phone and laptop reach both homes' LANs through subnet routers. **Cloudflare** is for the web: one outbound tunnel from a firewalled container publishes a personal site and, behind [Cloudflare Access](../platform/public-access.md), [Grafana](../data/grafana.md), the [entity service](../data/entities.md) and Home Assistant. Nothing listens on a public port.

```mermaid
flowchart LR
  you["You, anywhere"] -->|Tailscale| r1["Weekend subnet router<br/>Proxmox host<br/>Mac mini failover"]
  you -->|Tailscale| r2["Main subnet router<br/>HA add-on + Proxmox host"]
  r1 --> lan1["Weekend LAN"]
  r2 --> lan2["Main LAN"]
  r2 -. "only InfluxDB + NAS SMB" .-> lan1
```

```mermaid
flowchart TB
  visitor["Browser"] --> cf["Cloudflare DNS + TLS"]
  cf -->|"public pages"| tun["Tunnel"]
  cf --> acc{"Cloudflare Access<br/>passkey"}
  acc -->|"trends · entity · ha"| tun
  tun -. "outbound connection" .- ct["web container<br/>firewalled"]
  ct --> site["Personal site"]
  ct --> g["Trends<br/>(Grafana :3000)"]
  ct --> e["Entity service"]
  ct --> h["Home Assistant<br/>+ its own login"]
```

The web container's Proxmox firewall allows outbound internet, the router's DNS, InfluxDB, and exactly the three ports above. Nothing else on the LAN or the tailnet, so a compromised app can't reach the NAS, Proxmox or the rest of Home Assistant.

## Backups

```mermaid
flowchart LR
  ha["Home Assistant<br/>daily, keep 7"] --> nas
  ha --> nc["Home Assistant Cloud<br/>(latest only)"]
  pve["Proxmox<br/>nightly, all guests<br/>7 daily + 4 weekly"] --> nas["NAS shares"]
  mpve["Main home Proxmox<br/>(over Tailscale)"] --> nas
  mha["Main home HA"] --> b2
  mac["Mac mini"] -->|Time Machine| nas
  nas -->|"Backrest (restic)<br/>encrypted, daily"| b2[("Backblaze B2")]
  b2 -. "failure hook" .-> gh["GitHub issue"]
```

## Alerts

Every failure ends up as a [GitHub issue](../platform/alerts.md) (one per problem, commented on while it lasts, closed when it resolves), and your phone gets a push from the GitHub app. The trick is that Home Assistant is the relay for almost everything, so there's one token and one place to change.

```mermaid
flowchart LR
  ping["HA Ping checks<br/>every box, 5 min down"] --> push["Phone push"]
  prox["Proxmox notifications<br/>failed backups, host issues"] -->|webhook| ha
  bk["Backrest failure hook"] -->|webhook| ha
  scr["Scrutiny (planned)<br/>failing drive"] -->|webhook| ha
  graf["Grafana alert rules<br/>rack hot, room cold, slow internet,<br/>UPS load, NAS full"] -->|webhook| ha
  ha{"Home Assistant<br/>alert relay"} --> issue["GitHub issue<br/>labeled per home"]
  hachecks["HA's own checks<br/>UPS on battery, no HA or VM backup in 26 h"] --> ha
  graf2["Grafana: an HA stopped sending data"] -->|"GitHub direct<br/>(so HA can't hide its own outage)"| issue
  watch["Main home HA:<br/>weekend home unreachable 10 min"] -->|direct| issue
  watch2["Weekend home HA:<br/>main home off Tailscale 10 min"] -->|direct| issue
```

## The daily digest

```mermaid
flowchart TD
  subgraph D0["All day · deterministic"]
    CAM["Camera event pictures"] --> HAA["HA automation<br/>saves them to the NAS"]
    HAS["HA states"] --> INF["InfluxDB"]
  end
  T["Morning cron<br/>in the web container"] --> G
  INF --> G
  HAA --> S
  subgraph D1["Gather · deterministic"]
    G["Flux queries, baselines,<br/>z-scores, weather forecast,<br/>backups, presence,<br/>yesterday's follow-ups"] --> F["facts JSON"]
    S["Pictures: bursts → events"] --> IMG["labeled images"]
  end
  subgraph AG["Claude loop · agentic · capped turns"]
    CL{"Claude"} -->|run_flux| Q["Read-only Flux<br/>row and size limits"]
    CL -->|add_chart| AC["Chart from its own query"]
    CL -->|done| BODY["HTML: lede, attention items,<br/>sections, chart and picture slots"]
  end
  F --> CL
  IMG --> CL
  Q --> CL
  subgraph D2["Publish · deterministic"]
    BODY --> ASM["Assemble: clean HTML,<br/>draw charts, place pictures"]
    ASM --> ARC["Archive by day"]
    ASM --> MAIL["Email"]
  end
```

## Data

```mermaid
flowchart TB
  wha["Weekend HA"] -->|"every state change"| b1[("homeassistant bucket")]
  mha["Main HA"] -->|"over Tailscale"| b3[("main-house bucket")]
  sky["Sky Cam tracker"] -->|"over Tailscale"| b3
  pve["Proxmox metric server"] --> b2[("proxmox bucket")]
  radio["Telegraf (ADS-B)<br/>aprs2influx"] --> b4[("adsb · aprs buckets")]
  ent["Entity service"] --> b1
  b1 -->|"hourly downsample task"| b1h[("homeassistant_1h")]
  b3 -->|"hourly downsample task"| b3h[("main-house hourly")]
  b1 & b1h & b2 & b3 & b4 --> graf["Grafana"]
  b1 & b2 --> dig["Digest (read-only token)"]
```
