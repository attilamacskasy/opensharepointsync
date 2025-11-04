# OpenSharePointSync — AI Instructions (Spec Baseline)

Purpose: Microsoft Graph API + custom Python/PowerShell sync, JSON config, interactive CLI, SharePoint→Synology mapping, Synology shared folder creation, `rclone`-based sync.

## Product Goals (MVP)
- Discover SharePoint sites & document libraries (Graph).
- Map each library to a Synology shared folder (one-to-one).
- One-way sync cloud→local (rclone).
- JSON config; interactive CLI; idempotent, dry-run by default.

## Core Modules
- `graph_client.py` — MSAL auth, Graph calls (sites, drives, delta).
- `discovery.py` — enumerate sites & libraries into a mapping model.
- `mapping.py` — name templating, sanitization, collision policy.
- `synology.py` — create shared folders (SSH or DSM API).
- `sync_engine.py` — orchestrate `rclone` sync per library.
- `config.py` — pydantic models & schema validation.
- `cli.py` — Typer+Rich interactive flows.
- `scheduler.py` — cron/DSM task creation (scaffold).
- `diagnostics.py` — health checks.
- `logging_setup.py`, `utils.py`.

## MS Graph
- Scopes: `Sites.Read.All`, `Files.Read.All` (MVP).
- Endpoints: `/sites?search=*`, `/sites/{id}/drives`, `/drives/{id}/root/delta`, etc.

## Safety
- Dry-run default. `deleteBehavior=no_delete` default.
- Store delta tokens by drive in `.state/`.
- Retry/backoff for 429/503.

## Copilot Directives
- Typed Python 3.11+, pydantic, Typer, Rich, MSAL, httpx, paramiko.
- No secrets in logs. Small, testable functions. Dependency injection for IO.
