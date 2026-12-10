"""Delay each ERPNext service until the bootstrap job confirmed the site."""
import json
import os
import re
import sys
import time
from pathlib import Path

site = os.environ.get('FRAPPE_SITE_NAME', '')
if len(site) > 253 or not site or any(
    not re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', label)
    for label in site.split('.')
):
    raise SystemExit('Invalid FRAPPE_SITE_NAME; use the assigned lowercase DNS name.')
base = Path('/home/frappe/frappe-bench')
os.chdir(base)
marker = base / 'sites' / site / '.kiunit-ready.json'
deadline = time.monotonic() + 2400
while True:
    try:
        ready = json.loads(marker.read_text(encoding='utf-8'))
        if ready.get('site') == site and ready.get('imageVersion') == 'v16.62.0' and ready.get('erpnextInstalled') is True:
            break
    except (OSError, ValueError):
        pass
    if time.monotonic() >= deadline:
        raise SystemExit('ERPNext bootstrap has not completed; inspect the bootstrap Job. The service will retry on restart.')
    time.sleep(3)
# The bootstrap executed the official asset-link entrypoint once. All roles use
# the shared symlink and their own immutable image assets, avoiding concurrent rm/ln.
os.umask(0o002)
if len(sys.argv) < 2:
    raise SystemExit('Missing ERPNext service command')
os.execvp(sys.argv[1], sys.argv[1:])
