#!/usr/bin/env python3
"""Remove copies of pre-final article manuscripts inherited from older repository versions.

Never delete approved article records. Once migration completes, research references
from earlier drafts exist as URL-only metadata in source-leads-from-earlier-research.json.
"""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LEGACY=ROOT/'research'/'imports'
removed=[]
if LEGACY.exists():
    for path in sorted(LEGACY.rglob('*')):
        if path.is_file() and path.suffix.lower() in {'.html','.txt'}:
            removed.append(str(path.relative_to(ROOT)))
            path.unlink()
    for path in sorted(LEGACY.rglob('*'),reverse=True):
        if path.is_dir() and not any(path.iterdir()): path.rmdir()
    if LEGACY.is_dir() and not any(LEGACY.iterdir()):LEGACY.rmdir()
print(f'Pruned {len(removed)} stale pre-final manuscripts from legacy imports.')
