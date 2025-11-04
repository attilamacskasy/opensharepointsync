from __future__ import annotations
from typing import Dict

# COPILOT_INSTRUCTIONS:
# Implement SSH mode first:
# - Check if shared folder exists (synoshare --enum all)
# - Create if missing; set owner/group/mode
# API mode can be scaffolded for later.

class SynologyManager:
    def __init__(self, cfg: Dict):
        self.cfg = cfg

    def ensure_shared_folder(self, name: str, target_root: str) -> None:
        # TODO: run commands via paramiko; idempotent
        pass
