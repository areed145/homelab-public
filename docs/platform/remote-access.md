# Remote access (Tailscale)

Tailscale connects outward only, so no ports are opened on either router. Each home has a **subnet router** that advertises its LAN, so your phone and laptop reach every device by its LAN address from anywhere.

| House | Subnet routers |
| --- | --- |
| Weekend | The Proxmox host, with the Mac mini as automatic failover |
| Main | [Home Assistant](../automation/home-assistant.md)'s Tailscale add-on, plus the Proxmox host |

Tagged devices don't expire, and the policy auto-approves each home's route, so a rebuilt router comes back without clicking anything.

**Things to know:**

- `.local` names don't cross Tailscale. Use IPs (or your own DNS).
- If a route shows *Awaiting approval*, it was advertised before the tag took effect: approve it by hand and disable key expiry on that machine.
- Tailscale's "SSH enabled, but access controls don't allow anyone" warning is expected until your own devices join.
- Keep a way in that doesn't depend on Tailscale (JetKVM Cloud with 2FA) for when the router box itself is down.

## The policy

A trimmed version of the real policy. The [main home](../houses/main-house.md)'s machines can reach only [InfluxDB](../data/grafana.md) and the NAS's SMB share at the [weekend home](../houses/weekend-house.md); the weekend home's [entity service](../data/entities.md) can reach only the main home's Home Assistant web port (Dec 13, 2026); your own devices reach everything; nothing can use Funnel.

```jsonc
{
  "hosts": {
    "weekend-lan": "<weekend-lan>",   // e.g. 10.10.0.0/24
    "main-lan":    "<main-lan>",      // e.g. 10.20.0.0/24
    "weekend-nas": "<nas-ip>/32",
    "entities":    "<entity-service-ip>/32",
    "main-ha":     "<main-ha-ip>/32",
  },
  "tagOwners": {
    "tag:router": ["autogroup:admin"],   // weekend home routers
    "tag:main":   ["autogroup:admin"],   // main home routers
  },
  "autoApprovers": {
    "routes": {
      "<weekend-lan>": ["tag:router"],
      "<main-lan>":    ["tag:main"],
    },
  },
  "acls": [
    // You and your devices: everything, including both homes.
    {
      "action": "accept",
      "src":    ["autogroup:member"],
      "dst":    ["autogroup:self:*", "tag:router:*", "tag:main:*", "weekend-lan:*", "main-lan:*"],
    },
    // The main home writes history to InfluxDB and backs up to the NAS. Nothing else.
    {
      "action": "accept",
      "src":    ["tag:main"],
      "dst":    ["weekend-lan:8086", "weekend-nas:445"],
    },
    // The entity service reads the main home's HA registries, through the weekend router. Only HA's port; it comes
    // from a LAN address, so the source names the host as well as the router.
    {
      "action": "accept",
      "src":    ["tag:router", "entities"],
      "dst":    ["main-ha:80"],
    },
    // Tagged machines get no other rule as a source, so they can't open
    // connections to your phone or laptop.
  ],
  "ssh": [
    {
      "action": "check",
      "src":    ["autogroup:member"],
      "dst":    ["tag:router", "tag:main"],
      "users":  ["root", "autogroup:nonroot"],
      "checkPeriod": "12h",
    },
  ],
}
```

## Subnet router on a Proxmox host

```bash
curl -fsSL https://tailscale.com/install.sh | sh     # or Tailscale's signed apt repo
echo 'net.ipv4.ip_forward = 1' > /etc/sysctl.d/99-tailscale.conf
echo 'net.ipv6.conf.all.forwarding = 1' >> /etc/sysctl.d/99-tailscale.conf
sysctl -p /etc/sysctl.d/99-tailscale.conf
tailscale up --advertise-routes=<weekend-lan> --advertise-tags=tag:router
```
