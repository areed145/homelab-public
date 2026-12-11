# Two-house homelab

An MkDocs site describing a two-house smart home and homelab (Proxmox, Home Assistant, Apple Home, InfluxDB and Grafana, Tailscale, Cloudflare Tunnel, Backblaze B2, GitHub-issue alerts and an AI-written daily digest): what's running, what's planned, and how to build something similar. Identifying details are left out or replaced with placeholders.

## Read it

The site is published with GitHub Pages from the `gh-pages` branch. To preview locally:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Then open http://127.0.0.1:8000.

## Contributing

Edit the Markdown under `docs/`. Diagrams are Mermaid, inline in the pages. Run `mkdocs build --strict` before pushing; the workflow deploys `main` to Pages.
