# Network

Both homes use the same pattern, and it's the first thing to get right.

- **One router.** The ISP's box goes into **bridge mode** with its Wi-Fi off, so the eero is the only router, DHCP server and Wi-Fi. No double NAT, one place to reserve addresses, one Wi-Fi name.
- **eero mesh.** [Weekend home](../houses/weekend-house.md): eero Max 7 (router, in the rack) + eero Pro 6. [Main home](../houses/main-house.md): eero Max 7 (router) + one eero Beacon (it gives the outdoor permanent lights a stronger signal). Recent eeros are also **Thread border routers**, alongside the Apple TVs and HomePods.
- **Unmanaged switches.** A 24-port TP-Link in the hub rack, a small one in the main home. No VLANs: the isolation that matters is done with the Proxmox firewall on the one container that faces the internet.
- **Different subnets per home.** [Tailscale](remote-access.md) routes by subnet, and two homes on the same eero default range can't both be routed. The main home moved to its own `/24` before joining the tailnet.
- **Reserved addresses for everything with a job**, recorded in one `hosts.yaml` in the repo. Docs use placeholders like `<ha-ip>`; a small script fills them in.
- **DNS:** two Raspberry Pis with AdGuard Home (planned), set as the router's custom DNS. Undo is one switch back to Automatic.
- **Local names:** `home.arpa` as the search domain (the reserved name for home networks).
- **Thread:** Apple's Thread network, shared into [Home Assistant](../automation/home-assistant.md) from the iPhone app (Thread credentials → sync → Transfer to Home Assistant).

## Weekend home

```mermaid
flowchart TB
  fr["Fiber router<br/>bridge mode"] --> eero["eero Max 7<br/>router · DHCP · Wi-Fi · Thread"]
  eero -. mesh .- e2["eero Pro 6"]
  eero --> sw["24-port switch"]
  sw --> pve["Proxmox NUC<br/>vmbr0 bridge"]
  sw --> nas["NAS"]
  sw --> mac["Mac mini"]
  sw --> kvm["JetKVM ×2"]
  sw --> pis["Pis"]
  sw --> hue["Hue Bridge"]
  sw --> eufy["eufy HomeBase"]
  pve --> guests["HA VM · InfluxDB CT<br/>Grafana CT · web CT"]
  guests -. "web CT: outbound tunnel" .-> cf["Cloudflare"]
  pve -. "subnet router" .-> ts["Tailscale"]
  mac -. "failover router" .-> ts
```

## Main home

```mermaid
flowchart TB
  gw["ISP gateway<br/>bridge mode"] --> eero["eero Max 7<br/>router"]
  eero -. mesh .- b["eero Beacon"]
  eero -->|"Ethernet · beside the eero for now"| nuc["NUC 7 · Proxmox<br/>since Dec 13, 2026"] --> ha["HA VM<br/>+ Tailscale add-on"]
  eero -.-> sw["rack switch<br/>planned"] -.-> nuc
  eero -->|"Ethernet"| shed["Shed: Sky Cam<br/>Raspberry Pi 5 + camera"]
  shed -. "its own node" .-> ts
  nuc -. "outbound tunnel, Sky Cam page" .-> cf["Cloudflare"]
  ha -. "subnet router" .-> ts["Tailscale"]
  nuc -. "second router" .-> ts
```
