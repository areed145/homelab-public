# Alerts

**Every failure becomes a GitHub issue.** You get a push from the GitHub app, the issue collects comments while the problem lasts, and closed issues are the incident log. Issues are labeled `alert` plus a label for the house.

Why GitHub issues rather than a notification app: they're free, they persist, they're searchable, you can write what you did to fix it in the issue, and the GitHub phone app already does push.

## How alerts flow

[Home Assistant](../automation/home-assistant.md) is the relay for almost everything: one webhook, one token, one place to change the format.

| Source | Reports | Path |
| --- | --- | --- |
| HA Ping checks | Any box down 5 minutes | Phone push (not an issue: these are usually transient) |
| Proxmox | Failed backups, updates, host problems; at the main home, every notification with its severity, so a successful backup only records its time | Proxmox webhook → HA → issue |
| Home Assistant | UPS on battery, no HA backup in 26 hours; at the main home also no successful VM backup in 26 hours | HA package → issue |
| [Backrest](backups.md) | Failed B2 backup, prune or check | [Backrest](backups.md) hook (Shoutrrr `generic://`) → HA → issue |
| [Grafana](../data/grafana.md) | Rack above 85°F, a room below 55°F (at either home), internet slow (on the router's own speed test), UPS load above 70%, NAS over 85% | Grafana contact point → HA → issue |
| Grafana | A house's HA stopped sending data | **GitHub direct**, so an HA outage can't hide itself |
| [Main home](../houses/main-house.md) HA | [Weekend home](../houses/weekend-house.md) unreachable 10 minutes | Straight to GitHub, labeled for the weekend home |
| Weekend home HA | The main home's Tailscale nodes off the tailnet 10 minutes | Straight to GitHub, labeled for the main home |
| [Sky Cam](../data/sky-cam.md) tracker | One of its own checks failing, or no heartbeat for 20 minutes | Webhook → main home HA → phone push |
| Scrutiny (planned) | Failing drive | Webhook → HA → issue |
| NAS | Disk and system warnings | Email |

**One issue per problem:** a Grafana alert keeps a single issue titled with the alert's name while it lasts. Firing again comments on it; resolving comments and closes it.

## The relay

A Home Assistant package with a webhook trigger and a `rest_command` that calls the GitHub API. The shape of it:

```yaml
# packages/homelab_alerts.yaml (sketch)
rest_command:
  github_issue:
    url: https://api.github.com/repos/<you>/<homelab-repo>/issues
    method: POST
    headers:
      Authorization: !secret github_issue_token   # "Bearer <fine-grained token, Issues only>"
      Accept: application/vnd.github+json
    content_type: application/json
    payload: >
      {"title": {{ title | tojson }}, "body": {{ body | tojson }},
       "labels": ["alert", "site:weekend"]}

automation:
  - alias: Homelab alert webhook to GitHub
    trigger:
      - platform: webhook
        webhook_id: !secret homelab_alert_webhook_id   # a long random string
        local_only: true
    action:
      - service: rest_command.github_issue
        data:
          title: "{{ trigger.json.title | default('Homelab alert') }}"
          body: "{{ trigger.json.message | default(trigger.json | tojson) }}"
```

**Proxmox side:** Datacenter → Notifications → Add → Webhook → `http://<ha-ip>/api/webhook/<id>`, POST, JSON body `{"title": "Proxmox: {{ escape title }}", "message": "{{ escape message }}"}`, plus a matcher for warning and error. The main home sends every notification with `"severity": "{{ severity }}"` added, and HA sorts them: a successful backup (severity info) sets a timestamp the Homelab dashboard shows, other info notices are dropped, and warnings, errors and Proxmox's test notification open an issue.

## Watching each other

- The weekend home's HA follows the main home's two Tailscale nodes (its Proxmox host and HA's Tailscale app) through the Tailscale integration: both off for 10 minutes means the main home's internet or power is out, only HA's means HA is down. Each opens an issue. It can't ping the main home directly, since its HA isn't on the tailnet itself. Reload the Tailscale integration after a new device joins, or it won't show up.
- The weekend home's Grafana alerts when the main home's data stops arriving for an hour.
- The main home's HA checks the weekend home's InfluxDB health endpoint and opens an issue itself if it's unreachable for 10 minutes. That's the one alert that can't depend on the weekend home being up.

## Avoiding noise

- **Speed tests:** HA's speedtest-cli swung between 125 and 717 Mb/s on a healthy 1 Gb/s line and opened nine issues in a day. The router's own speed test (every 6 hours, via a community [eero](network.md) integration) is steady; alert on that, and on the median of the last three.
- **Pings:** push only after 5 minutes down, and again when it's back.
- **Close issues by hand** once the cause is fixed, with a line on what it was.
