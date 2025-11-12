# OpenSharePointSync

> 🔄 Open-source tool to synchronize **SharePoint Online** document libraries with **on-prem** storage (e.g., **Synology NAS**), keeping your Microsoft 365 files mirrored locally.

## Status
This repository currently contains a **spec-first baseline** (skeleton + config schema + CLI stubs). Implementation comes after spec review.

## Vibe-coded MVP and spec-driven implementation of final product
Refer to `vibe-coding-mvp/README.md` for the exploratory plan: first vibe-code an MVP in the lab to probe what’s possible, map Graph API and embedded `rclone` limitations, and capture real-world lessons. Those findings will then inform the spec-driven implementation pass so the production code is rebuilt with sharper domain knowledge.

## Goals (MVP)
- Discover SharePoint **sites** and **document libraries** via **Microsoft Graph**.
- Map each library to a **Synology shared folder** (one-to-one).
- One-way sync **cloud → local** using `rclone` (default).
- All parameters in `config.json`. Interactive CLI to manage flows.

## Interactive CLI (TUI) — flows & commands

**Entry:** `osps` (OpenSharePointSync)

### Top-level menu:

1. Authenticate to Microsoft Graph
2. Discover Sites & Libraries (with include/exclude)
3. Preview Mappings (render target folder names, collisions, length checks)
4. Create Synology Shared Folders (idempotent)
5. Configure Sync Tool (rclone remote setup wizard)
6. Run Sync Now (choose: all / selection; dry-run toggle)
7. Schedule Sync on Synology (create DSM task/cron)
8. Settings (edit/save config)
9. Diagnostics (health checks, permissions, API rate)
10. Exit

### CLI commands (non-interactive):

- `osps auth device-code`
- `osps discover --include "*Finance*" --exclude "Style Library"`
- `osps map preview --output table|json`
- `osps synology folders create --apply`
- `osps sync run --all --dry-run`
- `osps schedule install --cron "*/30 * * * *"`

### UX/Validation

- Always show a “Plan” before destructive/sync actions.
- Collisions & path truncations highlighted for user approval.
- Rate-limit + retry hints if Graph throttles.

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
