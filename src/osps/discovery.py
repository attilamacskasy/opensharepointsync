from __future__ import annotations
from typing import List, Dict, Any, Iterable

# COPILOT_INSTRUCTIONS:
# Use GraphClient to enumerate sites matching include/exclude patterns.
# For each site, list drives (document libraries), and produce a model:
# { siteId, siteName, driveId, libraryName }

def pattern_match(name: str, patterns: Iterable[str]) -> bool:
    import fnmatch
    return any(fnmatch.fnmatch(name, p) for p in patterns)

def discover_sites_and_libraries(graph, include_sites, exclude_sites, include_libs, exclude_libs) -> List[Dict[str, Any]]:
    results: List[Dict[str, Any]] = []
    # TODO: implement discovery and filtering
    return results
