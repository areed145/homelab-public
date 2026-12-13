# Lessons learned

The things that cost time, so they don't cost you any.

## Proxmox and hardware

- **The Proxmox ISO can't install from JetKVM's virtual drive** ("no device with valid ISO found"). Boot Debian's netboot `mini.iso` instead and install Proxmox on top of Debian. With a USB stick in hand, the plain ISO is fine.
- **JetKVM's console turns shifted keys into unshifted ones** (`:` arrives as `;`) and its URL box drops characters as you type. Paste, and copy scripts over SSH from another machine.
- **After moving Proxmox to a static bridge, check `/etc/resolv.conf`.** Debian's DHCP client emptied it when it released the old lease.
- `systemctl reboot --firmware-setup` boots straight into the BIOS: no F2 timing over a remote KVM.
- Set **After Power Failure → Power On** in every BIOS.
- **A container's cores are a cap, not a reservation.** On a 4-thread host, cap each container at 3 so a runaway one always leaves a thread for [Home Assistant](automation/home-assistant.md).
- **Live migration across CPU generations needs a common CPU type** (`x86-64-v3`), set while you can still afford a restart.
- **Install the new host on ZFS** even with one disk: a mirror can be attached later without reinstalling.
- **No monitor? Reset the old host in place.** Over Proxmox's own web shell, a script can delete the old guests and the copies of keys the new host now uses (on that disk only, never in GitHub or Tailscale), then rename it and change its address. Make it check the CPU model first, so it can never run on the new host, which answers on the same address over Tailscale.
- **Reserve a new host's address before it takes it.** Addresses inside the router's DHCP pool can already be taken by a phone.
- **Give each house's Proxmox metrics its own bucket.** Both houses had a VM called `homeassistant` and a pool called `local`, so one shared bucket mixed them up. A reused host also keeps its old metric server entry, still writing to the old house's bucket: check it.
- A small old NUC (2 cores, 16 GB) is plenty for Home Assistant + [InfluxDB](data/grafana.md) + Grafana. It stops being plenty when you add web apps with databases.

## Home Assistant

- **HA 2026.11 serves on port 80,** not 8123. Add-ons are "Apps". **HACS won't install;** use Settings → Marketplace.
- **HA's backup encryption key** changes if you reopen the wizard after closing it. Save the last one shown.
- HA auto-discovers **the wrong NUT server** if the NAS also runs one.
- **The InfluxDB integration moved to the UI.** HA imports the YAML connection and asks you to delete it; keep only the filters in YAML.
- **ecobee** no longer needs a developer key (2026.3+): sign in with the account and a code.
- The ecobee and [eufy](data/cameras.md) accounts each span **both homes**. Disable the other house's devices in each HA, and prefix their entity IDs with the other house's name.
- **Run HA's "Set up backups" wizard before your own changes, not after.** Afterward it resets retention to 3 and turns the B2 location off.

## Apple Home

- **You can't transfer ownership** of an [Apple Home](automation/apple-home.md). If you're only an admin, rebuild it as your own.
- **Adding accessories needs an iPhone on the same Wi-Fi.** Not over [Tailscale](platform/remote-access.md), not from a Mac.
- **Make automations act through scenes.** There's less to recreate after a move, and backup apps can only restore scene-based automations.
- **Controller for HomeKit is expensive for what it does.** It's now a subscription (from $4.99 a month or $39.99 a year), and beyond restoring scenes and automations during a big move it wasn't that useful. Screenshots and setup-code photos cover most rebuilds; if you need the restore, take one month and cancel.
- Apple Home shows a Matter wall switch as a light even when it runs a fan. Name it clearly.

## Network

- **Two homes on the same [eero](platform/network.md) default range can't both be routed by Tailscale.** Change one early. When you do, don't save eero's pre-filled `/16` mask: it covers the other range too.
- **ISP gateways refuse bridge mode** while their "security" add-on or extenders are active.
- **`.local` names don't cross Tailscale.**
- **A subnet router doesn't route its LAN's other machines to the far house by itself.** For a container to reach the other house, the host must accept that route (`tailscale set --accept-routes`) and the container needs a route through the host. Put that route in the service's unit so it survives restarts.

## Backups and alerts

- **B2's Daily Storage Cap defaults to the free 10 GB.** Raise it before the first backup grows past it.
- **Check every B2 bucket is private.** One here had been left public, and nobody noticed until a second bucket was set up.
- **Turn the NAS Recycle Bin off** on backup shares.
- **Test a restore.** It's the only proof.
- **Don't alert on a single speed test.** HA's speedtest swung 125–717 Mb/s on a healthy gigabit line. Use the router's own test and the median of the last three.
- **One issue per alert,** commented on while it lasts, closed on resolve. Otherwise a flapping check buries you.
- **The alert that says "HA is down" can't go through HA.** Give it its own path.
- **Test every alert path end to end, once, after setting up a second house.** The main home's GitHub token and its InfluxDB write header were both quietly wrong for a day: HA logs a failed `rest_command` but nothing pages you, so stale-backup alerts and the room-name feed never arrived. Send the Proxmox test notification and check the issue opens; call each `rest_command` with a response and look for 2xx.
- **The Tailscale integration only lists the devices it saw when it loaded.** Reload it after a new device joins the tailnet, or a check on that device has nothing to read.

## Cloudflare

- **Cloudflare won't route a hostname that still has an old record.** Delete the old A/CNAME first.
- **The tunnel setup page waits for cloudflared to connect,** so put the token in first.
- **The HA iPhone app can't get through [Cloudflare Access](platform/public-access.md).** Keep Nabu Casa or Tailscale for it.

## Weather

- **The [Tempest](data/weather.md) reports rain when wind shakes the mount.** Cross-check against its cloud API.

## Grafana and maps

- **Grafana caches a plugin's code by its version number.** Bump the version in `plugin.json` with every code change, or browsers keep running the old code.
- **Grafana's built-in CARTO key only works for its own map layers.** A custom panel that draws CARTO tiles needs your own key; without one, use a keyless basemap such as Esri's, which has no watermark.
- **A kriged coverage map reads far better than a heatmap** of raw positions: the gaps between flight paths fill in, and the edge shows real range.

## Proxmox

- **Proxmox can't bridge Wi-Fi.** A VM behind a Wi-Fi-only host ends up on a private network behind the host's NAT, where Home Assistant can't discover Apple Home, Matter or media devices. Give the host Ethernet, even a temporary cable to the router.
- **Two Pis are worth more as radios than as idle spares.** Radio went first; DNS waits for another power supply, and the router uses the ISP's DNS meanwhile rather than one Pi with no backup.

## Apple Home

- **The Hue Bridge's HomeKit code no longer pairs.** Add it to Apple Home through the Hue app's Matter link instead (turn on Local Network for the Hue app if Next does nothing).

## Deploys

- **Copy a folder as a whole tree, not file by file.** A per-file copy turned a fonts folder into an empty file on the web container, and every report failed until it was caught. A tar stream keeps folders intact.

## Working with Claude

- Claude can drive most of this through a browser (JetKVM, BIOS, installers, web UIs) while you type every password. It can't reach the house network from its own shell, so the Proxmox web Shell is how it runs commands.
- Keep the runbook as the source of truth (see [runbook conventions](houses/index.md#runbook-conventions)) and have Claude tick boxes and add what-happened notes as you go.
