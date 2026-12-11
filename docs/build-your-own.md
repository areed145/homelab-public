# Build your own

This is the order the weekend house was built in, condensed into steps you can follow at your own place. The full version, with every command and gotcha, is the [weekend house runbook](runbooks/weekend-house.md). It assumes one house; the [main house](houses/main-house.md) shows how to add a second, lighter site later.

!!! tip "Keep a runbook"
    Make a private Git repo before you start. Write each phase below as a checklist (`- [ ]`), tick items as you go, and note what actually happened in italics next to each step. Six months later this is the only documentation you'll trust.

## Phase 1: Prep and backups (from your phone)

Nothing in the house changes yet.

- [ ] **Back up Apple Home** with [Controller for HomeKit](https://controllerforhomekit.com/) (buy the one-time Pro upgrade; free backups expire). It saves rooms, names, scenes, automations and setup codes, and can later map old accessories to new ones.
- [ ] **Back up anything you're replacing**, such as an existing Homebridge (Backup/Restore → Download Backup) and screenshots of its plugins and accessories.
- [ ] **Make the accounts** and put every key in a password manager: Tailscale, Backblaze B2 (a private bucket and an app key limited to it), and a GitHub fine-grained token with Issues read/write on your homelab repo only.

## Phase 2: Proxmox on a small PC

See the [weekend house runbook, Phase 2](runbooks/weekend-house.md#phase-2-proxmox-on-the-nuc). Install it, give it a fixed address, run the community post-install script for the no-subscription repo, and clone your repo onto it with a read-only deploy key.

## Phase 3: Remote access

See [Remote access](platform/remote-access.md). Make the Proxmox host a Tailscale subnet router (and a second always-on machine its failover), put Tailscale on your phone and laptop, and check you can reach everything from cellular. From here on, you can do everything else from anywhere.

## Phase 4: Home Assistant

See [Home Assistant](automation/home-assistant.md). A Home Assistant OS VM on Proxmox, created with Proxmox's own `qm` from the official image. Turn on 2FA. Put `/config` in its own Git repo from day one.

## Phase 5: Backups and power

See [Backups and power](platform/backups.md). NAS shares for Proxmox and Home Assistant backups, nightly Proxmox backups of every guest, Home Assistant's own daily backups, and the UPS wired to the Proxmox host with NUT so everything shuts down cleanly. **Test a restore.**

## Phase 6: Integrations and Apple Home

See [Apple Home and HomeKit Bridge](automation/apple-home.md). Add integrations one at a time, on purpose. Pair hubs (like Hue) straight to Apple Home, expose what Apple Home can't see through HA's HomeKit Bridge, then retire Homebridge.

## Phase 7: DNS, monitoring and alerts

See [Alerts](platform/alerts.md). Two Raspberry Pis running AdGuard Home as the house DNS, and every failure turned into a GitHub issue with a push to your phone.

## Phase 8: Off-site backup and hardening

See [Backups](platform/backups.md). Encrypted copies of the NAS backup shares to Backblaze B2 with Backrest, a failure hook that opens an issue, cable labels, and a written plan for what happens if the main box dies.

## After the core

- **History and dashboards:** [InfluxDB and Grafana](data/grafana.md). Turn on data collection early so history builds up; build dashboards a few weeks later.
- **Device swaps:** [replace the brittle Wi-Fi gadgets](runbooks/weekend-house.md#phase-9-device-swaps) with Matter devices, one type at a time.
- **Nice to have:** [weather station](data/weather.md), [camera pictures](data/cameras.md), [the daily digest](data/digests.md), [radio](extras/radio.md) and the [other optional projects](extras/optional.md).

!!! info "Sessions, not weekends"
    The core took three sittings: phases 2–4, 5–6 and 7–8. Phase 1 is phone work you can do any evening.
