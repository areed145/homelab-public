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
  B --> P["Publish (deterministic)<br/>clean HTML, draw charts,<br/>place ≤8 pictures, one template"]
  P --> M["Short email<br/>numbers, summary, needs attention"] & A["Full report on the web page<br/>archived by day (2 years)"] & PDF["PDF printout"]
```

**Context management:** the system prompt and tool definitions are cached; the facts and images are the first message; every query and result is kept, with a moving cache mark on the newest. Follow-ups ("check whether the garage sensor comes back") are saved and fed into the next day's run.

## The three reports

| | When | What | AI? |
| --- | --- | --- | --- |
| **Daily digest** | Every morning | Yesterday, midnight to midnight | Yes |
| **Weekly digest** | Sunday morning | The week against the four before: what the dailies raised and what got settled, activity by room, weekday and night, climate and HVAC against a weather model, energy, internet, outages, backups, batteries, the NAS, and **Proxmox guests' CPU and memory with anomaly detection** (busier all week, spikes beyond anything in the earlier weeks, memory creeping like a leak, frequent restarts). About 1,000 words | Yes |
| **Weather report** | Every evening | [The last 24 hours of the weather station](weather.md#the-weather-report), with interactive charts and a wind rose | No |

## One design for all three

The daily digest, the weekly digest and the weather report share one template, in the same colors as the rest of the site, light or dark to match the reader's device.

- **The email is short:** the day's numbers, a summary, a "Needs attention" box when something does, and an **Open the full report** button. No charts, no attachments.
- **The full report** lives on the website's Digest page, with Daily, Weekly and Weather tabs and a calendar of past reports. Its charts are interactive.
- **The PDF** is a light printout of the full report, for keeping or printing.

## An example

Rendered by the real report code with **made-up data**.

=== "Daily digest"

    A weekday at the weekend home: the house was empty 9 to 5, the heat ran a normal amount for the cold, and a door was left unlocked overnight.

    ![An example daily digest, full report](../assets/examples/report-daily.png){ loading=lazy }

=== "Weekly digest"

    A Sunday-to-Saturday roundup against the four weeks before, with what the dailies raised and whether each was settled.

    ![An example weekly digest, full report](../assets/examples/report-weekly.png){ loading=lazy }

=== "Weather report"

    A cold front coming through mid-morning, with rain, lightning and a wind shift to the northwest. More on the [Weather](weather.md#the-weather-report) page.

    ![An example weather report, full report](../assets/examples/report-weather.png){ loading=lazy }

=== "Emails"

    The short emails for the same three reports: daily, weekly and weather.

    ![The three example emails side by side](../assets/examples/emails.png){ loading=lazy }

## Setup

- Runs in the web container as a Docker Compose profile, from a cron line installed by the repo sync.
- Needs: an InfluxDB **read-only** token (it has no way to control anything), an Anthropic API key of its own (so usage shows separately), and an SMTP account to send from (for Gmail, an app password).
- Secrets in a mode-600 env file on the container.
- `run.sh now --no-llm --dry-run` tests queries and charts without calling Claude or emailing; `--date` or a date range backfills days, written as the next morning would have seen them.
