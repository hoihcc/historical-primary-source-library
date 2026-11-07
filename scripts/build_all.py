#!/usr/bin/env python3
"""Single entry point for Cloudflare Pages and local/GitHub automated builds."""
import subprocess
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def run(*args):
    print('+', ' '.join(args), flush=True)
    subprocess.run([sys.executable, *args], cwd=ROOT, check=True)

if __name__=='__main__':
    run('scripts/archive_articles.py','--ingest-only')
    run('scripts/build_library.py')
    run('scripts/verify_english_editions.py')
    run('scripts/archive_articles.py','--generate-only')
    run('scripts/discover_article_sources.py')
    # The independent-site library is a complete copy of the generated library.
    import shutil
    for name in ('discovered-sources.json',):
        shutil.copy2(ROOT/'site'/'data'/name, ROOT/'independent-site'/'library'/'data'/name)
    run('scripts/validate_archive.py')
