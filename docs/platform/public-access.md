# Public names (Cloudflare)

A couple of personal web apps used to run on a paid host. They now run at the [weekend home](../houses/weekend-house.md), in one firewalled container, published through a **Cloudflare Tunnel**. The same tunnel carries **Trends** (the [Grafana](../data/grafana.md) dashboards), the [entity service](../data/entities.md) and [Home Assistant](../automation/home-assistant.md) on their own names, all behind **Cloudflare Access**.

```mermaid
flowchart TB
  v["Visitor"] --> cf["Cloudflare DNS + TLS"]
  cf -->|"public pages"| t["Tunnel<br/>(outbound from the container)"]
  cf --> a{"Access<br/>passkey"} --> t
  t --> site["Personal site"]
  t --> g["Trends<br/>nginx → Grafana"]
  t --> e["Entity service"]
  t --> h["Home Assistant<br/>+ its own login"]
```

## The container

- **One unprivileged LXC** (Debian 13, nesting on for Docker), 4 cores, 12 GB RAM, 40 GB disk.
- **Proxmox firewall on the container:** inbound only from the LAN to the app ports and ping; outbound to the internet, the router's DNS, InfluxDB, and the three services the tunnel carries. Nothing else on the LAN or the tailnet, so a compromised app can't reach the NAS, the Proxmox UI or HA's other ports.
- **Docker Compose:** the app(s), Pocket ID, the [digest](../data/digests.md), and `cloudflared`, which starts once the tunnel token is in `.env`.
- **Secrets** only in mode-600 `.env` files on the container, typed at hidden prompts. Never in Git.
- **Trusted proxies:** the app trusts `X-Forwarded-For` only from cloudflared's Docker network, so a client address can't be forged.
- **Backups:** the nightly Proxmox job covers the container, including app data and its own database dumps.
- **Health:** HA checks both the local and the public `/healthz` every minute; both are on the dashboards and in push alerts.

**Trade-off:** the sites go down when the house loses internet or the UPS runs out. For personal sites with ~120 Mbps of upload, that was worth saving the monthly hosting bill.

## Cloudflare Access

- **Zero Trust Free** (up to 50 users), login by **passkey** since Dec 18, 2026, through [Pocket ID](https://pocket-id.org/), a small self-hosted sign-in service in the same container. (It was a one-time email code before.) Pocket ID's own name is public, because Access sends you there to sign in.
- One reusable policy (allow, one email address) and two apps: **Homelab admin** (trends., entity., ha.) and **Site sign-in** (only the site's sign-in path; the rest of the site is public).
- **Grafana** signs in the user from Access's email header (`auth.proxy`). **Home Assistant** trusts `X-Forwarded-For` from the container (Settings → System → Network → HTTP server) and keeps its own login behind Access.
- The site checks Access's signed token itself and starts its own session; inside the house (LAN or [Tailscale](remote-access.md)) no sign-in is needed.
- **The HA iPhone app can't get through Access,** so it stays on Nabu Casa (or Tailscale).
- **The main home has a tunnel of its own** since Dec 20, 2026, in a small container on its Proxmox host. It carries only the [Sky Cam](../data/sky-cam.md)'s status page, behind the same sign-in. The hub's container is firewalled off from the main home's network, so it can't carry it.

## Setting up the tunnel

1. Add your domain to Cloudflare (Free) and switch the registrar's nameservers.
2. **Networking → Tunnels → Create.** Put the token in the container's `.env` first: the setup page waits until cloudflared connects.
3. Test on a throwaway hostname before cutting over.
4. **Cloudflare won't route a hostname that still has an old A/CNAME record.** Delete the old ones first.

## Push-to-deploy

A GitHub Actions **self-hosted runner** on the Proxmox host connects out to GitHub (no ports opened). Its jobs check out no code and can run exactly one root command, a small `homelab-deploy` wrapper with a fixed list of targets. The container builds each app straight from its GitHub repo's `Dockerfile` (the repo URL is the build context: no registry), records a GitHub **deployment**, and **rolls back to the previous image** if the new one isn't healthy in 2 minutes. A 10-minute timer that compares `git ls-remote` is kept as a fallback.
