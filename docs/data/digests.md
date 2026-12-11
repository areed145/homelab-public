# Daily and weekly digests

Every morning **Claude** writes up yesterday at the house, midnight to midnight, from [InfluxDB](grafana.md): the alarm, who moved through which rooms, doors and camera detections, outages, internet, the UPS, temperatures and humidity, HVAC runtime, weather and lightning, energy, batteries, and what changed. It looks into anything odd with its own **read-only** queries, writes links into [Grafana](grafana.md), and describes the cameras' pictures of the day.

## Deterministic vs agentic

Claude decides only inside the loop: which extra queries to run, whether to add a chart, what to write, and where to place charts and pictures. Everything else is fixed code, so the same data gives the same facts.

```mermaid
flowchart TD
  T["Morning cron"] --> G["Gather (deterministic)<br/>Flux queries, baselines, z-scores,<br/>weather forecast, backups, presence,<br/>notes, yesterday's follow-ups"]
  G --> F["facts JSON + labeled pictures"]
  F --> CL{"Claude loop<br/>(capped turns)"}
  CL -->|run_flux| Q["Read-only Flux<br/>≤200 rows, ≤20k chars,<br/>must stop at the day's midnight"]
  Q --> CL
  CL -->|add_chart| AC["Chart from its own query"]
  AC --> CL
  CL -->|done| B["HTML body with chart<br/>and picture slots"]
  B --> P["Publish (deterministic)<br/>clean HTML, draw charts,<br/>place ≤8 pictures, style email"]
  P --> M["Email"] & A["Archive by day (2 years)<br/>+ web page"]
```

**Context management:** the system prompt and tool definitions are cached; the facts and images are the first message; every query and result is kept, with a moving cache mark on the newest. Follow-ups ("check whether the garage sensor comes back") are saved and fed into the next day's run.

## The three emails

| | When | What | AI? |
| --- | --- | --- | --- |
| **Daily digest** | Every morning | Yesterday, midnight to midnight | Yes |
| **Weekly digest** | Sunday morning | The week against the four before: what the dailies raised and what got settled, activity by room, weekday and night, climate and HVAC against a weather model, energy, internet, outages, backups, batteries, the NAS, and **Proxmox guests' CPU and memory with anomaly detection** (busier all week, spikes beyond anything in the earlier weeks, memory creeping like a leak, frequent restarts). About 1,000 words | Yes |
| **Weather sheet** | Every evening | [One-page PDF](weather.md#the-weather-sheet) of the last 24 hours | No |

## An example

A daily digest as it arrives by email. This one was rendered by the real digest code (the same layout, charts and styling), with made-up data and text written in the digest's style; real ones also carry camera pictures and links into Grafana.

<figure markdown>
![An example daily digest](../assets/examples/daily-digest.png){ loading=lazy width="540" }
</figure>

## Setup

- Runs in the web container as a Docker Compose profile, from a cron line installed by the repo sync.
- Needs: an InfluxDB **read-only** token (it has no way to control anything), an Anthropic API key of its own (so usage shows separately), and an SMTP account to send from (for Gmail, an app password).
- Secrets in a mode-600 env file on the container.
- `run.sh now --no-llm --dry-run` tests queries and charts without calling Claude or emailing; `--date` or a date range backfills days, written as the next morning would have seen them.
