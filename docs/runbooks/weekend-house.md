# Weekend home runbook

What's in this home is on the [weekend home](../houses/weekend-house.md) page; how the runbooks work is under [runbook conventions](../houses/index.md#runbook-conventions).

**End state:** Home Assistant runs as a VM on Proxmox on a small NUC. The Hue Bridge and Matter devices pair straight to Apple Home, and Homebridge is retired. Remote access is Tailscale plus Nabu Casa, with JetKVM Cloud as the break-glass path to the NUC and Mac screens, and no open ports. Public names leave through one Cloudflare Tunnel, all but a personal site's public pages behind one Cloudflare Access sign-in. The NAS holds nightly HA and Proxmox backups, which also go encrypted to Backblaze B2. Every failure opens a GitHub issue, and all config lives in Git.

| Part | Phases | When |
| --- | --- | --- |
| **Core**, in order | 1 Prep · 2 Proxmox · 3 Tailscale · 4 Home Assistant · 5 Backups and power · 6 Integrations · 7 DNS, monitoring and alerts · 8 Off-site backup and hardening | Phase 1 from your phone, then three sessions: 2–4, 5–6, 7–8 |
| **Any time** | 9 Device swaps | As parts arrive |
| **After the core** | 10 InfluxDB and Grafana | Collect data soon; build dashboards a few weeks later |
| **Optional** | 11–29 | Once the core has been boring for a while |

**Why this order:** remote access comes before anything risky, so every later session can happen from anywhere and you always have a way back in. Home Assistant's config goes into Git and the backups start before the big integration changes, so each change can be undone.

**Out-of-band access:** JetKVM #1 on the NUC (its only remote screen and BIOS) and JetKVM #2 on the Mac mini (to type the FileVault password after a power cut). The Pis don't need one: if they break, reflash them.

---

## Phase 1: Prep and backups

*From your phone. Nothing in the house changes.*

- [x] **Homebridge backup:** Homebridge UI (`http://<homebridge-ip>:8581`) → menu → Backup/Restore → Download Backup.
- [x] **Homebridge inventory:** screenshot the Plugins and Accessories pages and write them down in the repo.
- [x] **Apple Home backup:** install Controller for HomeKit, buy a subscription (free backups expire after 10 minutes; Essentials is $4.99 a month, so one month covers this move) and make a full backup to iCloud Drive. It saves rooms, names, scenes, automations and setup codes.
- [x] **Apple Home screenshots** of any automation that acts on devices directly instead of through a scene; Controller can't restore those. *(There were none: every device automation went through a scene. Worth doing that on purpose.)*
- [ ] **Accounts and keys,** each into the password manager:
    - Tailscale: create the account; admin console → Access controls → replace the policy with yours ([example](../platform/remote-access.md#the-policy)).
    - Backblaze: a private bucket and an application key limited to that bucket. *(Keep only the last version of each file in the bucket's settings; restic handles history.)*
    - GitHub: a fine-grained token for the homelab repo only, Issues read/write, 1-year expiry, with a calendar reminder to renew.
- [x] **Check the NUC** through its JetKVM: the BIOS shows the right memory and SSD.

## Phase 2: Proxmox on the NUC

*From anywhere, through the NUC's JetKVM. No USB stick needed.*

!!! warning "Why Debian first"
    The Proxmox ISO boots from JetKVM's virtual drive, but its installer then can't find that drive ("no device with valid ISO found") in both CD/DVD and Disk modes. Debian's netboot **mini.iso** runs from memory and downloads the rest, so it doesn't care. Proxmox supports installing on top of Debian 13, with the same Proxmox VE 9 result. With a USB stick at the NUC, the plain Proxmox ISO works.

- [x] **BIOS** (F2): VT-x and VT-d on; *After Power Failure* → **Power On**. *(Tip: from a Proxmox shell, `systemctl reboot --firmware-setup` boots straight into the BIOS, no F2 timing.)*
- [x] **Mount the Debian installer:** JetKVM → Virtual Media → URL Mount → `https://deb.debian.org/debian/dists/trixie/main/installer-amd64/current/images/netboot/mini.iso`, CD/DVD. Paste the URL; JetKVM's box drops characters as you type. If it drops to `grub>`, type `search --file --set=root /linux`, `linux /linux`, `initrd /initrd.gz`, `boot`.
- [x] **Debian installer:** hostname `pve`, domain `home.arpa`; root password and your user (**you type these**). *Guided – use entire disk and set up LVM*, all files in one partition, use about `100 GB` of the volume group, leaving the rest for VM storage. Software: no desktop; *SSH server* and *standard system utilities*.
- [x] **Unmount** the ISO and reboot into Debian.
- [x] **Debian → Proxmox** with a two-stage script (stage 1: Proxmox repo and kernel, reboot; stage 2: Proxmox VE, remove the Debian kernel, create the `local-lvm` thin pool). JetKVM's console turns shifted keys into unshifted ones (`:` arrives as `;`), so copy the script over SSH from another machine. To avoid logging in again after the reboot, run stage 2 from a one-time systemd unit:
  ```bash
  printf '[Unit]\nWants=network-online.target\nAfter=network-online.target\n[Service]\nType=oneshot\nExecStart=/bin/bash -c "/bin/bash /root/debian-to-pve.sh > /root/stage2.log 2>&1; systemctl disable pve-stage2.service"\nTimeoutStartSec=3600\n[Install]\nWantedBy=multi-user.target\n' > /etc/systemd/system/pve-stage2.service && systemctl enable pve-stage2.service && systemctl reboot
  ```
  *(Stage 2 took about 10 minutes; the web UI answered on :8006 when it finished.)*
- [x] **Network bridge:** pve → System → Network → Create → Linux Bridge `vmbr0`, bridge port the wired NIC, a static address and gateway; remove the address from the NIC itself; Apply. Fix the host's address in `/etc/hosts` too. Reboot once to prove it comes back.
    !!! warning "Check resolv.conf after the reboot"
        Debian's DHCP client emptied `/etc/resolv.conf` when it let go of the old lease, so nothing resolved. Rewrite it: `printf 'search home.arpa\nnameserver <router-ip>\n' > /etc/resolv.conf`.
- [x] **Reserve the IP** in the [eero](../platform/network.md) app and record it in `hosts.yaml`.
- [x] **Tune:** the community [post-install script](https://community-scripts.github.io/ProxmoxVE/) in the web Shell: no-subscription repository, updates, no nag, Corosync and HA off for a single node. Reboot.
- [x] **Repo on the host:** a read-only **deploy key** (no expiry, this repo only): `ssh-keygen -t ed25519 -N '' -f /root/.ssh/homelab_deploy`, point `github.com` at it in `/root/.ssh/config`, add the `.pub` as a deploy key with write access **off**, then clone to `/root/homelab`.
- [x] **How Claude runs later steps:** through Chrome, in the Proxmox web UI's Shell. You still type every password.

## Phase 3: Tailscale remote access

*Outbound only: no ports opened on the router. From here on you can reach the house from anywhere.*

- [x] **Policy** in the admin console ([example](../platform/remote-access.md#the-policy)): tags for each home's routers, auto-approved routes, a narrow rule for the second home.
- [x] **NUC as subnet router:** install Tailscale from its signed apt repo, `tailscale up --advertise-routes=<weekend-lan> --advertise-tags=tag:router`, sign in from the printed link. Tagged devices don't expire.
- [x] **Mac mini as backup router:** the same `--advertise-routes` and tag. If the NUC is down, Tailscale fails over to the Mac. *(The route showed "Awaiting approval" because it was advertised before the tag took effect: approve it by hand and disable key expiry on the machine page.)*
- [x] **Phone and laptop:** install and sign in. Check from cellular that Proxmox (`:8006`), both JetKVMs and the NAS open.
- [ ] **JetKVM Cloud stays on** as the way in that doesn't depend on Tailscale. If the NUC won't boot and the Mac is stuck at its FileVault screen, both Tailscale routes are down. Secure it: 2FA on the JetKVM account, a local password on each JetKVM, firmware up to date.

## Phase 4: Home Assistant on the NUC

*A fresh install: nothing depends on it yet.*

- [x] **Create the VM** with Proxmox's own `qm` and the official HAOS image, checksum-checked (rather than a community script): 2 cores, 4 GB, 32 GB disk, UEFI, start on boot. See [Home Assistant](../automation/home-assistant.md#the-vm).
- [x] **Reserve its IP** (MAC under VM → Hardware → Network Device).
- [x] **Onboard:** `http://<ha-ip>` → *Create my smart home*. Your user (**you type the password**), location, time zone, units. Turn on two-factor (profile → Security).
    !!! note
        Home Assistant 2026.11 serves on **port 80**, not 8123; 8123 only answered during first-boot setup.
- [x] **Leave the integrations it discovers** for Phase 6, so each one is added on purpose.
- [x] **Nabu Casa:** sign in under Settings → Home Assistant Cloud. Remote access is on because the Rachio integration needs it for webhooks.
- [x] **Config into Git:** the Studio Code Server add-on, a deploy key with write access to a separate `ha-config` repo only, and `/config` adopted with `.gitignore` for `secrets.yaml`, `.storage`, `.cloud` and the database. Use a `packages:` include so each feature is one file. After each change: commit and push. To roll back: revert and reload YAML.

## Phase 5: Backups and power

*Backups and safe shutdown go in before the big integration changes.*

- [x] **NAS basics:** reserve its IP; automatic updates; SMART short test weekly, extended monthly; email alerts; Docker installed. **No port forwards and no vendor remote-access link** (UGREENlink and DDNS off): reach it only over Tailscale.
- [x] **Shares:** a user `homelab-backup` and SMB shares `proxmox`, `homeassistant` and `timemachine` (Time Machine support on, 500 GB cap). Recycle Bin off on all three, so pruned backups really free space.
- [x] **Proxmox backups:** add the `proxmox` share as CIFS storage and a job at 02:30 for every guest, snapshot mode, zstd, keep 7 daily and 4 weekly. *(First manual backup of the HA VM: 2.7 GB in 50 s.)*
- [x] **HA backups:** Settings → System → Storage → Add network storage → Backup → the `homeassistant` share. Automatic daily backups, keep 7, to this system, the NAS and Home Assistant Cloud (free with Nabu Casa; keeps only the latest). **Save the encryption key**; if you close the wizard after it's shown, reopening makes a *new* key.
- [x] **Mac mini:** Time Machine to the `timemachine` share; *Start up after a power failure* on. *(FileVault is on, so after a power cut it waits at the unlock screen: type the password through JetKVM #2.)*
- [x] **UPS:** USB cable to the NUC, NUT in netserver mode with `upsmon` and `monitor` users (**you type two passwords**). The NUC shuts itself down at low battery; `upsc ups@localhost` shows charge and load. HA's NUT integration points at the NUC. The NAS follows as a network UPS client.
    !!! note "NAS quirks"
        HA auto-discovered a NUT server on the NAS too: that's the wrong one. And UGOS insists on a UPS named `ups0` and only polls, so the NUC serves a `dummy-ups` relay named `ups0` alongside the real one.
- [x] **Test a restore:** restore last night's HA VM backup to a spare ID with the network link down, confirm it boots, delete it:
  ```bash
  qmrestore <volid> 900 --unique 1 --storage local-lvm
  qm set 900 --net0 virtio,bridge=vmbr0,link_down=1
  qm start 900 && qm agent 900 ping
  qm stop 900 && qm destroy 900 --purge 1
  ```
- [ ] **Later, if you want redundancy:** a second drive in bay 2 as RAID 1. Not a substitute for backups.

## Phase 6: Integrations and Apple Home

*Homebridge carried 37 accessories: every Hue light, the weather station and a duplicate of Rachio. Each moves to a direct Apple Home pairing or to HA's HomeKit Bridge, then the Homebridge Pi is switched off.* Details: [Apple Home and HomeKit Bridge](../automation/apple-home.md).

| Device | Into Home Assistant | Into Apple Home |
| --- | --- | --- |
| Hue Bridge | Philips Hue (local) | Direct: the Hue app's Matter link (Settings → Smart home → Apple Home) |
| Rachio 3 | Rachio (needs Nabu Casa for webhooks) | Already direct; drop the Homebridge copy |
| Tempest | WeatherFlow (local) + a [cloud cross-check](../data/weather.md) | HomeKit Bridge |
| Abode | Abode | Already direct |
| Yale lock | Leave out | Already direct |
| ecobee | ecobee (since 2026.3 it signs in with the account and a TOTP/SMS code; no developer key) | Already direct |
| eufy HomeBase 3 and cameras | Eufy Mega Security (from the Marketplace) | HomeKit Bridge, one accessory per camera |
| Tapo, Eve plugs, Eve Water Guard | Matter, shared from Apple Home | Direct (Matter) |
| WiiM Minis | LinkPlay | Direct (AirPlay) |
| Garage door (ratgdo) | ESPHome | HomeKit Bridge |

- [x] **Basics:** the Matter Server add-on. HACS refuses to install on HA 2026.11+; it's replaced by the built-in **Settings → Marketplace**. In the HA iPhone app, open Thread credentials in the app settings, sync, then *Transfer to Home Assistant* so HA uses Apple's Thread network.
- [x] Integrations added remotely, one at a time.
- [x] **On site, with your iPhone on the home Wi-Fi** *(Dec 12, 2026: Hue in Apple Home over Matter, Homebridge removed and its Pi shut down; the Controller restore was skipped, scenes rebuilt by hand)* (about 45 minutes; Apple Home only adds accessories from an iPhone on the same network, not over Tailscale):
    1. Hue in HA: the discovered bridge → Configure → press the link button.
    2. Hue in Apple Home: the Hue app → Settings → Smart home → Apple Home (Matter). The old HomeKit label code no longer works.
    3. HomeKit Bridge: in the HA app → Notifications, scan each "HomeKit Pairing" QR (one bridge for everything plus one per camera). The codes are not in Git; they reappear after every restart until paired.
    4. Controller → the Phase 1 backup → *Assign Accessories* → map old Homebridge items to the new ones → *Restore Home*; take a fresh backup.
    5. Disable the Homebridge plugins, remove the Homebridge bridge from the Home app, shut the Pi down.
- [x] **HomePods into HA** *(Dec 12, 2026)*: accept the discovered Apple TV integration entries (no PIN); each HomePod becomes a media player.
- [ ] **Apple TVs into HA** (in person): each shows a PIN on its TV.
- [ ] **Phone alerts** as devices land in HA: garage left open, lock, Matter device offline.

## Phase 7: DNS, monitoring and alerts

*Two Pis become `dns1` and `dns2` (the first two spare Pis went to [radio](../extras/radio.md); DNS waits for another power supply, a 6-port USB charger ordered Dec 13, and the router stays on the ISP's DNS until both exist); every failure lands as a GitHub issue that your phone gets a push for.* Details: [Alerts](../platform/alerts.md).

- [ ] **Flash** two Pis with Raspberry Pi OS Lite (64-bit): hostname, your user, SSH key. Reserve both IPs. Keep a spare Pi with a fresh SD card.
- [ ] **Install** Docker, clone the repo to `/opt/homelab`, `docker compose up -d` that Pi's stack (AdGuard Home on both; Homepage on dns2).
- [ ] **Portainer** as a container on Proxmox, with the Portainer agent in each Pi's stack, to see and restart the Pis' containers from one page.
- [ ] **AdGuard** on both with the same blocklists.
- [ ] **Point the house at them:** eero → Network settings → DNS → Custom → dns1 and dns2. Undo is the same screen → Automatic.
- [x] **Monitoring without Uptime Kuma:** Home Assistant's Ping integration watches every box (NUC, NAS, Mac mini, JetKVMs, Hue, eero, InfluxDB, Grafana, the internet), with a phone push after 5 minutes down and when it's back. Cloud services come from their integrations.
- [x] **Alerts to GitHub:** an HA package relays webhook alerts to GitHub issues (token and a random webhook ID in `secrets.yaml`), and adds UPS-on-battery and stale-backup checks. A Grafana alert keeps **one issue** while it lasts: firing again comments, resolving comments and closes.
- [x] **The eero's own speed test in HA** every 6 hours. *(HA's speedtest-cli swung between 125 and 717 Mb/s on a healthy 1 Gb/s line and opened nine false issues in a day. The router's own test is steady.)*
- [ ] **HA down, straight to GitHub:** Grafana's "Home Assistant stopped sending data" uses its own *GitHub direct* contact point, so an HA outage can't hide itself.
- [x] **Proxmox notifications:** Datacenter → Notifications → Webhook to `http://<ha-ip>/api/webhook/<id>`, POST, JSON body with `title` and `message`, matched to warnings and errors.
- [ ] **Test:** unplug dns2 for 6 minutes; your phone should buzz, and again when it's back. Close issues by hand once fixed; they're the incident log.

## Phase 8: Off-site backup and hardening

*After this the homelab can be rebuilt from the NAS, from B2 or from Home Assistant Cloud.*

- [x] **Backrest on the NAS** (Docker): a restic repo on B2 with the keys as environment variables; plan `homelab-nightly` backs up the `proxmox` and `homeassistant` shares daily at **6:30 am** (after HA's own backup window), keep 7 daily + 4 weekly; prune weekly, structure check monthly. Its failure hook posts to the HA alert webhook.
    ```yaml
    services:
      backrest:
        image: garethgeorge/backrest:latest
        restart: unless-stopped
        ports: ["9898:9898"]
        environment:
          - BACKREST_DATA=/data
          - BACKREST_CONFIG=/config/config.json
          - XDG_CACHE_HOME=/cache
        volumes:
          - ./backrest/data:/data
          - ./backrest/config:/config
          - ./backrest/cache:/cache
          - /volume1/proxmox:/userdata/proxmox:ro
          - /volume1/homeassistant:/userdata/homeassistant:ro
    ```
- [x] **B2 storage cap:** raise the Daily Storage Cap above the free 10 GB. *(The repo passed 10 GiB in the first week and the backup failed with "storage cap exceeded". Backrest's hook opened an issue within the minute, so at least the alerting was proven.)*
- [x] **Backup success webhooks** record "last backup" times so HA can alert when one is stale.
- [x] **Nightly config record:** a cron job on the Proxmox host copies its guest configs, storage, jobs and firewall rules into the repo.
- [ ] **Passwords and tokens** all in the password manager, with a [credentials checklist](../platform/backups.md#credentials-checklist).
- [ ] **Cable labels,** both ends.
- [ ] **A NUC failure plan** written down, and a quarterly restore reminder.

## Phase 9: Device swaps

*Any time parts arrive. Pair each device to Apple Home right away and share it to HA. One device type at a time: back up in Controller, pair the new device, remove the old one, then use Assign Accessories to give the new one the old one's name, room, scenes and automations, and Restore Home. Without Controller, screenshot the old device's scenes and automations first and set the new one up by hand; for a plug or a switch that's a couple of minutes.*

- [ ] **A. Wemo → Eve Energy (3 plugs).** + → Add Accessory → scan the Matter code; name it as the Wemo was. Photograph the code card. Share to HA: Home app → the plug → Turn On Pairing Mode → copy the code; HA → Add device → Matter → paste.
- [ ] **B. Meross → Tapo S505 (6 wall switches).** Breaker off, check with a tester, one box at a time; label line, load, neutral and ground. A traveler wire means a 3-way circuit: stop, the S505 is single-pole. Apple Home shows every S505 as a light, even on a fan, so name fan switches clearly.
- [ ] **C. AirPort Express and Belkin → WiiM Mini.** Same amp or speakers; set up in the WiiM app; add to Apple Home under More options. HA finds them via LinkPlay.
- [ ] **D. Outdoor plug (optional).** Tapo P400M, paired like A.
- [ ] **E. Garage: ratgdo replaces MyQ.** Check the opener's *Learn* button first: yellow is Security+ 2.0, purple/red/orange is 1.0 (both fine); "3.0" isn't supported. Flash ESPHome from the ratgdo web installer, wire it per its guide, adopt it in HA. The HomeKit Bridge already lists the cover, so it appears in Apple Home after a restart. Unplug MyQ.
- [ ] **F. Small fixes:** lock batteries (done Dec 13), re-pair a sensor reading N/A, clear a hose timer warning.
- [ ] **G. Govee pathway lights.** Govee app first (firmware), then Apple Home with the Matter code; sunset on, set time off. Color scenes stay in the Govee app.

## Phase 10: InfluxDB and Grafana

*Both run as containers on Proxmox, not HA add-ons, so history never bloats HA backups.* Details: [InfluxDB and Grafana](../data/grafana.md).

- [x] **Containers:** one script makes two Debian 13 LXCs (InfluxDB 2, Grafana) from the vendors' signed apt repos, sets up InfluxDB, and wires every token into Proxmox and Grafana without printing them.
- [x] **InfluxDB:** org `home`; buckets `homeassistant`, `homeassistant_1h`, `proxmox` and one for the [main home](../houses/main-house.md); an hourly downsample task; tokens for each writer and a Grafana read token.
- [x] **HA → InfluxDB.** *(HA 2026.x imported the YAML connection into a UI config entry and Repairs asked to drop the YAML keys; the package now only holds the include/exclude filters.)*
- [x] **Proxmox → InfluxDB:** Datacenter → Metric Server → InfluxDB, bucket `proxmox`.
- [x] **Grafana:** change the admin password; provisioned data sources, alert rules and dashboards from the repo, synced by a timer on the host.
- [ ] **Pace yourself:** turn on three or four dashboards you'll actually look at; leave the rest until you miss them.
- [x] **CPU caps:** a container's cores are a cap, not a reservation, so they cost nothing idle. *(On the 4-thread NUC 7, the three containers were capped at 3 cores each so a runaway one always leaves a thread for Home Assistant.)*

## Optional phases

| Phase | What | Status |
| --- | --- | --- |
| 11 | [Energy monitoring](../extras/optional.md#energy-monitoring) | Emporia bought; needs an electrician |
| 12 | Grafana behind the personal site's login | Replaced by 26 |
| 13 | HTTPS names inside the house (Caddy, `*.home.arpa`) | Not started |
| 14 | Homepage start page | Not started |
| 15 | Frigate NVR | Not planned (eufy's event pictures are enough) |
| 16 | Logs in Grafana (Loki + Alloy) | Not started |
| 17 | Drive health (Scrutiny) | Soon after the host swap |
| 18 | [Radio: ADS-B, APRS, 433 MHz](../extras/radio.md) | ADS-B and APRS running (Dec 12, 2026); antennas and 433 MHz to come |
| 19 | Local AI on the Mac mini (Ollama) | When a use appears |
| 20 | [Web apps at home instead of a paid host](../platform/public-access.md) | Done |
| 21 | Drop Nabu Casa, use the HA app over Tailscale | Later |
| 22 | NAS stats in HA (Glances) | Done |
| 23 | [Push-to-deploy](../platform/public-access.md#push-to-deploy) | Done |
| 24 | [Entity service](../data/entities.md) | Done |
| 25 | The NUC's own disk and temperatures | Done |
| 26 | [Subdomains behind Cloudflare Access](../platform/public-access.md) | Done |
| 27 | One look across the site, Grafana, the entity service and HA; [digest](../data/digests.md) by calendar day | Done |
| 28 | [Camera pictures in the digest](../data/cameras.md) | Done |
| 29 | [Move to the NUC 15](host-swap.md) | Done Dec 12, 2026 |

## Done checks

- [x] HA reachable at its reserved IP and from away
- [x] Tailscale: Proxmox, NAS and JetKVMs open from a phone on cellular
- [ ] Every integration's entities update in HA
- [ ] HomeKit Bridge accessories respond in Apple Home; Homebridge removed; fresh screenshots of Apple Home (or a Controller backup, if you still have the subscription)
- [x] Nightly Proxmox and HA backups on the NAS; B2 upload succeeding
- [ ] Router DNS points at dns1/dns2; the dns2 unplug test buzzed your phone

## Rollback

| If this breaks | Do this |
| --- | --- |
| HA VM won't start | Restore last night's VM backup in Proxmox |
| HomeKit Bridge misbehaves | Re-add the Homebridge bridge (its Pi stays intact until you wipe it), then restore the Phase 1 Controller backup |
| Custom DNS causes outages | Router → DNS → Automatic |
| Tailscale locks you out of Proxmox | JetKVM; `tailscale down` |
| Proxmox itself fails | Reinstall from JetKVM, re-add the NAS storage, restore the guests |
| The NUC is dead | Flash HA OS to the spare Pi and restore last night's HA backup; reach the house through the Mac mini's Tailscale route |

## Yearly checklist

- [ ] Renew the GitHub Issues token (HA `secrets.yaml` and Grafana's environment).
- [ ] Restore test: an HA backup from B2 and a VM backup from the NAS.
- [ ] Fresh screenshots of Apple Home's rooms, scenes and automations (or a Controller backup, if you still have the subscription).
- [ ] UPS self-test; replace the battery every 3–5 years.
- [ ] Updates: Proxmox, Pis, NAS, JetKVM firmware, router.
- [ ] NAS drive SMART results.
- [ ] 2FA still on everywhere; billing current.
- [ ] Read the runbook top to bottom and fix whatever no longer matches the house.
