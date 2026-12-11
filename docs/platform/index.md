# Infrastructure

The plumbing everything else sits on: the network, a way in from anywhere, backups and power, and alerts when something breaks. Build these first; both the [two-home setup](../houses/index.md) and the [one-home variant](../one-home.md) start here.

| Page | What it covers |
| --- | --- |
| [Network](network.md) | ISP box in bridge mode, eero as the only router, subnets, DNS, Thread |
| [Remote access (Tailscale)](remote-access.md) | Subnet routers, no open ports, the break-glass paths |
| [Public names (Cloudflare)](public-access.md) | A tunnel for the web apps, Grafana and the entity service, behind Cloudflare Access |
| [Backups and power](backups.md) | NAS, Backblaze B2, Home Assistant and Proxmox backups, the UPS and clean shutdowns |
| [Alerts](alerts.md) | Every failure becomes a GitHub issue, and closes itself when it's fixed |

The [architecture diagrams](../architecture/index.md) show how these connect across both homes. Next: the [smart home](../automation/index.md) that runs on top.
