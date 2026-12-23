# Roadmap

What's next, in order, across both homes. The runbooks ([weekend home](runbooks/weekend-house.md), [main home](runbooks/main-house.md), [new Proxmox host](runbooks/host-swap.md)) keep their phase numbers; this page is the order to do them in.

## Done recently

- **[The host swap](runbooks/host-swap.md)** (Dec 12, 2026): the NUC 15 is the weekend home's Proxmox host. The NUC 7 went to the main home the same day, to be wiped and reused.
- **[Homebridge retired](automation/apple-home.md):** Hue goes into Apple Home directly over Matter, the rest through Home Assistant's HomeKit Bridge. The HomePods are in Home Assistant as media players.
- **[Radio](extras/radio.md):** the freed Pis became an ADS-B receiver and an APRS iGate, ahead of DNS. Both feed InfluxDB and a Radio dashboard in [Grafana](data/grafana.md).
- **A Lights dashboard** in Grafana: every light by room, colored by brightness.
- **[The main home's NUC 7](runbooks/main-house.md#phase-3-proxmox-and-home-assistant-on-the-nuc-7)** (Dec 13, 2026): RAM up to 32 GB with a second stick, reset in place over its web shell (no monitor needed), and now running Proxmox with the Home Assistant VM. Its config is in Git, 2FA is on, it backs up daily to B2 and nightly to the weekend home's NAS, and both it and HA are Tailscale subnet routers.
- **Integrations at the main home:** the weather station, the shed camera, the Apple TV, the HomePod mini and the ecobee are in Home Assistant.
- **History and watching each other:** the main home's HA writes to InfluxDB at the weekend home, GitHub alerts are on, and each house now watches the other.
- **[Two homes in the entity service](data/entities.md):** every thing has a house (weekend, main or shared), the main home's Proxmox metrics go to a bucket of their own, and Grafana's Device map and Device page have a House choice.
- **The main home in Grafana like the weekend home** (Dec 13, 2026): a House dropdown on Weather, Climate and Home Assistant switches them between the homes, and the main home's rooms are named from its Home Assistant Areas. Its HA now sends the same health numbers as the weekend home's (database size, unavailable entities, automation runs, the coldest room), and records each successful VM backup reported by its Proxmox host. The Homelab dashboard has a live main-home row, and a cold-room alert covers both homes. The weekend home now follows the main home's two Tailscale nodes too, and the main home's history gets the same forever hourly rollup.
- **The main home's housekeeping matches the weekend home's** (Dec 13, 2026): its Proxmox configs are recorded nightly into Git, a merged HA config change deploys itself within seconds, Ping checks push to the phone after 5 minutes down, HA has a home dashboard like the weekend home's, the sprinklers are in HA, and the weather cross-check and the eero speed test are on.
- **The main home's eero Beacon** has a ping check. That home runs an eero Max 7 with one Beacon, which serves the eave lights' Wi-Fi.
- **The [digest](data/digests.md)** knows the owner's own truck, and tells a visitor at the front door from someone walking through the side gap.
- **[Sky Cam](data/sky-cam.md)** (Dec 18 to 23, 2026): a camera on the main home's shed that photographs storms and low planes. Its tracker moved from a container to a Raspberry Pi 5 in the shed on Dec 21, with its own ADS-B receiver, and since Dec 22 it follows planes that turn and each storm gets a video in Grafana.
- **[Passkey sign-in](platform/public-access.md#cloudflare-access)** (Dec 18, 2026): Cloudflare Access signs in with a passkey through a self-hosted Pocket ID, instead of an emailed code.
- **The site's [ADS-B page](extras/radio.md)** can hide overflights.

## 1. At the main home: what's left

1. The companion app (and its Thread credentials sync) and a BIOS check.
2. The UPS once it's bought.
3. **Waiting, by choice:** the TVs, the shed camera check, the Govee eave lights and the leak sensors.
4. A ping check for the camera, and phone alerts, as those devices land; then the outage tests both ways.
5. Rack parts (switch, patch panel, power strip, **2U UPS with USB**), Ethernet to the office, then the NUC onto its shelf.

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
