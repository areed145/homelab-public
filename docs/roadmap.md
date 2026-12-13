# Roadmap

What's next, in order, across both homes. The runbooks ([weekend home](runbooks/weekend-house.md), [main home](runbooks/main-house.md), [new Proxmox host](runbooks/host-swap.md)) keep their phase numbers; this page is the order to do them in.

## Done recently

- **[The host swap](runbooks/host-swap.md)** (Dec 12, 2026): the NUC 15 is the weekend home's Proxmox host. The NUC 7 went to the main home the same day, to be wiped and reused.
- **[Homebridge retired](automation/apple-home.md):** Hue goes into Apple Home directly over Matter, the rest through Home Assistant's HomeKit Bridge. The HomePods are in Home Assistant as media players.
- **[Radio](extras/radio.md):** the freed Pis became an ADS-B receiver and an APRS iGate, ahead of DNS. Both feed InfluxDB and a Radio dashboard in [Grafana](data/grafana.md).
- **A Lights dashboard** in Grafana: every light by room, colored by brightness.
-## 1. At the main home: what's left

1. The companion app (and its Thread credentials sync) and a BIOS check.
2. Proxmox alerts to this house's HA; the UPS once it's bought.
3. **Waiting, by choice:** the TVs, the shed camera check, the Govee eave lights and the leak sensors.
4. Phone alerts, Ping checks and the weather cross-check as those devices land; then the outage tests both ways.
5. Rack parts (switch, patch panel, power strip, **2U UPS with USB**), Ethernet to the office, then the NUC onto its shelf.

home's HA writes to InfluxDB at the weekend home, GitHub alerts are on, and each house now watches the other.
- **[Two homes in the entity service](data/entities.md):** every thing has a house (weekend, main or shared), the main home's Proxmox metrics go to a bucket of their own, and Grafana's Device map and Device page have a House choice.
- **A second eero Beacon** at the main home, for the eave lights' Wi-Fi.
- **The [digest](data/digests.md)** knows the owner's own truck, and tells a visitor at the front door from someone walking through the side gap.
- **The site's [ADS-B page](extras/radio.md)** can hide overflights.

## 1. At the main home: the NUC 7

1. Decide how it connects until the office has Ethernet (Proxmox can't bridge Wi-Fi).
2. RAM to 32 GB, wipe it, Proxmox and the HA VM, onboard.
3. [Tailscale](platform/remote-access.md), B2 backups, Proxmox backups to the [weekend home](houses/weekend-house.md)'s NAS, the UPS.
4. Integrations.
5. History in [Grafana](data/grafana.md) (before alerts: the "watch each other" alerts need it).
6. Alerts and monitoring.
7. Rack parts (switch, patch panel, power strip, **2U UPS with USB**) and leak sensors as they arrive.

## 2. From anywhere

- Dashboard placeholders filled with real entities.
- Ping checks for the radio Pis.
- Remaining phone alerts as devices land in HA; the power station's integration.
- Write down the host-failure plan; a quarterly restore reminder, starting with a restore test.

## 3. Next weekend-home visit

1. The Apple TVs into Home Assistant (each shows a PIN on its screen).
2. DNS: plug the Pis into the 6-port USB charger (ordered Dec 13), flash the two DNS Pis, AdGuard on both, Portainer, point the router at them, the unplug test. Until then the router uses the ISP's DNS.
3. Radio antennas (all ordered Dec 13): connect the 1090/978 MHz antenna when its coax arrives Dec 15; the 2 m antenna for APRS arrives Dec 17, its pigtail around Jan 1.
4. Device swaps for parts already there: Eve plugs, Tapo switches, WiiMs, Govee path lights (the lock batteries were replaced Dec 13).
5. Cable labels.

If time runs short, 1 and 2 matter most.

## 4. Later, any order

- **Drive health (Scrutiny):** soon, since the new host has one SSD.
- **A second SSD** to mirror the new host's ZFS pool.
- **More radio:** 433 MHz sensors, 978 MHz UAT, HF spotting.
- **Energy:** the Emporia, once an electrician fits the clamps.
- HTTPS names, Homepage, logs, local AI, dropping Nabu Casa.
- **The [digest](data/digests.md) seeing compute:** the web apps' slow queries, and the weekly digest's anomaly flags in the daily one if they prove useful.
- **Frigate:** not planned.
