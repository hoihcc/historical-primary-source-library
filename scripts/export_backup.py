#!/usr/bin/env python3
"""Export a portable offline backup OUTSIDE the Git repository.

No GitHub Actions artifacts are used, keeping GitHub Free Actions artifact usage low.
Use --git-bundle for local Git history when run from a real git clone.
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
EXCLUDE={'.git','__pycache__','.venv','node_modules','.pytest_cache'}

def run(dest:Path,with_bundle:bool=False):
    dest=dest.expanduser().resolve()
    if dest.is_relative_to(ROOT):
        raise SystemExit('Backup destination must be outside the repository to avoid growing Git history.')
    dest.parent.mkdir(parents=True, exist_ok=True)
    paths=[]
    for f in sorted(ROOT.rglob('*')):
        if not f.is_file() or any(p in EXCLUDE for p in f.relative_to(ROOT).parts):continue
        paths.append(f)
    hashes={str(f.relative_to(ROOT)):hashlib.sha256(f.read_bytes()).hexdigest() for f in paths}
    with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as archive:
        for f in paths:archive.write(f,'historical-primary-source-library/'+str(f.relative_to(ROOT)))
        archive.writestr('historical-primary-source-library/BACKUP_SHA256.json',json.dumps(hashes,indent=2)+'\n')
    print(f'Created portable backup: {dest} ({len(paths)} files; {dest.stat().st_size:,} bytes)')
    if with_bundle:
        r=subprocess.run(['git','-C',str(ROOT),'rev-parse','--is-inside-work-tree'],capture_output=True,text=True)
        if r.returncode:
            print('Git history bundle not available: source is not a Git clone.')
        else:
            bundle=dest.with_suffix('.bundle')
            subprocess.run(['git','-C',str(ROOT),'bundle','create',str(bundle),'--all'],check=True)
            print(f'Created Git-history bundle: {bundle}')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    default=ROOT.parent/('HOIHCC-Research-Backup-'+datetime.now(timezone.utc).strftime('%Y%m%d')+'.zip')
    ap.add_argument('--output',type=Path,default=default)
    ap.add_argument('--git-bundle',action='store_true')
    args=ap.parse_args()
    run(args.output,args.git_bundle)
