# Backups and power

**The rule:** everything can be rebuilt from the NAS, from Backblaze B2, or from Home Assistant Cloud, and a restore has actually been tested.

| What | Where | When | Kept |
| --- | --- | --- | --- |
| Every Proxmox guest ([weekend home](../houses/weekend-house.md)) | NAS `proxmox` share | 02:30 nightly, snapshot mode, zstd | 7 daily + 4 weekly |
| Every Proxmox guest ([main home](../houses/main-house.md)) | Same NAS, its own folder, over [Tailscale](remote-access.md) (since Dec 13, 2026; the weekend home's moved into its own folder the same day, so the two sit side by side) | 03:30 nightly | 7 daily + 4 weekly |
| Home Assistant (weekend home) | Local, NAS `homeassistant` share, Home Assistant Cloud | Daily | 7 (Cloud: latest only) |
| Home Assistant (main home) | Local and B2 (HA's Backblaze integration) | Daily | 7 |
| The NAS's backup shares | B2 via Backrest (restic, encrypted) | 06:30 daily, after HA's backup window | 7 daily + 4 weekly; weekly prune, monthly check |
| Mac mini | NAS `timemachine` share (500 GB cap) | Hourly | Time Machine |
| Proxmox host config | The Git repo, via a nightly cron that copies guest configs, storage, jobs and firewall rules | 04:15 | Git history |
| Home Assistant config | Its own Git repo, committed from Studio Code Server | Each change | Git history |
| App databases in the web container | Nightly dumps inside the container (so they ride along in the Proxmox backup) | Nightly | 7 |

**Things that bit:**

- The B2 **Daily Storage Cap** defaults to the free 10 GB. The repo passed that in the first week and the backup failed until the cap was raised.
- Turn the **Recycle Bin off** on backup shares, or pruned backups never free space.
- **Check each B2 bucket is private.** Setting up the main home's bucket on Dec 13 showed the weekend home's had been left public. Both are private now, and each app key is limited to its own bucket.
- HA's **"Set up backups" wizard** resets retention to 3 and turns B2 off if you run it after setting backups up by hand. Check both again afterward.
- **HA's backup encryption key:** closing the setup wizard after it's shown, then reopening, makes a *new* key. Save the last one shown.
- **App encryption keys** that apps deliberately leave out of their own backups need saving separately.

## Restore test

Do one now and once a year (and before any risky change):

```bash
qmrestore <volid> 900 --unique 1 --storage local-zfs
qm set 900 --net0 virtio,bridge=vmbr0,link_down=1   # so it can't fight the real one
qm start 900 && qm agent 900 ping
qm stop 900 && qm destroy 900 --purge 1
```

## Power

- **Weekend home:** wall → Anker SOLIX power station → CyberPower CP1500PFCRM2U → rack. The UPS's USB goes to the Proxmox host, which runs **NUT** in netserver mode: it shuts itself down at low battery, Home Assistant reads charge, load and runtime, and the NAS shuts down 10 minutes after the host reports on-battery. Measured: ~9% load, about 80 minutes of runtime.
- **Main home:** the same, with a smaller 2U UPS.
- **BIOS:** *After Power Failure* → **Power On** on every box. The Mac mini has *Start up after a power failure* on (but FileVault makes it wait for a password, typed through JetKVM).
- **Alerts:** UPS on battery is a [GitHub issue](alerts.md) and a phone push.

## Credentials checklist

Keep a table in the repo of every password, key and token by **name only** (never values): site, what it is, username, where it's used, when it was set, and a checkbox for "in the password manager". It turns a stressful rebuild or host swap into a lookup. Roughly 30 rows for this setup, for example:

| What | Used for |
| --- | --- |
| Proxmox root (each host) | Web UI, shell |
| JetKVM local passwords | Remote screens |
| Home Assistant owner + 2FA | Everything HA |
| NAS admin, NAS backup user | UGOS; backup shares |
| NUT `upsmon` and `monitor` | UPS clients |
| HA backup encryption key | Any HA restore |
| Restic repository password | **The B2 backups are unreadable without it** |
| Backblaze app key, GitHub tokens, [Tempest](../data/weather.md) token, Cloudflare tunnel token | Integrations |
| [InfluxDB](../data/grafana.md) and Grafana admins | |

Deploy keys aren't in the list: they live only on the machine that uses them. Revoke them in the repo's settings if a machine is lost.
