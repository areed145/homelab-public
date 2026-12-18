# Project

These docs are developed in the open at [areed145/homelab-public](https://github.com/areed145/homelab-public) and
published at [areed145.github.io/homelab-public](https://areed145.github.io/homelab-public/).

## Roadmap

[Roadmap](../roadmap.md) says what to do next, in order, across both homes. The runbooks keep their phase numbers,
so the roadmap and commits can point at them.

## Changelog

Each change is a commit on `main`, and the site publishes on every push to `main`, so the
[commit history](https://github.com/areed145/homelab-public/commits/main) is the changelog. Notes in italics under a
runbook step record what actually happened when it was done.

## Working on these docs

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
mkdocs serve                  # http://127.0.0.1:8000
mkdocs build --strict         # must pass before pushing
```

- Diagrams are Mermaid, inline in the pages.
- Product pictures in the bill of materials come from `tools/product-images.txt`: add a slug and a product page,
  and the Product images workflow fetches the picture and commits it.
- Use American English, and keep secrets and real addresses out: placeholders such as `<pve-ip>` stand in for them.
- Keep the docs in the shared order: Home, Getting started, Concepts, Guides, Reference, Operations, Project.
