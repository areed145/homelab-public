# Entity service

**What it's for:** answering one question, *"which of these are the same thing, and how do they connect?"*

With about a hundred devices across many integrations, the same physical thing shows up two or three times. A Hue bulb appears once through the Hue integration, again through Matter, and again through [HomeKit Bridge](../automation/apple-home.md). A NAS appears through its own integration and through a monitoring tool. Proxmox knows the guests, [Home Assistant](../automation/home-assistant.md) knows the devices, and neither knows about the unmanaged switch or the ISP's fiber router. Every dashboard was growing its own rules to match these up.

The entity service does that matching once. It reads Home Assistant's devices and entities, Proxmox's node, guests and storage, and a short hand-written model, and resolves them into **things** and **connections**. [Grafana](grafana.md)'s Device page, Device map and Topology, and the [daily digest](digests.md), all read that one answer.

## How it works

```mermaid
flowchart LR
  subgraph IN["Read every 10 minutes and after each edit"]
    HA["Home Assistant<br/>device and entity registries<br/>(WebSocket, read-only user)"]:::ha
    PX["Proxmox node, guests, storage<br/>(from InfluxDB)"]:::compute
    MOD["model.yaml<br/>things, links, aliases"]:::gh
  end
  HA --> R["Resolve<br/>group members into things,<br/>draw connections"]:::svc
  PX --> R
  MOD --> R
  R --> S["Suggest<br/>same MAC, same IP,<br/>matching names"]:::svc
  R --> L["Ledger<br/>every entity id each<br/>entity has had"]:::svc
  R --> P["Publish<br/>nodes, edges, members"]:::svc
  P --> DB[("InfluxDB")]:::store
  DB --> G1["Grafana: Device page"]:::graf
  DB --> G2["Grafana: Device map"]:::graf
  DB --> G3["Grafana: Topology"]:::graf
  R --> API["/api/graph"]:::svc --> DIG["Daily digest"]:::graf
  S --> UI["Web UI"]:::user
  classDef ha fill:#bbdefb,stroke:#0d47a1,color:#0d47a1
  classDef compute fill:#d1c4e9,stroke:#4527a0,color:#311b92
  classDef gh fill:#e0e0e0,stroke:#24292f,color:#24292f
  classDef svc fill:#fff9c4,stroke:#f57f17,color:#5d4037
  classDef store fill:#b2dfdb,stroke:#004d40,color:#004d40
  classDef graf fill:#ffccbc,stroke:#bf360c,color:#4e1a00
  classDef user fill:#eceff1,stroke:#546e7a,color:#263238
```

1. **Read.** The service pulls Home Assistant's device, entity, area and floor registries over the WebSocket API, using its own read-only HA user, and the Proxmox node, guests and storage pools from the metrics already in InfluxDB.
2. **Resolve.** Devices with the same name, devices the model names as members of a thing, and accepted aliases become one thing. Each thing gets a kind (infrastructure, hub, device, service), an area, the floor that area is on in its own home, and a status. Connections come from the model's links, from Home Assistant's "connected via", from per-integration rules ("every ecobee device hangs off the router, over Wi-Fi") and from Proxmox ("this guest runs on that node").
3. **Suggest.** Pairs of things that share a MAC address or an IP, or whose names match once the noise is stripped, are offered as suggestions. You click **Same thing** or **Different**; either answer is saved in the model, so it's never asked again.
4. **Remember.** A ledger keeps every entity id each entity has ever had, so renaming something in Home Assistant doesn't break its history in Grafana.
5. **Publish.** The resolved graph is written to InfluxDB as nodes, edges and members. Readers always take the newest snapshot.

### Editing the model

```mermaid
flowchart LR
  UI["Web UI<br/>join, split, link, rename"]:::user -- "saves" --> LIVE["Live model.yaml<br/>on the service"]:::svc
  LIVE -- "re-resolve now" --> R["Resolved graph"]:::svc
  LIVE -- "hourly GitHub Action<br/>on the self-hosted runner" --> GIT["model.yaml<br/>in the repo"]:::gh
  GIT -- "seeds a fresh install;<br/>a merged change applies on deploy" --> LIVE
  classDef user fill:#eceff1,stroke:#546e7a,color:#263238
  classDef svc fill:#fff9c4,stroke:#f57f17,color:#5d4037
  classDef gh fill:#e0e0e0,stroke:#24292f,color:#24292f
```

A change merged in Git goes live on the next deploy, as long as nobody has edited the model in the UI since the last hourly sync. Device references by name are pinned to Home Assistant's device IDs on the next run, so renaming a device in HA can't break the model. The same goes for joins the service makes because two names match: the first time it makes one, it writes it into the model by device ID, so a later rename on either side keeps it, and **Split** is the only way to undo it.

## Two homes

Since Dec 13, 2026 the service reads both homes: each house's Home Assistant (the main home's over Tailscale) and each house's Proxmox metrics, which sit in separate InfluxDB buckets because both houses have a VM called `homeassistant` and a storage pool called `local`.

- **Every thing has a house:** the weekend home, the main home, or *shared* (Tailscale, the internet, cloud services, B2).
- **References carry the house.** The weekend home's references keep their old form, so nothing in the model changed meaning; the main home's are prefixed with its name (`ha:<house>:<id>`, `@<house>:Name`).
- **Names only join within one house.** Both houses have an Apple TV and a Living Room, so a same-name match never crosses houses, and suggestions never pair two houses. A rule that points at one house's gear ("every ecobee hangs off the router") leaves the other house's devices alone.
- **Each house's services** and unconnected devices hang off its own Home Assistant.
- **The UI** has a status pill for each house's HA and Proxmox, and a house filter on the Map and Things tabs. The published nodes carry a `site` field, which Grafana's Device map and Device page use for a **House** choice (both homes, or one home plus the shared things).
- **Reaching the other house:** the weekend home's Proxmox host accepts the main home's Tailscale route, and the service's container routes the main home's range through it. The tailnet policy lets it reach the main home's Home Assistant on its web port and nothing else.


The model is small and readable. A trimmed example:

```yaml
things:
  - id: nuc
    label: NUC
    area: Rack
    kind: infrastructure
  - id: ha
    label: Home Assistant
    members: ['@Home Assistant Core', 'proxmox:homeassistant']
links:
  - [nuc, switch, ethernet]
  - ['@UPS', nuc, USB]
integrations:
  ecobee: ['@Router', wi-fi]        # every ecobee device connects to the router over Wi-Fi
aliases:
  - ['ha:<device-id>', 'ha:<other-device-id>']   # accepted suggestions
```

## What it looks like

These use **sample data**.

=== "Map"

    Every thing and how it connects. Squares are infrastructure, orange circles are hubs, green circles are devices; dashed lines are logical (runs on, tailnet) or radio.

    ![Entity service map](../assets/entities/map.png){ loading=lazy }

=== "Suggestions"

    Pairs that look like one real thing, with the reason and a confidence.

    ![Entity service suggestions](../assets/entities/suggestions.png){ loading=lazy }

=== "A thing"

    One lamp seen through three integrations, resolved into one thing: its names, its members, its entities and its connections. Each member can be split off or muted.

    ![One thing in the entity service](../assets/entities/thing.png){ loading=lazy }

## The details

| | |
| --- | --- |
| **Runs** | In the Grafana container, as a systemd unit; behind [Cloudflare Access](../platform/public-access.md) from outside, open on the LAN and [Tailscale](../platform/remote-access.md) |
| **Written in** | Python (Starlette), about 1,200 lines, with tests for the resolver |
| **UI tabs** | Map, Suggestions, Things, Issues (unresolved and renamed entities), Model |
| **API** | `/api/state` (everything the UI shows), `/api/graph` (things and edges, for the digest), `/api/model.yaml`, `/healthz` |
| **Secrets** | An HA token and an InfluxDB token in an env file on the container, never in Git |
| **Deploy** | The same repo sync as Grafana copies the code and restarts the service when it changes |

!!! tip "Do you need one?"
    Not at first. With one home and a few dozen devices, Home Assistant's own device pages are enough. It earns its keep once the same device shows up under several integrations, or once you want a map of what connects to what.
