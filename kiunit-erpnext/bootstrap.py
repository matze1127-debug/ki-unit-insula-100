"""One-site bootstrap for a new KI-Unit ERPNext installation.
Runs as the image's frappe user, after the official asset-link entrypoint.
No database/site deletion, --force, password reset, or automatic major migration.
"""
import fcntl
import json
import os
import re
import subprocess
import time
from pathlib import Path

import pymysql
import redis

BASE = Path('/home/frappe/frappe-bench')
os.chdir(BASE)
site = os.environ.get('FRAPPE_SITE_NAME', '')
if len(site) > 253 or not site or any(
    not re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', label)
    for label in site.split('.')
):
    raise SystemExit('FRAPPE_SITE_NAME must be a lowercase DNS name without URL, slash, port or whitespace.')
for required in ('MYSQL_ROOT_PASSWORD', 'FRAPPE_ADMIN_PASSWORD', 'FRAPPE_DB_PASSWORD', 'REDIS_PASSWORD'):
    if not os.environ.get(required):
        raise SystemExit('Required generated credential missing: ' + required)

sites = BASE / 'sites'
site_dir = sites / site
marker = site_dir / '.kiunit-ready.json'
lock = open(sites / '.kiunit-bootstrap.lock', 'a', encoding='utf-8')
fcntl.flock(lock, fcntl.LOCK_EX)

# Readiness checks authenticate, rather than only testing open TCP sockets.
def database_ready():
    connection = pymysql.connect(
        host=os.environ['DB_HOST'], port=int(os.environ['DB_PORT']),
        user='root', password=os.environ['MYSQL_ROOT_PASSWORD'],
        connect_timeout=5, read_timeout=5, write_timeout=5,
    )
    try:
        connection.ping(reconnect=False)
    finally:
        connection.close()


def wait_for(label, check):
    deadline = time.monotonic() + 1200
    while True:
        try:
            check()
            print(label + ' ready', flush=True)
            return
        except Exception as error:
            if time.monotonic() >= deadline:
                # Print only exception type, never a connection string or password.
                raise SystemExit(label + ' did not become ready: ' + type(error).__name__) from None
            time.sleep(5)


wait_for('MariaDB', database_ready)
for label, variable in [('Redis cache', 'REDIS_CACHE_URL'), ('Redis queue', 'REDIS_QUEUE_URL')]:
    client = redis.Redis.from_url(os.environ[variable], socket_connect_timeout=5, socket_timeout=5)
    wait_for(label, client.ping)
    client.close()


def bench(*arguments, capture=False, timeout=1800):
    # Never echo command lines: new-site arguments contain generated credentials.
    try:
        result = subprocess.run(
            ['bench', *arguments], check=False, stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE if capture else None,
            stderr=None, text=True, timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        raise SystemExit('A bench operation timed out; inspect the application logs. No command arguments are printed.') from None
    except OSError:
        raise SystemExit('Could not launch bench; inspect the image and process permissions.') from None
    if result.returncode:
        raise SystemExit('bench ' + arguments[0] + ' failed; inspect the preceding application error. No site was deleted or recreated.')
    return result.stdout if capture else ''


(sites / 'apps.txt').write_text(
    '\n'.join(sorted(path.name for path in (BASE / 'apps').iterdir() if path.is_dir())) + '\n',
    encoding='utf-8',
)
bench('set-config', '-g', 'db_host', os.environ['DB_HOST'])
bench('set-config', '-gp', 'db_port', os.environ['DB_PORT'])
bench('set-config', '-g', 'redis_cache', os.environ['REDIS_CACHE_URL'])
bench('set-config', '-g', 'redis_queue', os.environ['REDIS_QUEUE_URL'])
bench('set-config', '-g', 'redis_socketio', os.environ['REDIS_QUEUE_URL'])
bench('set-config', '-gp', 'socketio_port', '9000')
bench('set-config', '-g', 'chromium_path', '/usr/lib/chromium/chromium-headless-shell')

config = site_dir / 'site_config.json'
if not config.exists():
    if site_dir.exists():
        raise SystemExit('The site directory already exists without site_config.json. Refusing to overwrite partial or restored data; operator repair required.')
    print('Creating the new ERPNext site and first Administrator account', flush=True)
    bench(
        'new-site', '--db-type', 'mariadb',
        '--db-root-username', 'root', '--db-root-password', os.environ['MYSQL_ROOT_PASSWORD'],
        '--db-password', os.environ['FRAPPE_DB_PASSWORD'],
        '--admin-password', os.environ['FRAPPE_ADMIN_PASSWORD'],
        '--mariadb-user-host-login-scope', '%', '--install-app', 'erpnext', '--set-default', site,
    )
else:
    print('Existing site found; preserving its users, passwords and database', flush=True)

# Failure to read an existing database is deliberately not treated as an empty site.
installed = json.loads(bench('--site', site, 'list-apps', '--format', 'json', capture=True))
if 'erpnext' not in installed.get(site, []):
    bench('--site', site, 'install-app', 'erpnext')
    installed = json.loads(bench('--site', site, 'list-apps', '--format', 'json', capture=True))
if 'erpnext' not in installed.get(site, []):
    raise SystemExit('ERPNext was not confirmed as installed; startup remains blocked.')

bench('--site', site, 'set-config', 'host_name', os.environ['FRAPPE_PUBLIC_URL'])
bench('--site', site, 'enable-scheduler')
bench('use', site)
# Only a fully installed, reachable site releases the service roles.
ready = {'site': site, 'imageVersion': 'v16.62.0', 'erpnextInstalled': True}
temporary = marker.with_suffix('.tmp')
temporary.write_text(json.dumps(ready) + '\n', encoding='utf-8')
os.replace(temporary, marker)
print('ERPNext bootstrap completed. Login name: Administrator. Read the generated password in Insula.', flush=True)
lock.close()
