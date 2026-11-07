#!/usr/bin/env python3
"""Single entry point for Cloudflare Pages and local/GitHub automated builds."""
import subprocess
import sys
import os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def run(*args):
    print('+', ' '.join(args), flush=True)
    subprocess.run([sys.executable, *args], cwd=ROOT, check=True)

if __name__=='__main__':
    run('scripts/archive_articles.py','--ingest-only')
    run('scripts/prepare_image_fallbacks.py')
    run('scripts/route_article_source_links.py')
    run('scripts/build_library.py')
    run('scripts/verify_english_editions.py')
    run('scripts/archive_articles.py','--generate-only')
    run('scripts/discover_article_sources.py')
    run('scripts/audit_media_dependencies.py')
    if os.environ.get('GITHUB_EVENT_NAME') == 'schedule':
        run('scripts/monitor_source_links.py')
    # The independent-site library is a complete copy of the generated library.
    import shutil
    for name in ('discovered-sources.json',):
        shutil.copy2(ROOT/'site'/'data'/name, ROOT/'independent-site'/'library'/'data'/name)
    run('scripts/validate_archive.py')
