# Network

Both houses use the same pattern, and it's the first thing to get right.

- **One router.** The ISP's box goes into **bridge mode** with its Wi-Fi off, so the eero is the only router, DHCP server and Wi-Fi. No double NAT, one place to reserve addresses, one Wi-Fi name.
- **eero mesh.** Weekend house: eero Max 7 (router, in the rack) + eero Pro 6. Main house: eero Pro + eero Beacon. Recent eeros are also **Thread border routers**, alongside the Apple TVs and HomePods.
- **Unmanaged switches.** A 24-port TP-Link in the hub rack, a small one in the main house. No VLANs: the isolation that matters is done with the Proxmox firewall on the one container that faces the internet.
- **Different subnets per house.** Tailscale routes by subnet, and two houses on the same eero default range can't both be routed. The main house moved to its own `/24` before joining the tailnet.
- **Reserved addresses for everything with a job**, recorded in one `hosts.yaml` in the repo. Docs use placeholders like `<ha-ip>`; a small script fills them in.
- **DNS:** two Raspberry Pis with AdGuard Home (planned), set as the router's custom DNS. Undo is one switch back to Automatic.
- **Local names:** `home.arpa` as the search domain (the reserved name for home networks).
- **Thread:** Apple's Thread network, shared into Home Assistant from the iPhone app (Thread credentials → sync → Transfer to Home Assistant).

## Weekend house

```mermaid
flowchart LR
  isp["ISP fiber"] --> fr["Fiber router<br/>bridge mode"] --> eero["eero Max 7<br/>router · DHCP · Wi-Fi · Thread"]
  eero -. mesh .- e2["eero Pro 6"]
  eero --> sw["24-port switch"]
  sw --> pve["Proxmox NUC<br/>vmbr0 bridge"]
  pve --> ha["HA VM"] & c110["InfluxDB CT"] & c111["Grafana CT"] & c112["web CT<br/>(firewalled)"]
  sw --> nas["NAS"] & mac["Mac mini"] & kvm["JetKVM ×2"] & pis["Pis"] & hue["Hue Bridge"] & eufy["eufy HomeBase"]
  c112 -. "outbound tunnel" .-> cf["Cloudflare"]
  pve -. "subnet router" .-> ts["Tailscale"]
  mac -. "failover router" .-> ts
```

## Main house

```mermaid
flowchart LR
  isp["ISP fiber"] --> gw["ISP gateway<br/>bridge mode"] --> eero["eero Pro<br/>router"]
  eero -. mesh .- b["eero Beacon"]
  eero --> sw["rack switch"] --> nuc["NUC 7 · Proxmox"] --> ha["HA VM<br/>+ Tailscale add-on"]
  ha -. "subnet router" .-> ts["Tailscale"]
  nuc -. "second router" .-> ts
```
