<p align="center" markdown>
![Homelab logo](assets/logo.svg){ .hero-logo width="200" }
</p>

# Homelab

A smart home and homelab built on Proxmox, [Home Assistant](automation/home-assistant.md) and [Apple Home](automation/apple-home.md), with [InfluxDB](data/grafana.md) and Grafana for history, [Tailscale](platform/remote-access.md) for remote access, [Backblaze B2](platform/backups.md) for off-site backups, [GitHub issues](platform/alerts.md) for alerts, and a [daily digest](data/digests.md) written by Claude. These docs cover what's running, what's planned, and how to build it yourself.

## Pick your path

<div class="grid cards" markdown>

-   :material-home-group:{ .lg } **Two homes: the main setup**

    ---

    The full build across a main home and a weekend home: architecture, both homes, their racks, runbooks and the roadmap. Start here.

    [:octicons-arrow-right-24: Two homes](houses/index.md)

-   :material-home-outline:{ .lg } **One home: the variant**

    ---

    The same design cut down to a single home: what's needed, what's recommended, what's optional, with a shopping list and a build order.

    [:octicons-arrow-right-24: One-home variant](one-home.md)

</div>

## How it fits together

There are two homes. The **weekend home** is the hub: a 20U rack with a small Intel NUC running **Proxmox**, a NAS, a UPS, a few Raspberry Pis and a Mac mini. It runs **Home Assistant**, **InfluxDB** and **Grafana** for both homes, plus a firewalled container that serves a personal website through a **[Cloudflare Tunnel](platform/public-access.md)**. The **main home** stays an **Apple Home** house, with a small 12U rack and its own Proxmox box running Home Assistant for alerts and history. The two are joined by **Tailscale**. Every failure opens a **GitHub issue**, every config lives in **Git**, and every morning **Claude** writes a digest of the day before.

```mermaid
flowchart TB
  subgraph W["Weekend home (hub)"]
    PVE["Proxmox on a NUC"]
    HA1["Home Assistant VM"]
    DB["InfluxDB + Grafana"]
    WEB["Web container<br/>(Cloudflare Tunnel)"]
    NAS["NAS"]
    PVE --> HA1 & DB & WEB
    PVE -- nightly backups --> NAS
  end
  subgraph M["Main home"]
    PVE2["Proxmox on a NUC"]
    HA2["Home Assistant VM"]
    AH["Apple Home hubs"]
    PVE2 --> HA2
  end
  HA2 -- "history (Tailscale)" --> DB
  PVE2 -- "backups (Tailscale)" --> NAS
  NAS -- encrypted --> B2[("Backblaze B2")]
  HA1 & HA2 -- failures --> GH["GitHub issues"]
  DB --> DIG["Daily digest<br/>(Claude)"]
  You["Phone / laptop"] -- Tailscale --> W & M
  You -- "Cloudflare Access" --> WEB
```

## Design rules

These rules drove almost every decision. They're worth copying even if nothing else is.

1. **Nothing at home is open to the internet.** No port forwards. Remote access is Tailscale (outbound only); public names leave through one outbound Cloudflare Tunnel from a container whose firewall lets it reach only the handful of ports it serves.
2. **The homelab stands on its own.** Alerts, history and dashboards are collected and stored at home and keep working if the internet, Cloudflare or any web app is down.
3. **Apple Home stays the everyday interface.** Devices pair straight to Apple Home where they can (Matter, native HomeKit). Home Assistant adds history, alerts and the things Apple Home can't do, and shares the rest back through its HomeKit Bridge.
4. **No secrets in Git.** Passwords, tokens and keys live in a password manager, in git-ignored `secrets.yaml`, or in mode-600 `.env` files on the host.
5. **Every failure becomes a GitHub issue.** Closed issues are the incident log.
6. **Everything is written down.** Each home has a runbook ([weekend](runbooks/weekend-house.md), [main](runbooks/main-house.md)) in phases with checkboxes; tick them as you go and fix the instructions when reality differs.
7. **Remote access comes before anything risky,** so every later step can be done from anywhere and there's always a way back in.

## How these docs are organized

| Section | What's in it |
| --- | --- |
| [Getting started](houses/index.md) | Pick a path: the [two-home setup](houses/index.md) or the [one-home variant](one-home.md), with what's needed and the build order |
| [Concepts](architecture/index.md) | The architecture diagrams and what each home is: the [weekend home](houses/weekend-house.md) hub and the [main home](houses/main-house.md) |
| [Guides](runbooks/weekend-house.md) | The runbooks for each home, then the [infrastructure](platform/index.md), the [smart home](automation/index.md) and [data and reports](data/index.md) |
| [Reference](bom.md) | The bill of materials and the monthly [running costs](costs.md) |
| [Operations](platform/backups.md) | Keeping it running: [backups and power](platform/backups.md), [alerts](platform/alerts.md), [replacing the Proxmox host](runbooks/host-swap.md) and [lessons learned](lessons.md) |
| [Project](project/index.md) | The [roadmap](roadmap.md), the change history and how to work on these docs |
