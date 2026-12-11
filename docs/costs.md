# Running costs

What the finished setup costs to run each month, beyond what was already being paid (internet, alarm monitoring, a domain). Prices checked late 2026.

| Service | What for | Per month | Per year |
| --- | --- | --- | --- |
| Nabu Casa / Home Assistant Link | Remote HA, Rachio webhooks, cloud HA backup | ~$5.42 | $65 |
| Backblaze B2 | Off-site backups (~20–50 GB; first 10 GB free, then $6.95/TB) | under $0.50 | under $6 |
| Electricity for the rack | ~110 W around the clock, ~80 kWh/month at ~15¢/kWh | ~$12 | ~$145 |
| Tailscale | Personal plan | $0 | $0 |
| Cloudflare | DNS, Tunnel, Zero Trust Free (up to 50 users) | $0 | $0 |
| GitHub | Private repos, issues, Actions (self-hosted runner) | $0 | $0 |
| Proxmox, InfluxDB, Grafana, AdGuard Home, Backrest | Self-hosted (Proxmox no-subscription repo) | $0 | $0 |
| ADS-B feeds | Free; feeders get an upgraded FlightAware account | $0 | $0 |
| Consumables | UPS battery every 3–5 years, lock and sensor batteries | ~$4 | ~$45 |
| Anthropic API | The daily and weekly digests | usage-based | |
| **Total** | | **~$22 + API** | **~$260 + API** |

**Saved:** moving the web apps home from a paid host saved more than the whole list above (~$70/month).

**No subscriptions needed** for eufy (local storage on the HomeBase), Rachio, Tempest, ecobee or eero (AdGuard does the blocking). The main house adds almost nothing: its B2 usage fits in the free tier and its rack adds ~15 W.
