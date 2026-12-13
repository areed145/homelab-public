# Main home runbook

What's in this home is on the [main home](../houses/main-house.md) page; how the runbooks work is under [runbook conventions](../houses/index.md#runbook-conventions).

**End state:** [Apple Home](../automation/apple-home.md) works as before, rebuilt as a home you own, with a HomeView in the kitchen. The ISP gateway is in bridge mode, so the [eero](../platform/network.md) is the only router and Wi-Fi. [Home Assistant](../automation/home-assistant.md), in a VM on Proxmox on the NUC 7 (running since Dec 13, 2026; beside the eero until the office rack is wired), adds leak sensors, the weather station, the shed camera and the TVs, sends phone alerts for leaks, freezing and the shed at night, and opens a [GitHub issue](../platform/alerts.md) when something breaks. It backs up nightly to B2, and Proxmox backs the whole VM up to the [weekend home](../houses/weekend-house.md)'s NAS over [Tailscale](../platform/remote-access.md). It sends history to [InfluxDB](../data/grafana.md) at the weekend home. The UPS's USB goes to the NUC.

| Phases | When |
| --- | --- |
| 1 Prep and Apple Home rebuild | From your phone |
| 2 Rack and network | One session, ~2 hours |
| 3 Proxmox and HA · 4 Remote access and backups · 5 Integrations | Mostly done Dec 13, 2026, in one session. Left: the BIOS check, the companion app, the UPS, the TVs, the camera check and the eave lights |
| 6 Leak sensors | When they arrive (not started) |
| 7 Alerts and monitoring | Started Dec 13: GitHub alerts on, the other house watches this one. The rest waits on the devices |
| 8 History in Grafana | Done Dec 13, except the panels for devices not yet in HA and the outage test |

**No Nabu Casa here:** Apple Home already works remotely through the home hubs, Tailscale reaches Home Assistant, and backups go straight to B2.

---

## Phase 1: Prep and Apple Home rebuild

*The old Apple Home belonged to someone else's Apple ID (you were only an admin), and Apple has no way to transfer ownership. So it was rebuilt as a new home you own.*

- [x] **Controller backup** of the old home (rooms, zones, scenes, automations; not pairings).
- [x] **Setup codes first:** while everything still works, Controller → Setup Codes → scan each accessory's code.
- [x] **New home, you as owner:** Home Settings → Add Home.
- [x] **Home hubs:** the Apple TV and HomePod mini should list as hubs for the new home. If not, sign them into iCloud with your Apple ID.
- [x] **Move the accessories** one at a time: remove (or reset its HomeKit pairing), then add to the new home.
    - ecobee: on the thermostat, Settings → Reset → Reset HomeKit pairing; its room sensors come along.
    - eero: eero app → Settings → Apple HomeKit → remove, then add.
    - Rachio: Rachio app → Settings → Apple Home → reset, then add (zones come with it).
    - Roku TV, Streambar, Soundbar: Roku Settings → Apple AirPlay and HomeKit → reset pairing.
    - [eufy](../data/cameras.md) camera: camera settings → HomeKit → remove, then add.
- [x] **Restore rooms, scenes and automations:** Controller → the backup → Restore into the new home, with *Assign Accessories* matching each old accessory to its re-added one.
- [x] **Tidy up:** sensors into their real rooms, sprinkler zones into Outside, unused zones renamed or hidden.
- [x] **Invite the household** (admin if they should manage it). **Retire the old home** once everything works.
- [x] **HomeView** in the kitchen joins as a home hub; the camera on its camera face. Fresh Controller backup afterwards.

## Phase 2: Rack and network

- [ ] **Look before changing anything:** which devices are on the ISP gateway's Wi-Fi rather than the eero's? Move them to the eero first.
- [ ] **Rack:** mount the 12U; patch panel, switch, shelves, power strip and UPS top to bottom.
- [x] **Bridge mode:** turn off the ISP's "security" add-on and remove its extenders (either blocks bridge mode), allow admin access in the ISP app, then the gateway's admin page → Enable Bridge Mode. Restart the eero. **Undo:** disable bridge mode from a laptop cabled to the gateway, or factory-reset it.
- [x] **Move off the other house's range:** eero → Network settings → DHCP & NAT → Manual IP, a different `/24` for the lease range. Don't save the pre-filled `/16` mask: it would cover the other house's range too. Every device picks up a new address within minutes.
- [ ] **Reserve addresses** for the hubs, TVs and the NUC, and fill in `hosts.yaml`.
- [ ] **Weather hub into the rack:** it's Wi-Fi only, so watch its signal for a day; move it back near a window if the station drops out.
- [ ] **UPS:** switch, eero, gateway, weather hub and the NUC on its battery outlets. **Labels** on both ends of each cable.

## Phase 3: Proxmox and Home Assistant on the NUC 7

*Done Dec 13, 2026. The NUC 7 came from the weekend home on Dec 12. There was no monitor here, so instead of a USB install it was **reset in place** over its own web shell: a script that refuses to run on any other CPU deleted the old guests and the copies of keys the new host now uses (on this disk only, never in GitHub or Tailscale), then renamed it and gave it this house's address. It kept LVM rather than ZFS; the scripts handle either. The USB route below is still the clean way.*

- [x] **RAM to 32 GB:** a second 16 GB DDR4 SO-DIMM in the empty slot.
- [x] *(reset in place instead, Dec 13)* **Wipe and install** Proxmox VE 9 from USB: **ZFS (RAID0)** on the whole SSD. This erases the old host's guests, tokens and keys, which is the point. Static address, root password (**you type it**).
- [ ] **BIOS:** *After Power Failure* still **Power On**, VT-x and VT-d on.
- [x] **Tune** with the post-install script; **repo on the host** with a new read-only deploy key.
- [x] **HA VM** with the same script as the weekend home (VM 100: 2 cores, 6 GB, 32 GB). Reserve its MAC's address. *(Snag: the addresses planned for the host and HA sat inside the eero's DHCP pool, and a phone already had one. Reserve them **before** the reset, or pick addresses outside the pool.)*
- [x] **Onboard:** owner account (**you type the password**), location. Skip Home Assistant Cloud. 2FA on.
- [ ] **Companion app:** add this server; sync Thread credentials so HA uses the Apple TV's Thread network.
- [x] *(Dec 13)* **A home dashboard** like the weekend home's: climate, weather, the shed camera, the TV and HomePod, the sprinkler zones and homelab status. A copy lives in the `ha-config` repo.
- [x] **Config into Git:** Studio Code Server, a deploy key with write access to this house's `ha-config` repo only. Ignore `custom_components/`, `.cache/` and the run lock.

## Phase 4: Remote access and backups

- [x] **Tailscale add-on in HA:** `advertise_routes` = `<main-lan>`, `tags` = `tag:main`, `accept_routes` on, `userspace_networking` off. The policy approves the route automatically.
- [x] **Tailscale on the Proxmox host too** (paste the updated policy first): a second way in if HA is down, and lets the host reach the weekend home's NAS.
- [x] **Check from cellular:** HA and Proxmox open.
- [x] **B2:** a separate private bucket and app key; add HA's [Backblaze B2](../platform/backups.md) integration; automatic daily backups to B2 and local disk, keep 7. Save the encryption key. Run one now and check it appears. If you run HA's "Set up backups" wizard afterward, it resets retention to 3 and turns B2 off, so check both again. *(Dec 13: done. The weekend home's bucket turned out to be public; it was made private the same day.)*
- [x] **Proxmox backups to the other house's NAS:** a `main` folder inside the `proxmox` share; nightly at 03:30 (not 02:30, so it doesn't collide), 7 daily + 4 weekly, over Tailscale. The policy only allows SMB to the NAS. *(Dec 13: the first backup took 1½ minutes. The weekend home's own backups moved into a folder of their own the same day, so the two houses sit side by side.)*
- [x] *(Dec 13)* **Proxmox alerts:** the same webhook as the weekend home, pointed at this HA, with each notification's severity added: a failure opens an issue, a successful backup records its time for Grafana, and HA opens an issue if no backup has succeeded in 26 hours.
- [x] *(Dec 13)* **Nightly config record:** the Proxmox host copies its configs (VMs, storage, backup job, firewall) into its own folder of the homelab repo every night, so a rebuild can see exactly what was set. The repo key on the host needs write access for this.
- [x] *(Dec 13)* **Push-to-deploy for the HA config:** a GitHub runner on the Proxmox host, allowed to run only one command: post to HA's local-only deploy webhook. HA then starts the Git pull add-on (its own read-only deploy key), which pulls, checks the config, and restarts only if the check passes. As at the weekend home, so a merged change is live within seconds.
- [ ] **UPS** (USB): NUT on the NUC, HA's NUT integration, a "UPS on battery" alert.

## Phase 5: Integrations

*Apple Home stays in charge of the ecobee, Rachio, eero and Rokus; HA adds what Apple Home can't do.*

| Device | Into Home Assistant | Apple Home |
| --- | --- | --- |
| [Tempest](../data/weather.md) | WeatherFlow (local) | Optional via HomeKit Bridge |
| eufy shed camera | Eufy Mega Security, with a separate eufy guest account | Unchanged |
| Govee eave lights | Matter, shared from Apple Home | Direct |
| Roku TV, Streambar, Soundbar | Roku (local) | Unchanged |
| Apple TV, HomePod mini | Apple TV (media status) | Unchanged |
| Eve Water Guards | Matter, shared from Apple Home | Direct |
| ecobee + sensors | ecobee (cloud). The account also holds the other house's thermostats: disable those devices here | Unchanged |
| Rachio | Rachio integration with the account's API key (cloud polling; Nabu Casa only adds instant updates). The account also holds the other house's controllers: disabled here, and this one is disabled there | Unchanged |
| A monitored ADT alarm | None: no working integration for ADT Command; it stays its own system | Not supported |

- [x] **Matter Server** add-on; custom integrations from the built-in Marketplace.
- [x] *(Dec 13)* **Weather station, camera, Apple TV, HomePod and ecobee** are in HA. The shared eufy and ecobee accounts also bring the other house's devices: they're disabled here and prefixed with that house's name.
- [ ] **TVs** *(waiting)*: both Rokus answer but refuse HA until "Control by mobile apps" is set to Enabled on each; the outdoor soundbar didn't answer.
- [ ] **Shed camera check** *(waiting)*: it's in HA; reserve its address and check it stays on Wi-Fi.
- [ ] *(waiting; a second eero Beacon went in on Dec 13 to give them a stronger signal)* **Eave lights:** Govee app first (firmware), then Apple Home with the Matter code, share to HA. Sunset-on, set-time-off in Apple Home.

## Phase 6: Leak sensors

- [ ] **Place** each Eve Water Guard near an outlet, sensing cable flat:
    - **Attic tankless water heater:** in its drain pan, or under the connections and relief valve. A leak up there comes through the ceiling, so this one matters most. Attics get hot: after the first summer, check it still reports.
    - **Washer:** behind it, under the hoses.
    - **Kitchen sink:** underneath.
    - Each is mains powered, so it also extends the Thread mesh, which helps the attic one reach the hubs.
- [ ] **Pair** in the Home app (scan the code into Controller too), **share to HA**.
- [ ] **Test** with a damp paper towel: the siren sounds and Apple Home notifies.

## Phase 7: Alerts and monitoring

- [ ] **Phone alerts:** water leak (critical), freezing outside, a person at the shed at night.
- [x] *(Dec 13)* **GitHub alerts** with this house's label: stale backup, device offline for an hour.
- [x] *(Dec 13: the internet, the eero, the Proxmox host and the weather hub; the Beacons and camera once their addresses are reserved)* **Device status:** Ping checks, a phone push after 5 minutes down, and status sensors Grafana reads.
- [ ] **Speed test:** the eero's own test every 6 hours, once the eero integration is signed in (ready in `packages_available/`).
- [ ] **Weather cross-check** against the Tempest cloud, as at the weekend home (ready; waits on a Tempest access token).
- [x] *(Dec 13)* **The other house watches this one:** unpause Grafana's "main home HA stopped sending data" rule once history is flowing. The weekend home's HA also follows this house's two Tailscale nodes through its Tailscale integration and opens an issue after 10 minutes off the tailnet.
- [x] *(Dec 13: the first test found this house's GitHub token and its InfluxDB write header wrong, so its alerts and room names had never gone through; both replaced, and the test issue opened)* **Check the alert path end to end:** send Proxmox's test notification and see the issue open. Worth doing after any token change.
- [ ] **Test:** shut the HA VM down for an hour; Grafana should open an issue.

## Phase 8: History in Grafana

- [x] **InfluxDB:** this house's bucket already exists at the weekend home; make a write token for it.
- [x] **HA → InfluxDB** over Tailscale (the policy only allows the InfluxDB port), through HA's own Tailscale app. A filters package keeps the noise out and tags each point with the house.
- [ ] *(weather, the camera, rooms, HA health and both backups are live; leaks, rain and the TV wait on their devices)* **Dashboards:** this house appears inside the same dashboards, labeled: weather, outdoor temperature, leaks and rain, the camera, the TV, its HA, internet and backups. Weather, Climate and Home Assistant have a House dropdown; rooms come from this house's HA Areas; a health package sends the same helper numbers as the weekend home's; an hourly rollup keeps this house's history forever.
- [x] *(Dec 13)* **This house watches the other:** an HA package checks the weekend home's InfluxDB health endpoint. If it's unreachable for 10 minutes (internet or power out, host down), it opens an issue for the weekend home, which can't do that for itself.
- [ ] **Test:** stop InfluxDB at the weekend home for 11 minutes; an issue should appear.
