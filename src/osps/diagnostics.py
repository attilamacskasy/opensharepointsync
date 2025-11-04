from __future__ import annotations

# COPILOT_INSTRUCTIONS:
# Implement checks: rclone installed, Graph auth reachable, Synology reachable, write perms at targetRoot.

def run_basic_checks() -> dict:
    return {
        "rclone": "unknown",
        "graph": "unknown",
        "synology": "unknown",
        "targetRootWritable": "unknown"
    }
