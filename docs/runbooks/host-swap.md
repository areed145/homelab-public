# Moving to a new Proxmox host

The [weekend home](../houses/weekend-house.md)'s NUC 7 (i5-7260U, 2 cores / 4 threads, 16 GB) became the bottleneck once the web apps moved in. A NUC 15 Pro Slim (Core Ultra 5 225H, 32 GB, 1 TB NVMe) replaced it on Dec 12, 2026, in one visit with no lost telemetry, and the NUC 7 moves to the [main home](../houses/main-house.md).

**Goal: no lost telemetry.** [Home Assistant](../automation/home-assistant.md) moves **live** and never stops, [InfluxDB](../data/grafana.md) is down for about a minute, and what HA recorded in that minute is written back afterwards from HA's own history. The old host keeps running everything until each guest moves, and stays intact for a week as the way back.

| Stage | Where | What stops |
| --- | --- | --- |
| Before | From anywhere, days ahead | HA restarts once (~1 min), with its next update |
| A. Build and install | Anywhere | Nothing |
| B. Stage beside the old host | On site, new host on a temporary address | Nothing |
| C. Move the guests | On site | **HA: nothing (live migration).** InfluxDB, Grafana ~1 min each (backfilled). Web container ~2 min |
| D. Take over the address and jobs | On site | UPS readings ~2 min while the USB cable moves |
| E. Watch for a week, then retire the old host | Anywhere | Nothing |

**What happens to each data stream during InfluxDB's minute:** HA's points are backfilled from its recorder. Telegraf ([ADS-B](../extras/radio.md)) buffers and resends; the APRS logger retries; the [entity service](../data/entities.md) republishes on its next run. Only Proxmox's own host metrics, which aren't buffered, have a one-minute hole.

Do B through D in one visit, finishing before the nightly backup, so the two hosts never both run it.

## Before you go

- [ ] **HA's CPU type** (needed for live migration between two different Intel chips): `qm set 100 --cpu x86-64-v3`, then `qm shutdown 100 && qm start 100`. A restart from inside HA doesn't pick it up. Both CPUs support x86-64-v3.
- [ ] **HA keeps 10 days of history** (the recorder default); the backfill reads from it.
- [ ] **Backups are good:** last night's run is OK for every guest, and the B2 copy ran.
- [ ] **Passwords at hand:** a new root password for the new host, the old host's root, the NAS backup user, HA owner, InfluxDB admin, the NUT passwords (use the same ones, so clients reconnect unchanged), [Tailscale](../platform/remote-access.md), GitHub, the router app, JetKVM. Keep a [credentials checklist](../platform/backups.md#credentials-checklist) so this list is a lookup, not a hunt.
- [ ] **A free temporary address** on the LAN for the new host.

## A. Build and install

- [ ] **Assemble:** RAM in either slot, the SSD in the 2280 slot. Check the RAM label if it came from a third-party seller.
- [ ] **BIOS:** VT-x and VT-d on, *After Power Failure* → Power On. Check it sees all the memory.
- [ ] **Proxmox VE 9** from USB: **ZFS (RAID0)** on the single disk, so a second drive can be attached as a mirror later.
- [ ] **Tune:** post-install script, updates, reboot.
- [ ] **Set the temporary address** for the weekend LAN before you leave (`/etc/network/interfaces`, `/etc/hosts`, `/etc/resolv.conf`). Shut down.

## B. Stage beside the old host (nothing stops)

- [ ] **Plug in** beside the old host, on a UPS outlet; the web UI answers on the temporary address.
- [ ] **Repo and SSH:** copy `/root/.ssh` from the old host (the deploy key comes with it, so nothing changes in GitHub), clone the repo, and `ssh-copy-id` to the old host so the copies below don't prompt.
- [ ] **NAS storage:** `pvesm add cifs nas-backup --server <nas-ip> --share proxmox --username homelab-backup --password --content backup`. Not the nightly job yet.
- [ ] **Pre-seed the containers** from last night's backups, same IDs, **not started** (they'd take the running ones' addresses):
  ```bash
  for id in 110 111 112; do
    f=$(ls -t /mnt/pve/nas-backup/dump/vzdump-lxc-$id-*.tar.zst | head -1)
    pct restore $id "$f" --storage local-zfs --start 0 --onboot 0
  done
  ```
  This also proves the backups read back on new hardware. In C, only what changed since last night is copied.
- [ ] **Migration token** on the new host: `pveum user token add root@pam migrate --privsep 0`, and its certificate fingerprint: `pvenode cert info --output-format json | grep -m1 fingerprint`.
- [ ] **Metrics and notifications** copied from the old host (`/etc/pve/status.cfg`, `/etc/pve/notifications.cfg` and their `priv/` files), so guests keep reporting the moment they land.

## C. Move the guests

**1. Home Assistant, live.** On the old host:

```bash
qm remote-migrate 100 100 \
  'host=<temp-ip>,apitoken=PVEAPIToken=root@pam!migrate=<secret>,fingerprint=<fingerprint>' \
  --target-bridge vmbr0 --target-storage local-zfs --online
```

It copies the disk and memory while HA keeps running (~5–10 minutes), then pauses it for under a second to hand over. HA keeps its MAC and so its address; automations, InfluxDB writes and the phone app never notice. The old host keeps a stopped copy: `qm set 100 --onboot 0` there, `--onboot 1` on the new one.

**2. Containers, one at a time** (InfluxDB, then Grafana, then web). On the new host, noting the stop and start times for InfluxDB:

```bash
id=110
ssh root@<old-ip> "pct set $id --onboot 0 && pct shutdown $id && pct mount $id"
pct mount $id
rsync -aHAX --numeric-ids --delete root@<old-ip>:/var/lib/lxc/$id/rootfs/ /var/lib/lxc/$id/rootfs/
pct unmount $id && ssh root@<old-ip> "pct unmount $id"
pct start $id && pct set $id --onboot 1
```

- [ ] **Check each before the next:** InfluxDB's `/health` says pass and Grafana has new points; Grafana and the entity service load; the web apps load (cloudflared reconnects on its own).
- [ ] **Backfill InfluxDB's minute** from HA's history with a minute's margin either side, using a small script that reads HA's history API and writes the same series HA uses, then redoes the hourly roll-up. Dry run first; running it twice is harmless. Delete the temporary tokens afterwards.

If a container won't come up: stop it on the new host and start it on the old one. It's exactly as it was.

## D. Take over the address and jobs

- [ ] **Shut down the old host.**
- [ ] **UPS first:** move the USB cable and run the NUT setup immediately with the same passwords. Then move the JetKVM.
- [ ] **Address:** change the temporary address to the old host's, `ifreload -a`, and move the router reservation to the new MAC. HA's NUT integration and the NAS find the UPS again on their own.
- [ ] **Nightly backup job:** `pvesh create /cluster/backup --schedule "02:30" --storage nas-backup --all 1 --mode snapshot --compress zstd --prune-backups "keep-daily=7,keep-weekly=4" --enabled 1`.
- [ ] **Host scripts:** Tailscale subnet router (remove the old machine in the admin console first so the new one gets the name; the Mac mini carries the route meanwhile), Glances, the repo sync timer, the GitHub Actions runners (fresh registration tokens, `--replace`), the nightly config record cron, Scrutiny.
- [ ] **Give the guests room:** more cores and memory now that there are 14 cores.
- [ ] **Remove the migration token.**

## Verify before leaving

- [ ] Everything loads from the LAN and from a phone on cellular.
- [ ] **No gap:** in Grafana, a busy sensor over the last 3 hours shows no hole at the move.
- [ ] UPS readings and the host's temperatures are back in HA.
- [ ] `tailscale status` shows the route approved.
- [ ] A small push deploys green.
- [ ] Run the backup job once.

## E. The week after

- [ ] **Next morning:** the backup and config record ran; the [digest](../data/digests.md) doesn't mention a gap; no new alerts.
- [ ] **Update the repo:** inventory, hosts, rack.
- [ ] **After a quiet week:** take the old host to the main home. It starts with a full wipe, since its disk still holds the old guests, tokens and keys.

## Rollback

| When | How |
| --- | --- |
| During C | Stop the failed guest on the new host and start it on the old one. For HA after a successful move, `qm remote-migrate` it back the same way, live |
| After D, within the week | Put the new host back on the temporary address **before** powering the old one on (it still boots with the real address), then move guests back the same way |
| After the old host is wiped | Restore last night's backups from the NAS (or B2 via Backrest) onto any Proxmox host |

## Adding the mirror later

The NUC 15 has a second M.2 slot (2242). With a drive fitted, the single ZFS disk becomes a mirror without reinstalling:

```bash
# check names with: ls -l /dev/disk/by-id/ | grep nvme
sgdisk /dev/disk/by-id/<current> -R /dev/disk/by-id/<new>   # copy the partition table
sgdisk -G /dev/disk/by-id/<new>                               # new GUIDs
zpool attach rpool /dev/disk/by-id/<current>-part3 /dev/disk/by-id/<new>-part3
proxmox-boot-tool format /dev/disk/by-id/<new>-part2
proxmox-boot-tool init /dev/disk/by-id/<new>-part2
zpool status rpool   # wait for the resilver
```
