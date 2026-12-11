# The houses

| | Weekend house (the hub) | Main house |
| --- | --- | --- |
| **Role** | Runs the shared services for both houses | Stays simple: alerts and history only |
| **Rack** | 20U open frame | 12U open frame (being built) |
| **Proxmox host** | ASUS NUC 15 Pro Slim (replacing an Intel NUC 7) | The old NUC 7, once it's freed up |
| **Home Assistant** | VM on Proxmox; the main integration hub | VM on Proxmox; watches the house, sends alerts and history |
| **Everyday control** | Apple Home (Hue direct, HA's HomeKit Bridge for the rest) | Apple Home, unchanged |
| **Storage** | 2-bay NAS, nightly backups, copied to B2 | Backs up to B2, and to the weekend house's NAS over Tailscale |
| **Data** | InfluxDB and Grafana for both houses | Sends history to the weekend house |
| **Network** | Fiber in bridge mode, eero Max 7 + eero Pro 6 mesh | Fiber gateway in bridge mode, eero Pro + Beacon |
| **Accessories** | ~86 in Apple Home | ~19 in Apple Home |

**Why one hub:** InfluxDB, Grafana, the NAS and the web apps need a real box and storage; running them twice is twice the work. The main house only needs enough local brains to keep alerting and recording when the internet between the houses is down, so its Home Assistant buffers and catches up.

**Why the two LANs need different ranges:** Tailscale routes each house by subnet. Both eeros started on the same default range, so the main house was moved to a different `/24` before joining the tailnet. If you'll ever join two places, pick different ranges up front.

```mermaid
flowchart TB
  subgraph Internet
    CF["Cloudflare<br/>(Tunnel + Access)"]
    B2[("Backblaze B2")]
    GH["GitHub issues"]
    TS(("Tailscale"))
  end
  subgraph W["Weekend house"]
    WR["eero router"] --- WS["24-port switch"]
    WS --- NUC["Proxmox NUC<br/>HA VM · InfluxDB/Grafana CT · web CT"]
    WS --- NAS["NAS"] & MAC["Mac mini"] & PIS["Raspberry Pis<br/>DNS · radio"] & HUBS["Hubs: Hue, cameras,<br/>alarm, weather"]
    UPS["UPS"] -. USB/NUT .- NUC
  end
  subgraph M["Main house"]
    MR["eero router"] --- MS["small switch"]
    MS --- NUC2["Proxmox NUC<br/>HA VM"]
    UPS2["UPS"] -. USB/NUT .- NUC2
    MR -.- AH["Apple TV, HomePod,<br/>HomeView"]
  end
  NUC -- subnet router --- TS
  NUC2 -- subnet router --- TS
  NUC -- outbound tunnel --- CF
  NAS --> B2
  NUC2 --> B2
  NUC & NUC2 --> GH
```
