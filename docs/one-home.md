# One-home variant

The main setup spans [two homes](houses/index.md). This page is the variant for **one home**: the same design with the second home and the links between them taken out. It covers what you actually need, what's worth adding, and what you can skip. Follow it top to bottom.

Each piece is marked:

- :material-check-circle:{ title="Needed" } **Needed:** the core. Without it, the rest doesn't hang together.
- :material-thumb-up:{ title="Recommended" } **Recommended:** cheap or free, and you'll be glad you did it.
- :material-plus-circle-outline:{ title="Optional" } **Optional:** nice to have. Add it when you want it, in any order.
- :material-close-circle-outline:{ title="Skip" } **Skip with one home:** only needed when there are two homes.

## The one-home picture

```mermaid
flowchart TB
  isp["ISP box<br/>bridge mode"] --> rt["Router / mesh<br/>(eero or similar)"]
  rt --> sw["Switch"]
  sw --> pc["Small PC · Proxmox"]:::need
  ups["UPS with USB"]:::need -. "USB · NUT" .-> pc
  pc --> ha["Home Assistant VM"]:::need
  pc --> db["InfluxDB + Grafana<br/>containers"]:::rec
  pc -. optional .-> web["Web container<br/>Cloudflare Tunnel"]:::opt
  ha --> db
  sw --> nas["NAS or backup disk"]:::need
  pc -- "nightly backups" --> nas
  ha -- "daily backups" --> nas
  nas -- encrypted --> b2[("Backblaze B2")]:::need
  you["Your phone"] -- Tailscale --> pc
  ha -- failures --> gh["GitHub issues"]:::rec
  ha <--> apple["Apple Home<br/>(or HA's own app)"]
  classDef need fill:#c8e6c9,stroke:#1b5e20,color:#1b5e20,stroke-width:2px
  classDef rec fill:#bbdefb,stroke:#0d47a1,color:#0d47a1
  classDef opt fill:#eeeeee,stroke:#757575,color:#424242,stroke-dasharray: 5 5
```

<small>Green is needed, blue is recommended, dashed gray is optional.</small>

## What's needed vs optional

| Piece | Tier | Why | Details |
| --- | --- | --- | --- |
| **One router** (ISP box in bridge mode) | Needed | No double NAT, one place for DHCP reservations | [Network](platform/network.md) |
| **Reserved IPs** for every box with a job, written down | Needed | Everything else points at them | [Network](platform/network.md) |
| **A small PC running Proxmox** | Needed | One box for HA and everything after it; whole-VM backups and snapshots | [Runbook, Phase 2](runbooks/weekend-house.md#phase-2-proxmox-on-the-nuc) |
| **Home Assistant OS as a VM** | Needed | The brains: integrations, automations, alerts | [Home Assistant](automation/home-assistant.md) |
| **Tailscale** with the Proxmox host as subnet router | Needed | Reach everything from anywhere with **no open ports** | [Remote access](platform/remote-access.md) |
| **A UPS with USB**, wired to the Proxmox host (NUT) | Needed | Clean shutdowns and a "power out" alert | [Backups and power](platform/backups.md#power) |
| **Local backups** (a NAS, or at least a USB disk) | Needed | Nightly Proxmox and daily HA backups | [Backups](platform/backups.md) |
| **Off-site backups** (Backblaze B2) | Needed | A house fire or a dead NAS doesn't take everything | [Backups](platform/backups.md) |
| **A restore test** | Needed | Untested backups are a guess | [Backups](platform/backups.md#restore-test) |
| **A password manager** and a credentials checklist | Needed | Every rebuild becomes a lookup | [Credentials checklist](platform/backups.md#credentials-checklist) |
| **HA config in Git** | Recommended | Undo any change; a record of what you did | [Home Assistant](automation/home-assistant.md#config-in-git) |
| **A runbook** in a private repo | Recommended | The only documentation you'll trust later | [Runbooks](runbooks/weekend-house.md) |
| **Failures as GitHub issues** | Recommended | Free, persistent, push to your phone | [Alerts](platform/alerts.md) |
| **Ping checks** on every box, with phone pushes | Recommended | Know when something drops off | [Alerts](platform/alerts.md) |
| **InfluxDB + Grafana** | Recommended | Long-term history that doesn't bloat HA's backups; dashboards | [InfluxDB and Grafana](data/grafana.md) |
| **Matter devices** paired to Apple Home, shared to HA | Recommended when buying new | Local, multi-admin, no cloud | [Apple Home](automation/apple-home.md) |
| **Apple Home notes:** screenshots of rooms, scenes and automations, and a photo of every setup code | Recommended (if you use Apple Home) | Free, and enough to rebuild by hand | [Apple Home](automation/apple-home.md#moving-without-losing-names-rooms-scenes-or-automations) |
| Controller for HomeKit, for one month | Optional | Only for a big move (replacing a bridge, rebuilding a home): it re-assigns scenes and automations to new accessories | [Apple Home](automation/apple-home.md#moving-without-losing-names-rooms-scenes-or-automations) |
| JetKVM (remote screen and BIOS) | Optional | Only if the house isn't where you live | [Runbook, Phase 2](runbooks/weekend-house.md#phase-2-proxmox-on-the-nuc) |
| A second Tailscale subnet router (e.g. a Mac mini) | Optional | Remote access survives the Proxmox box being down | [Remote access](platform/remote-access.md) |
| Two DNS Pis with AdGuard Home | Optional | Ad blocking and local DNS | [Runbook, Phase 7](runbooks/weekend-house.md#phase-7-dns-monitoring-and-alerts) |
| Nabu Casa | Optional | Easiest remote access for the HA phone app; some integrations (Rachio webhooks) need it | [Home Assistant](automation/home-assistant.md#remote-access) |
| Cloudflare Tunnel + Access | Optional | Only if you host a website or want browser access without Tailscale | [Public names](platform/public-access.md) |
| Weather station | Optional | Great data, and the source of the weather report | [Weather](data/weather.md) |
| Camera pictures saved and described | Optional | | [Cameras](data/cameras.md) |
| AI daily and weekly digests | Optional | The fun part, once history exists | [Digests](data/digests.md) |
| Entity service | Optional | Only once you have ~100 devices and dashboards fighting over names | [Entity service](data/entities.md) |
| Radio (ADS-B, APRS) | Optional | A hobby on top | [Radio](extras/radio.md) |
| Energy monitoring, Scrutiny, Loki, Homepage, local AI | Optional | | [Optional projects](extras/optional.md) |
| Tailscale rules for a second site | Skip | Two homes only | |
| Separate InfluxDB bucket and "watch each other" alerts | Skip | Two homes only | |
| Moving the LAN to a non-default range | Skip, unless you'll ever connect a second place | Tailscale can't route two sites on the same range | [Network](platform/network.md) |

## Shopping list

### Needed

| Item | Notes |
| --- | --- |
| A small PC: 4+ cores, 16–32 GB RAM, an NVMe SSD | A used Intel NUC is fine. 16 GB runs HA, InfluxDB and Grafana easily; go 32 GB if you'll host web apps or databases. A Home Assistant Green works if you only want HA, but you lose Proxmox |
| A UPS with a USB port | Any CyberPower or APC that NUT supports |
| A 2-bay NAS with one large CMR drive | Or, at a minimum, a USB disk attached to the Proxmox host |
| A Backblaze B2 account | Under $1/month for a typical homelab's backups |
| A password manager | |

### Recommended

| Item | Notes |
| --- | --- |
| A router with built-in Thread (recent eero) or Apple home hubs | For Matter over Thread |
| A small rack or shelf, patch cables, labels | Tidy is easier to fix |

### Optional

See the [bill of materials](bom.md) for everything in the two-home setup, with models and prices.

## Build order

The full commands and gotchas for each phase are in the [weekend home runbook](runbooks/weekend-house.md). This is the order, with the tier of each step.

### Phase 1: Prep (from your phone) · Needed

- [ ] Screenshot Apple Home's rooms, scenes and automations, photograph every accessory's setup code, and back up anything you're replacing (Homebridge, etc).
- [ ] Make the accounts and put every key in the password manager: Tailscale, Backblaze B2 (a private bucket and a key limited to it), GitHub (a token with Issues read/write on your homelab repo only).
- [ ] Make a private Git repo for your runbook (the [weekend home runbook](runbooks/weekend-house.md) is a good template).

### Phase 2: Proxmox · Needed

- [ ] BIOS: virtualization on, *After Power Failure → Power On*.
- [ ] Install Proxmox VE (ZFS, even on one disk, so you can add a mirror later). Static IP, reserved in the router.
- [ ] Run the community post-install script (no-subscription repo, updates).

### Phase 3: Tailscale · Needed

- [ ] Subnet router on the Proxmox host; Tailscale on your phone and laptop.
- [ ] Check from cellular that Proxmox opens. From now on you can do everything remotely.

### Phase 4: Home Assistant · Needed

- [ ] HAOS VM ([script](automation/home-assistant.md#the-vm)). Reserve its IP. Onboard, 2FA on.
- [ ] Recommended: `/config` into its own Git repo, with `packages/` for each feature.

### Phase 5: Backups and power · Needed

- [ ] NAS shares for Proxmox and HA backups.
- [ ] Nightly Proxmox backups of every guest; daily HA backups to the NAS.
- [ ] UPS USB to the Proxmox host, NUT, HA's NUT integration.
- [ ] **Restore test.**

### Phase 6: Integrations · Needed

- [ ] Add integrations one at a time, on purpose.
- [ ] Recommended: Matter and native HomeKit devices pair straight to Apple Home, then share to HA. Everything else goes through HA's HomeKit Bridge.

### Phase 7: Monitoring and alerts · Recommended

- [ ] Ping checks on every box with phone pushes after 5 minutes down.
- [ ] Proxmox, backup and UPS alerts relayed through HA to GitHub issues.

### Phase 8: Off-site backup · Needed

- [ ] Backrest on the NAS copies the backup shares to B2, encrypted. **Raise B2's daily storage cap** above the free 10 GB.
- [ ] Save the restic password. Without it the off-site backup is unreadable.

### Phase 9: History and dashboards · Recommended

- [ ] InfluxDB and Grafana as Proxmox containers; HA and Proxmox write to InfluxDB.
- [ ] Turn data collection on now; build three or four dashboards in a few weeks.

### After that · Optional, any order

DNS Pis, device swaps to Matter, a weather station, the digests, camera pictures, a web container behind Cloudflare, radio, energy monitoring. Pick what you'll use.

## Running costs for one home

| | Per month |
| --- | --- |
| Electricity for a NUC, NAS, switch and UPS (~40–60 W) | ~$4–7 at 15¢/kWh |
| Backblaze B2 | under $0.50 |
| Tailscale, GitHub, Proxmox, InfluxDB, Grafana | $0 |
| Nabu Casa (optional) | ~$5.42 |
| **Total** | **~$5–13** |

## Common questions

**Do I need Proxmox, or can I just run HA Green / a Pi?** If all you want is Home Assistant, a Green is simpler. Proxmox earns its place once you want InfluxDB and Grafana beside it, whole-VM backups and restores, or a second service later.

**Do I need a NAS?** You need *somewhere* for local backups that isn't the Proxmox box. A NAS also gives Time Machine and a place for camera pictures. A USB disk plus B2 is the minimum.

**Apple Home or Home Assistant as the main app?** This setup keeps Apple Home for everyday use because everyone in the house already knows it, and uses HA for what Apple Home can't do. If your household doesn't use Apple devices, HA's own app works fine as the front end.

**Do I need Cloudflare?** No. Tailscale covers remote access. Cloudflare only matters if you host a public website or want browser access from devices without Tailscale.
