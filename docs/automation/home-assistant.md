# Home Assistant

Home Assistant OS runs as a **VM on Proxmox** at both homes (not on a Pi, not as a container). That gives whole-VM backups, snapshots before upgrades, live migration between hosts, and room for other services on the same box.

## The VM

Created with Proxmox's own `qm` from the official image, checksum-checked against the GitHub release, rather than a community script. The whole script:

```bash
#!/usr/bin/env bash
# haos-vm.sh [version] [vmid] — newest HAOS, VM 100, 2 cores / 4 GB / 32 GB, UEFI, start on boot
set -euo pipefail
api=https://api.github.com/repos/home-assistant/operating-system/releases
vmid="${2:-100}"
storage="${STORAGE:-$(pvesm status 2>/dev/null | awk '$1=="local-zfs"{print $1; exit}')}"
storage="${storage:-local-lvm}"
if [ -n "${1:-}" ]; then
  ver="$1"
else
  ver=$(curl -fsSL "$api?per_page=15" | python3 -c '
import json,sys
for r in json.load(sys.stdin):
    if not r["prerelease"] and any(a["name"].endswith(".qcow2.xz") and "ova" in a["name"] for a in r["assets"]):
        print(r["tag_name"]); break')
fi
name="haos_ova-${ver}.qcow2.xz"
qm status "$vmid" >/dev/null 2>&1 && { echo "VM $vmid already exists" >&2; exit 1; }
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
wget -q "https://github.com/home-assistant/operating-system/releases/download/${ver}/${name}" -O "$work/$name"
want=$(curl -fsSL "$api/tags/$ver" | python3 -c "import json,sys;print([a['digest'] for a in json.load(sys.stdin)['assets'] if a['name']=='$name'][0])")
got="sha256:$(sha256sum "$work/$name" | cut -d' ' -f1)"
[ "$want" = "$got" ] || { echo "checksum mismatch" >&2; exit 1; }
unxz "$work/$name"
qm create "$vmid" --name homeassistant --ostype l26 --machine q35 --bios ovmf --cpu host \
  --cores 2 --memory 4096 --balloon 0 --net0 virtio,bridge=vmbr0 --scsihw virtio-scsi-pci \
  --agent enabled=1 --tablet 0 --onboot 1 --startup order=1 \
  --efidisk0 "${storage}:0,efitype=4m,pre-enrolled-keys=0"
qm disk import "$vmid" "$work/haos_ova-${ver}.qcow2" "$storage" --format raw
disk=$(qm config "$vmid" | sed -n 's/^unused0: //p')
qm set "$vmid" --scsi0 "${disk},discard=on,ssd=1" --boot order=scsi0
qm resize "$vmid" scsi0 32G
qm start "$vmid"
echo "MAC: $(qm config "$vmid" | sed -n 's/^net0: virtio=\([^,]*\).*/\1/p')"
```

!!! tip "Use a portable CPU type if you might ever move hosts"
    `--cpu host` is fastest, but live migration between two different CPUs needs a common type. Before the host swap, the VM was switched to `x86-64-v3` (one restart).

## Config in Git

- `/config` is its own Git repo per home (`ha-config-<house>`), pushed from the **Studio Code Server** add-on with a deploy key that can write to that repo only.
- `.gitignore`: `secrets.yaml`, `.storage/`, `.cloud/`, the database, logs.
- **Packages:** `homeassistant: packages: !include_dir_named packages`, one file per feature (`homelab_alerts.yaml`, `network_status.yaml`, `influxdb.yaml`, `homekit_bridge.yaml`, `camera_snapshots.yaml`…). Files that need hardware not yet installed wait in `packages_available/` and are moved in when it arrives.
- **Push-to-deploy:** a GitHub Actions runner on the Proxmox host calls an HA webhook that starts the Git pull add-on, so a push to the config repo is live in seconds.
- A `check.py` in the homelab repo validates both HA repos before anything deploys.

## Integrations

| Integration | Notes |
| --- | --- |
| Philips Hue | Local |
| WeatherFlow (Tempest) | Local UDP; plus a cloud cross-check, see [Weather](../data/weather.md) |
| ecobee | Cloud; since 2026.3 it signs in with the account and a TOTP/SMS code, no developer key |
| Rachio | Needs Nabu Casa for webhooks |
| Abode | Cloud |
| [Eufy](../data/cameras.md) Mega Security | From the Marketplace; use a separate eufy account that the main account shares devices with |
| Matter | Devices paired to [Apple Home](apple-home.md) first, then shared (Turn On Pairing Mode → paste the code in HA) |
| NUT | The UPS, via the Proxmox host |
| Glances | NAS and Proxmox host stats |
| [eero](../platform/network.md) (community) | For the router's own speed test |
| Ping | One per box, for the status map and alerts |
| [InfluxDB](../data/grafana.md) | Every state change into InfluxDB |
| Roku, Apple TV, Sonos, LinkPlay | Media status. The Apple TV integration also discovers each HomePod (no PIN needed) as a media player; an Apple TV shows a PIN on its screen, so it needs someone in the room |
| [Tailscale](../platform/remote-access.md) | Device status (read-only OAuth client) |

!!! note "HA 2026.11 changes"
    HA now serves on **port 80** (8123 only during first-boot setup), add-ons are called **Apps**, and **HACS won't install**: custom integrations come from the built-in **Settings → Marketplace** after a one-time risk acknowledgement.

## Remote access

Nabu Casa (renamed Home Assistant Link in Dec 2026) at the [weekend home](../houses/weekend-house.md), for the iPhone app and Rachio's webhooks; Tailscale everywhere else. A planned phase drops Nabu Casa: the iPhone app's internal and external URL both point at HA's LAN address, reached through Tailscale with VPN On Demand, and push notifications still go through the app's own free relay.
