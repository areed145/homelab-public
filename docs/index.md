# Two-house homelab

This site describes a smart home and homelab that spans two houses: what is running today, what is planned, and how to build something like it. It was written for a friend who wants to set up something similar, so every page explains the *why* as well as the *what*.

!!! note "What's left out"
    Addresses, names, IP addresses, hostnames, domains, account IDs, serial numbers and tokens have all been removed or replaced with placeholders like `<lan-subnet>` or `<your-domain>`. Where an example address appears, it's a made-up one.

## The setup in one paragraph

There are two houses. The **weekend house** is the hub: a 20U rack with a small Intel NUC running **Proxmox**, a NAS, a UPS, a few Raspberry Pis and a Mac mini. It runs **Home Assistant**, **InfluxDB** and **Grafana** for both houses, plus a firewalled container that serves a couple of personal web apps through a **Cloudflare Tunnel**. The **main house** stays an **Apple Home** house, with a small 12U rack and its own Proxmox box running Home Assistant just for alerts and history. The two houses are joined by **Tailscale**. Every failure opens a **GitHub issue**, every config lives in **Git**, and every morning **Claude** writes a digest of what happened in the house the day before.

```mermaid
flowchart TB
  subgraph W["Weekend house (hub)"]
    PVE["Proxmox on a NUC"]
    HA1["Home Assistant VM"]
    DB["InfluxDB + Grafana"]
    WEB["Web container<br/>(Cloudflare Tunnel)"]
    NAS["NAS"]
    PVE --> HA1 & DB & WEB
    PVE -- nightly backups --> NAS
  end
  subgraph M["Main house"]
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
6. **Everything is written down.** Each house has a runbook in phases with checkboxes; tick them as you go and fix the instructions when reality differs.
7. **Remote access comes before anything risky,** so every later step can be done from anywhere and there's always a way back in.

## Where to start

- **Setting up one home? Start with [Start here: one home](build-your-own.md).** It marks every piece as needed, recommended or optional, with a shopping list and build order.
- **[Architecture](architecture/index.md):** diagrams of both houses, the network, remote access, backups, alerts and data.
- **[Bill of materials](bom.md):** everything installed, bought and still to buy, with prices.
- **[Runbooks](runbooks/index.md):** the step-by-step builds for each house, with notes on what actually happened.
- What's in each house: [The houses](houses/index.md). Monthly bill: [Running costs](costs.md).
- What's next: [Roadmap](roadmap.md).
- The mistakes, so you don't repeat them: [Lessons learned](lessons.md).
