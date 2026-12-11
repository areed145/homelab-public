# Optional projects

## Energy monitoring

| Option | Measures | In [Home Assistant](../automation/home-assistant.md) | Trade-off |
| --- | --- | --- | --- |
| Shelly EM Gen3 | Whole home (two clamps) | Native, local | No per-circuit detail |
| **Emporia Vue 3, 16 circuits** (bought) | Whole home + 16 circuits | Community integration via Emporia's cloud; local only if reflashed with ESPHome | Cloud by default |
| Eve Energy plugs | Each plugged-in device | Matter | |
| The UPS | The rack | NUT | Rack only |

Have an electrician fit the panel clamps: the main lugs stay live with the main breaker off.

## The rest

| Project | What | Status |
| --- | --- | --- |
| **Drive health** | Scrutiny on the NAS and a collector on the Proxmox host; alerts through HA | Soon: the new host runs on one SSD until a mirror is added |
| **HTTPS names inside the house** | A Caddy container serving `https://ha.home.arpa` and friends | Not started; Cloudflare names cover outside access |
| **Homepage** | A start page with live status for every service, on a DNS Pi | Not started |
| **Logs** | Loki in a container, [Grafana](../data/grafana.md) Alloy on the host and Pis | Not started |
| **Local AI** | Ollama on the Mac mini (M4, 16 GB fits 7–8B models) | When a use appears |
| **Drop Nabu Casa** | iPhone app over [Tailscale](../platform/remote-access.md) with VPN On Demand | Later; Rachio's webhooks are the only blocker |
| **NAS stats** | Glances on the NAS, read by HA: "days until 90% full" | Done |
| **The host's own data** | Disk use from Proxmox storage pools, temperatures from Glances on the host | Done |
