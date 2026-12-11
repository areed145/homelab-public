# Runbooks

Each house has a runbook: phases in order, each a checklist. These are the real runbooks with the identifying details taken out, and with the notes about what actually happened kept in, because those notes are where most of the value is.

| Runbook | What |
| --- | --- |
| [Weekend house](weekend-house.md) | The full build: Proxmox, Tailscale, Home Assistant, backups, Apple Home, DNS and alerts, B2, device swaps, InfluxDB and Grafana, then the optional phases |
| [Main house](main-house.md) | A lighter second site: Apple Home rebuild, rack and network, Proxmox + HA, backups to the first house, alerts both ways |
| [Moving to a new Proxmox host](host-swap.md) | Replacing the hub's NUC with no lost telemetry: live-migrating Home Assistant, a minute of downtime per container, and backfilling InfluxDB |
| [Start here: one home](../build-your-own.md) | The one-home version: needed vs optional, shopping list and build order |

## Conventions

- **Placeholders.** `<weekend-lan>` and `<main-lan>` are each house's subnet, `<pve-ip>`, `<ha-ip>`, `<nas-ip>` and so on are reserved addresses, and `<your-domain>` is your domain. Keep every real address in one `hosts.yaml` in your repo, and have a small script fill the placeholders in your docs.
- **Who types passwords.** Every password is typed by a person and goes straight into the password manager. When Claude drives a browser (it did much of this through Chrome on a laptop), it stops at each password prompt.
- **Notes in italics** under a step record what actually happened. Keep doing that in yours.
- **Phases keep their numbers** even when they're done out of order, so issues and commits can point at them. A separate [roadmap](../roadmap.md) says what to do next.
