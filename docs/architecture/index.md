# Architecture

Every diagram on this page is drawn with Mermaid, so you can copy the source into your own docs and edit it. Addresses are left out on purpose; where a subnet matters it's written as `<weekend-lan>` or `<main-lan>`.

**Colour key:** orange is Home Assistant, purple is compute, teal is storage, blue is cloud, grey is Apple Home, black is GitHub. Dashed boxes are planned.

## Both houses

```mermaid
flowchart LR
  subgraph main["Main house · 12U rack"]
    mapple["Apple Home<br/>HomeView · Apple TV · HomePod mini"]:::apple
    mha["Proxmox on the NUC 7<br/>Home Assistant VM<br/>subnet router"]:::core
    mapple --- mha
  end
  subgraph shared["Shared"]
    phone["Your phone · laptop"]:::cloud
    ts["Tailscale<br/>one tailnet, both houses"]:::cloud
    gh["GitHub<br/>alert issues, labelled per house<br/>repos: homelab · one HA config per house"]:::gh
    b2["Backblaze B2"]:::cloud
    phone --- ts
  end
  subgraph wk["Weekend house · 20U rack"]
    pve["Proxmox on the NUC 15<br/>subnet router"]:::compute
    wha["Home Assistant VM"]:::core
    wapple["Apple Home<br/>HomePods · Apple TVs"]:::apple
    influx["InfluxDB<br/>one bucket per house"]:::compute
    graf["Grafana<br/>one set of dashboards, both houses"]:::compute
    web["Web container<br/>personal site · digest"]:::compute
    nas["NAS · Backrest"]:::storage
    pve --- wha
    wapple --- wha
    wha --> influx --> graf
    wha --> nas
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
  mha -.->|"watches the weekend house"| influx
  cf -->|"outbound only"| web
  cf -->|"behind Access"| graf

  classDef cloud fill:#90caf9,stroke:#1565c0,color:#0d47a1
  classDef core fill:#ff7043,stroke:#bf360c,color:#fff,stroke-width:3px
  classDef compute fill:#7e57c2,stroke:#4527a0,color:#fff
  classDef storage fill:#00897b,stroke:#004d40,color:#fff
  classDef apple fill:#eceff1,stroke:#546e7a,color:#263238
  classDef gh fill:#24292f,stroke:#000,color:#fff
```

## Weekend house: today and planned

```mermaid
flowchart TB
  subgraph net["Network"]
    fiber["Fiber router<br/>bridge mode"] --> eero["eero Max 7<br/>router · Thread BR"]
    eero --- eero2["eero Pro 6<br/>mesh · Thread BR"]
    eero --> sw["24-port unmanaged switch"]
  end
  subgraph rack["Rack"]
    ups["CyberPower 2U UPS"]:::power
    solix["Anker SOLIX<br/>power station"]:::power
    nuc["Proxmox NUC"]:::compute
    mac["Mac mini<br/>admin · backup route"]:::compute
    kvm["JetKVM ×2"]:::compute
    nas["UGREEN NAS<br/>8 TB"]:::storage
    pis["Raspberry Pis"]:::compute
    solix --> ups -. "USB · NUT" .-> nuc
  end
  subgraph guests["Proxmox guests"]
    ha["VM 100 Home Assistant OS"]:::core
    ct110["CT 110 InfluxDB 2"]:::compute
    ct111["CT 111 Grafana + nginx<br/>entity service"]:::compute
    ct112["CT 112 web<br/>Docker · cloudflared · digest"]:::compute
  end
  sw --- nuc & mac & nas & pis & hubs
  nuc --> guests
  subgraph hubs["Hubs"]
    hue["Hue Bridge<br/>~25 bulbs"]:::hub
    eufy["eufy HomeBase 3<br/>4 cameras"]:::hub
    abode["Abode alarm"]:::hub
    tempest["Tempest hub"]:::hub
    rachio["Rachio 3 + hose timer"]:::hub
  end
  dns["dns1 · dns2<br/>AdGuard Home"]:::optional
  radio["radio1 ADS-B · radio2 APRS"]:::optional
  pis -.-> dns & radio
  ha --- hubs
  ha --> ct110 --> ct111
  ha -. "HomeKit Bridge" .-> apple["Apple Home"]:::apple
  hue --> apple

  classDef compute fill:#7e57c2,stroke:#4527a0,color:#fff
  classDef storage fill:#00897b,stroke:#004d40,color:#fff
  classDef core fill:#ff7043,stroke:#bf360c,color:#fff,stroke-width:3px
  classDef hub fill:#fb8c00,stroke:#e65100,color:#fff
  classDef power fill:#43a047,stroke:#1b5e20,color:#fff
  classDef apple fill:#eceff1,stroke:#546e7a,color:#263238
  classDef optional fill:#ede7f6,stroke:#7e57c2,color:#4527a0,stroke-dasharray: 5 5
```

**Planned changes** (see the [roadmap](../roadmap.md)): the NUC 7 is replaced by a NUC 15 and moves to the main house; Homebridge is retired; two Pis become DNS; the Wi-Fi plugs and switches become Matter devices; a ratgdo replaces MyQ; the leftover Pis become radio receivers.

## Main house: planned

```mermaid
flowchart TB
  gw["ISP fiber gateway<br/>bridge mode, Wi-Fi off"] --> eero["eero Pro<br/>router"]
  eero --- beacon["eero Beacon"]
  eero --> sw["Small switch<br/>12U rack"]
  sw --- nuc["NUC 7 · Proxmox"]:::compute
  ups["2U UPS"]:::power -. "USB · NUT" .-> nuc
  nuc --> ha["Home Assistant VM"]:::core
  subgraph apple["Apple Home (unchanged)"]
    atv["Apple TV · HomePod mini<br/>Thread border routers"]:::apple
    hv["HomeView"]:::apple
    eco["ecobee + 3 sensors"]:::apple
    rachio["Rachio 3"]:::apple
    roku["Roku TV · Streambar · Soundbar"]:::apple
    leak["Eve Water Guard ×3"]:::optional
    govee["Govee eave lights"]:::apple
  end
  ha --- tempest["Tempest"]:::hub
  ha --- cam["Shed camera"]:::hub
  ha -. "Matter, shared from Apple Home" .- leak & govee
  ha -. "ecobee cloud" .- eco
  ha --- roku

  classDef compute fill:#7e57c2,stroke:#4527a0,color:#fff
  classDef core fill:#ff7043,stroke:#bf360c,color:#fff,stroke-width:3px
  classDef hub fill:#fb8c00,stroke:#e65100,color:#fff
  classDef power fill:#43a047,stroke:#1b5e20,color:#fff
  classDef apple fill:#eceff1,stroke:#546e7a,color:#263238
  classDef optional fill:#ede7f6,stroke:#7e57c2,color:#4527a0,stroke-dasharray: 5 5
```

## Remote and public access

Two separate paths. **Tailscale** is for you: your phone and laptop reach both houses' LANs through subnet routers. **Cloudflare** is for the web: one outbound tunnel from a firewalled container publishes a personal site and, behind Cloudflare Access, Grafana, the entity service and Home Assistant. Nothing listens on a public port.

```mermaid
flowchart LR
  you["You, anywhere"] -->|Tailscale| r1["Weekend subnet router<br/>(Proxmox host; Mac mini failover)"]
  you -->|Tailscale| r2["Main subnet router<br/>(HA add-on + Proxmox host)"]
  r1 --> lan1["Weekend LAN"]
  r2 --> lan2["Main LAN"]
  r2 -. "only InfluxDB + NAS SMB" .-> lan1
  visitor["Browser"] --> cf["Cloudflare DNS + TLS"]
  cf --> acc{"Cloudflare Access<br/>email code"}
  cf -->|"public pages"| tun
  acc -->|"grafana · entity · ha"| tun["Tunnel"]
  tun -. "outbound connection" .- ct["web container<br/>firewalled"]
  ct --> site["Personal site"]
  ct --> g["Grafana :3000"]
  ct --> e["Entity service"]
  ct --> h["Home Assistant<br/>(+ its own login)"]
```

The web container's Proxmox firewall allows outbound internet, the router's DNS, InfluxDB, and exactly the three ports above. Nothing else on the LAN or the tailnet, so a compromised app can't reach the NAS, Proxmox or the rest of Home Assistant.

## Backups

```mermaid
flowchart LR
  ha["Home Assistant<br/>daily, keep 7"] --> nas
  ha --> nc["Home Assistant Cloud<br/>(latest only)"]
  pve["Proxmox<br/>nightly, all guests<br/>7 daily + 4 weekly"] --> nas["NAS shares"]
  mpve["Main house Proxmox<br/>(over Tailscale)"] --> nas
  mha["Main house HA"] --> b2
  mac["Mac mini"] -->|Time Machine| nas
  nas -->|"Backrest (restic)<br/>encrypted, daily"| b2[("Backblaze B2")]
  b2 -. "failure hook" .-> gh["GitHub issue"]
```

## Alerts

Every failure ends up as a GitHub issue (one per problem, commented on while it lasts, closed when it resolves), and your phone gets a push from the GitHub app. The trick is that Home Assistant is the relay for almost everything, so there's one token and one place to change.

```mermaid
flowchart LR
  ping["HA Ping checks<br/>every box, 5 min down"] --> push["Phone push"]
  prox["Proxmox notifications<br/>failed backups, host issues"] -->|webhook| ha
  bk["Backrest failure hook"] -->|webhook| ha
  scr["Scrutiny (planned)<br/>failing drive"] -->|webhook| ha
  graf["Grafana alert rules<br/>rack hot, room cold, slow internet,<br/>UPS load, NAS full"] -->|webhook| ha
  ha{"Home Assistant<br/>alert relay"} --> issue["GitHub issue<br/>labelled per house"]
  hachecks["HA's own checks<br/>UPS on battery, no backup in 26 h"] --> ha
  graf2["Grafana: an HA stopped sending data"] -->|"GitHub direct<br/>(so HA can't hide its own outage)"| issue
  watch["Main house HA:<br/>weekend house unreachable 10 min"] -->|direct| issue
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
    S["Pictures: bursts → events"] --> IMG["labelled images"]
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
flowchart LR
  wha["Weekend HA"] -->|"every state change"| b1[("homeassistant bucket")]
  mha["Main HA"] -->|"over Tailscale"| b3[("main-house bucket")]
  pve["Proxmox metric server"] --> b2[("proxmox bucket")]
  radio["Telegraf (ADS-B)<br/>aprs2influx"] -.-> b4[("adsb · aprs buckets")]
  ent["Entity service"] --> b1
  b1 -->|"hourly downsample task"| b1h[("homeassistant_1h")]
  b1 & b1h & b2 & b3 & b4 --> graf["Grafana"]
  b1 & b2 --> dig["Digest (read-only token)"]
```
