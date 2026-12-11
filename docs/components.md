# Components

One page per building block. Both the [two-home setup](houses/index.md) and the [one-home variant](one-home.md) are made from these; the house pages say which ones each home uses, and the [architecture diagrams](architecture/index.md) show how they connect.

## Platform

| Page | What it covers |
| --- | --- |
| [Network](platform/network.md) | ISP box in bridge mode, eero as the only router, subnets, DNS, Thread |
| [Remote access (Tailscale)](platform/remote-access.md) | Subnet routers, no open ports, the break-glass paths |
| [Backups and power](platform/backups.md) | NAS, Backblaze B2, Home Assistant and Proxmox backups, the UPS and clean shutdowns |
| [Alerts](platform/alerts.md) | Every failure becomes a GitHub issue, and closes itself when it's fixed |
| [Public names (Cloudflare)](platform/public-access.md) | A tunnel for the web apps, Grafana and the entity service, behind Cloudflare Access |

## Automation

| Page | What it covers |
| --- | --- |
| [Home Assistant](automation/home-assistant.md) | HA OS as a Proxmox VM, integrations, config in Git |
| [Apple Home and HomeKit Bridge](automation/apple-home.md) | Apple Home stays the everyday interface; HA fills the gaps |

## Data

| Page | What it covers |
| --- | --- |
| [InfluxDB and Grafana](data/grafana.md) | Long-term history and the dashboards, provisioned from Git |
| [Weather station](data/weather.md) | The Tempest, read locally, and the evening weather report |
| [Cameras](data/cameras.md) | eufy on a HomeBase, no subscription, pictures in the timeline and digest |
| [Daily and weekly digests](data/digests.md) | Claude writes up yesterday every morning, and the week on Sundays |
| [Entity service](data/entities.md) | Which devices are the same thing, and how everything connects |

## Extras

| Page | What it covers |
| --- | --- |
| [Radio (ADS-B and APRS)](extras/radio.md) | Spare Pis as aircraft and packet radio receivers |
| [Optional projects](extras/optional.md) | Energy monitoring and other things to add later |

What each piece costs is in the [bill of materials](bom.md) and [running costs](costs.md).
