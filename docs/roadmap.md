# Roadmap

What's next, in order, across both homes. The runbooks ([weekend home](runbooks/weekend-house.md), [main home](runbooks/main-house.md), [new Proxmox host](runbooks/host-swap.md)) keep their phase numbers; this page is the order to do them in.

## 1. From anywhere, now

- Order the [main home](houses/main-house.md)'s rack parts (switch, patch panel, power strip, **2U UPS with USB**) and three Eve Water Guards.
- ~~Host-swap prep: every password and token into the password manager; JetKVM Cloud 2FA.~~ Done.
- ~~Switch HA's VM to a portable CPU type, with its next update.~~ Done.
- **A restore test:** last night's HA backup from B2, and a VM backup from the NAS to a spare ID.

## 2. At the main home

- ~~Build the NUC 15 and install Proxmox.~~ Done.
- Rack and network: mount the rack, reserve addresses, move the weather hub, wire the UPS.

## 3. Next weekend-house visit

1. ~~**[The host swap](runbooks/host-swap.md)**~~: done Dec 12, 2026. The NUC 15 is the weekend home's Proxmox host; the NUC 7 goes to the main home to be wiped.
2. [Apple Home](automation/apple-home.md) cleanup: Hue directly into Apple Home, the HomeKit Bridge codes, re-assign scenes and automations, then **retire Homebridge**.
3. Flash the two DNS Pis.
4. Device swaps for parts already there: Eve plugs, Tapo switches, WiiMs, Govee path lights, lock batteries.
5. Cable labels.

If time runs short, 1 and 2 matter most.

## 4. The week after, from anywhere

- Watch the new host for a week.
- DNS: AdGuard on both Pis, Portainer, point the router at them, the unplug test.
- Remaining phone alerts as devices land in HA; the power station's integration.
- Dashboard placeholders filled with real entities.
- Write down the host-failure plan; a quarterly restore reminder.

## 5. At the main home, once the NUC 7 is there

1. Wipe it; Proxmox and the HA VM; onboard.
2. [Tailscale](platform/remote-access.md), B2 backups, Proxmox backups to the [weekend home](houses/weekend-house.md)'s NAS, the UPS.
3. Integrations.
4. History in [Grafana](data/grafana.md) (before alerts: the "watch each other" alerts need it).
5. Alerts and monitoring.
6. Leak sensors.

## 6. Later, any order

- **Drive health (Scrutiny):** soon after the swap, since the new host has one SSD.
- **A second SSD** to mirror the new host's ZFS pool.
- **Radio:** [ADS-B](extras/radio.md), APRS and 433 MHz, once antennas and coax are in.
- **Energy:** the Emporia, once an electrician fits the clamps.
- HTTPS names, Homepage, logs, local AI, dropping Nabu Casa.
- **The [digest](data/digests.md) seeing compute:** the web apps' slow queries, and the weekly digest's anomaly flags in the daily one if they prove useful.
- **Frigate:** not planned.
