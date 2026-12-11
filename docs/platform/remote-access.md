# Remote access (Tailscale)

Tailscale connects outward only, so no ports are opened on either router. Each house has a **subnet router** that advertises its LAN, so your phone and laptop reach every device by its LAN address from anywhere.

| House | Subnet routers |
| --- | --- |
| Weekend | The Proxmox host, with the Mac mini as automatic failover |
| Main | Home Assistant's Tailscale add-on, plus the Proxmox host |

Tagged devices don't expire, and the policy auto-approves each house's route, so a rebuilt router comes back without clicking anything.

**Things to know:**

- `.local` names don't cross Tailscale. Use IPs (or your own DNS).
- If a route shows *Awaiting approval*, it was advertised before the tag took effect: approve it by hand and disable key expiry on that machine.
- Tailscale's "SSH enabled, but access controls don't allow anyone" warning is expected until your own devices join.
- Keep a way in that doesn't depend on Tailscale (JetKVM Cloud with 2FA) for when the router box itself is down.

## The policy

A trimmed version of the real policy. The main house's machines can reach only InfluxDB and the NAS's SMB share at the weekend house; your own devices reach everything; nothing can use Funnel.

```jsonc
{
  "hosts": {
    "weekend-lan": "<weekend-lan>",   // e.g. 10.10.0.0/24
    "main-lan":    "<main-lan>",      // e.g. 10.20.0.0/24
    "weekend-nas": "<nas-ip>/32",
  },
  "tagOwners": {
    "tag:router": ["autogroup:admin"],   // weekend house routers
    "tag:main":   ["autogroup:admin"],   // main house routers
  },
  "autoApprovers": {
    "routes": {
      "<weekend-lan>": ["tag:router"],
      "<main-lan>":    ["tag:main"],
    },
  },
  "acls": [
    // You and your devices: everything, including both houses.
    {
      "action": "accept",
      "src":    ["autogroup:member"],
      "dst":    ["autogroup:self:*", "tag:router:*", "tag:main:*", "weekend-lan:*", "main-lan:*"],
    },
    // The main house writes history to InfluxDB and backs up to the NAS. Nothing else.
    {
      "action": "accept",
      "src":    ["tag:main"],
      "dst":    ["weekend-lan:8086", "weekend-nas:445"],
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
