from __future__ import annotations

# COPILOT_INSTRUCTIONS:
# For Synology DSM: output instructions or create a minimal cron line the user can add.
# Future: programmatically create a DSM task (API).

def render_cron_line(cron_expr: str, command: str) -> str:
    return f"{cron_expr} {command}"
