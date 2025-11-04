from __future__ import annotations
import unicodedata
from typing import Dict

def sanitize_name(name: str, replacements: Dict[str, str], max_length: int, normalize: bool) -> str:
    s = unicodedata.normalize("NFKC", name) if normalize else name
    for k, v in replacements.items():
        s = s.replace(k, v)
    return s[:max_length]

def make_folder_name(template: str, site_name: str, library_name: str, replacements, max_len, normalize=True) -> str:
    raw = template.format(siteName=site_name, libraryName=library_name)
    return sanitize_name(raw, replacements, max_len, normalize)
