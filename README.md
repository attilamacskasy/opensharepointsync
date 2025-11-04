# OpenSharePointSync

> 🔄 Open-source tool to synchronize **SharePoint Online** document libraries with **on-prem** storage (e.g., **Synology NAS**), keeping your Microsoft 365 files mirrored locally.

## Status
This repository currently contains a **spec-first baseline** (skeleton + config schema + CLI stubs). Implementation comes after spec review.

## Goals (MVP)
- Discover SharePoint **sites** and **document libraries** via **Microsoft Graph**.
- Map each library to a **Synology shared folder** (one-to-one).
- One-way sync **cloud → local** using `rclone` (default).
- All parameters in `config.json`. Interactive CLI to manage flows.

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m osps.cli --help
```

## Config
See `config.example.json` and `schema/config.schema.json`. JSON Schema-driven validation (pydantic).

## Development
- Python 3.11+
- Typer + Rich for CLI/TUI
- MSAL for Graph
- Paramiko (SSH) or DSM API for Synology

## License
MIT — see `LICENSE`.
