# Homelab

An MkDocs site for a smart home and homelab (Proxmox, Home Assistant, Apple Home, InfluxDB and Grafana, Tailscale, Cloudflare Tunnel, Backblaze B2, GitHub-issue alerts and an AI-written daily digest), with a guide for one home and the full setup across two.

Published with GitHub Pages: https://areed145.github.io/homelab-public/

## Preview locally

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
mkdocs serve
```

Then open http://127.0.0.1:8000. Edit the Markdown under `docs/`; diagrams are Mermaid, inline in the pages. Run `mkdocs build --strict` before pushing; the workflow deploys `main` to Pages.

---

Part of [Adam Reeder's projects](https://areed145.github.io/) · [CV](https://areed145.github.io/cv/)
