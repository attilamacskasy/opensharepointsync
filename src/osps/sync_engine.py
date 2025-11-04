from __future__ import annotations
import subprocess
from typing import List

# COPILOT_INSTRUCTIONS:
# Build rclone command per mapping; support dry-run, filters, throttle, deleteBehavior.

def run_rclone_sync(remote: str, site: str, library: str, src_path: str, dst_path: str, dry_run: bool, filters: dict, throttle: dict, delete_behavior: str) -> int:
    # TODO: assemble and run rclone command; return exit code
    return 0
