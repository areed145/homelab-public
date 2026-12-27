# Two homes

The full setup spans two homes: a **[weekend home](weekend-house.md)** that is the hub, and a **[main home](main-house.md)** that stays simple. This is the main setup. If you only have one home, the [one-home variant](../one-home.md) shows which parts to keep and which to drop.

**In this section:**

1. [Architecture](../architecture/index.md): diagrams of both homes, the network, remote and public access, backups, alerts and data.
2. [Weekend home (the hub)](weekend-house.md) and [Main home](main-house.md): what's in each.
3. Runbooks: the step-by-step builds, in phases, with notes on what actually happened: [weekend home](../runbooks/weekend-house.md), [main home](../runbooks/main-house.md), and [moving to a new Proxmox host](../runbooks/host-swap.md).
4. [Roadmap](../roadmap.md): what's next, in order.

## At a glance

| | Weekend home (the hub) | Main home |
| --- | --- | --- |
| **Role** | Runs the shared services for both homes | Stays simple: alerts and history only |
| **Rack** | 20U open frame | 12U open frame (being built) |
| **Proxmox host** | ASUS NUC 15 Pro Slim (replaced an Intel NUC 7 on Dec 12, 2026) | The old NUC 7, running Proxmox here since Dec 13, 2026 |
| **[Home Assistant](../automation/home-assistant.md)** | VM on Proxmox; the main integration hub | VM on Proxmox; watches the house, sends alerts and history |
| **Everyday control** | [Apple Home](../automation/apple-home.md) (Hue direct, HA's HomeKit Bridge for the rest) | Apple Home, unchanged |
| **Storage** | 2-bay NAS, nightly backups, copied to B2 | Backs up to B2, and to the weekend home's NAS over [Tailscale](../platform/remote-access.md) |
| **Data** | [InfluxDB](../data/grafana.md) and Grafana for both homes | Sends history to the weekend home |
| **Network** | Fiber in bridge mode, [eero](../platform/network.md) Max 7 + eero Pro 6 mesh | Fiber gateway in bridge mode, eero Max 7 + eero Outdoor 7 |
| **Accessories** | ~86 in Apple Home | ~19 in Apple Home |

**Why one hub:** InfluxDB, Grafana, the NAS and the web apps need a real box and storage; running them twice is twice the work. The main home only needs enough local brains to keep alerting and recording when the internet between the houses is down, so its Home Assistant buffers and catches up.

**Why the two LANs need different ranges:** Tailscale routes each home by subnet. Both eeros started on the same default range, so the main home was moved to a different `/24` before joining the tailnet. If you'll ever join two places, pick different ranges up front.

```mermaid
flowchart TB
  subgraph Internet
    CF["Cloudflare<br/>(Tunnel + Access)"]
    B2[("Backblaze B2")]
    GH["GitHub issues"]
    TS(("Tailscale"))
  end
  subgraph W["Weekend home"]
    WR["eero router"] --- WS["24-port switch"]
    WS --- NUC["Proxmox NUC<br/>HA VM · InfluxDB/Grafana CT · web CT"]
    WS --- NAS["NAS"] & MAC["Mac mini"] & PIS["Raspberry Pis<br/>DNS · radio"] & HUBS["Hubs: Hue, cameras,<br/>alarm, weather"]
    UPS["UPS"] -. USB/NUT .- NUC
  end
  subgraph M["Main home"]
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

## Runbook conventions

- **Placeholders.** `<weekend-lan>` and `<main-lan>` are each home's subnet; `<pve-ip>`, `<ha-ip>`, `<nas-ip>` and so on are reserved addresses; `<your-domain>` is your domain. Keep every real address in one `hosts.yaml` in your repo, and have a small script fill the placeholders in your docs.
- **Who types passwords.** Every password is typed by a person and goes straight into the password manager. When Claude drives a browser (it did much of this through Chrome), it stops at each password prompt.
- **Notes in italics** under a step record what actually happened. Keep doing that in yours.
- **Phases keep their numbers** even when they're done out of order, so issues and commits can point at them. The [roadmap](../roadmap.md) says what to do next.
