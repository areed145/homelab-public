# Entity service

A small service that answers **"which of these are the same thing, and how do they connect?"** Home Assistant's devices and entities, Proxmox's guests and storage, and hand-made things (the unmanaged switch, the fiber router) are resolved into **things** and **connections**. Grafana's Device page, Device map and Topology, and the daily digest, all read that one answer instead of each keeping its own rules.

- **Runs** in the Grafana container as a systemd unit, behind Cloudflare Access from outside.
- **Every 10 minutes and after each edit:** reads HA's registries over the WebSocket API (with its own read-only HA user) and Proxmox's guests from InfluxDB, resolves them with the model, **suggests aliases** (same MAC or IP, matching names), keeps every entity id each entity has had (so renames don't break history), and writes nodes, edges and members to InfluxDB. Readers take the newest snapshot.
- **The model** (`model.yaml`) is edited in its web UI: things and their members, names and kinds, links, muted members, Topology layout, hidden integrations, aliases. A GitHub Action copies the live model back into the repo hourly; the repo's copy seeds a fresh install.
- **UI:** Map, Suggestions, Things, Issues, Model.
- **API:** `/api/state`, `/api/graph`, `/api/model.yaml`, `/healthz`.

Why bother: with ~100 devices across many integrations, the same physical thing shows up two or three times (the Hue bulb in Hue, in Matter, in HomeKit Bridge), and every dashboard was growing its own matching rules. One resolved graph fixed that.
