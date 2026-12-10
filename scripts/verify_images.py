#!/usr/bin/env python3
"""Resolve public OCI image references without pulling or executing images.

This verifies availability and records the image configuration; it is not a
deployment test. No registry passwords or access tokens are written to disk.
"""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
from pathlib import Path
import re
import urllib.error
import urllib.parse
import urllib.request

ACCEPT = ', '.join([
    'application/vnd.oci.image.index.v1+json',
    'application/vnd.docker.distribution.manifest.list.v2+json',
    'application/vnd.oci.image.manifest.v1+json',
    'application/vnd.docker.distribution.manifest.v2+json',
])

def split_ref(ref):
    tag = 'latest'
    if '@' in ref:
        ref, tag = ref.split('@', 1)
        if ':' in ref.rsplit('/', 1)[-1]:
            ref = ref.rsplit(':', 1)[0]
    elif ':' in ref.rsplit('/', 1)[-1]:
        ref, tag = ref.rsplit(':', 1)
    chunks = ref.split('/')
    if len(chunks) == 1:
        return 'registry-1.docker.io', 'library/' + ref, tag
    if '.' in chunks[0] or ':' in chunks[0] or chunks[0] == 'localhost':
        host, path = chunks[0], '/'.join(chunks[1:])
        return ('registry-1.docker.io' if host in ('docker.io', 'index.docker.io') else host), path, tag
    return 'registry-1.docker.io', ref, tag

def resolve(ref):
    host, name, reference = split_ref(ref)
    # LSCR is a mirror of the LinuxServer GHCR namespace.
    if host == 'lscr.io':
        host = 'ghcr.io'
    headers = {'Accept': ACCEPT, 'User-Agent': 'KI-Unit-Catalog-Verification/1.0'}
    token = None

    def request(url):
        nonlocal token
        h = dict(headers)
        if token:
            h['Authorization'] = 'Bearer ' + token
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30)
        except urllib.error.HTTPError as e:
            challenge = e.headers.get('WWW-Authenticate', '')
            if e.code != 401 or not challenge.lower().startswith('bearer '):
                raise
            auth = dict(re.findall(r'(\w+)="([^"]*)"', challenge))
            params = {k: v for k, v in auth.items() if k != 'realm'}
            params.setdefault('scope', f'repository:{name}:pull')
            auth_url = auth['realm'] + ('&' if '?' in auth['realm'] else '?') + urllib.parse.urlencode(params)
            with urllib.request.urlopen(urllib.request.Request(auth_url, headers={'User-Agent': headers['User-Agent']}), timeout=30) as reply:
                payload = json.load(reply)
                token = payload.get('token') or payload.get('access_token')
            h['Authorization'] = 'Bearer ' + token
            return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30)

    base = f'https://{host}/v2/{name}'
    with request(base + '/manifests/' + reference) as response:
        raw = response.read()
        digest = response.headers.get('Docker-Content-Digest') or 'sha256:' + hashlib.sha256(raw).hexdigest()
        manifest = json.loads(raw)
    architectures = []
    if 'manifests' in manifest:
        for item in manifest['manifests']:
            platform = item.get('platform', {})
            if platform.get('os') == 'linux' and platform.get('architecture') not in ('unknown', None):
                architectures.append(platform['architecture'])
        chosen = next((i for i in manifest['manifests'] if i.get('platform', {}).get('architecture') == 'amd64'), None)
        if chosen is None:
            chosen = next((i for i in manifest['manifests'] if i.get('platform', {}).get('os') == 'linux'), None)
        if chosen is None:
            raise ValueError('No Linux platform in image index')
        with request(base + '/manifests/' + chosen['digest']) as response:
            manifest = json.load(response)
    with request(base + '/blobs/' + manifest['config']['digest']) as response:
        image_config = json.load(response)
    config = image_config.get('config') or {}
    if not architectures:
        architectures = [image_config.get('architecture', 'unknown')]
    unpinned = ref.split('@', 1)[0]
    return {
        'reference': ref,
        'pinned': unpinned + '@' + digest,
        'digest': digest,
        'architectures': sorted(set(architectures)),
        'checkedAt': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'method': 'OCI registry manifest and image config, no execution',
        'config': {k: config.get(k) for k in ('Entrypoint', 'Cmd', 'User', 'WorkingDir', 'ExposedPorts', 'Volumes', 'Labels')},
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--output', type=Path)
    parser.add_argument('--pin', action='store_true', help='Replace verified references in native manifests with immutable digest pins')
    parser.add_argument('--workers', type=int, default=8)
    parser.add_argument('--images', nargs='*')
    args = parser.parse_args()
    manifests = list(args.root.glob('kiunit-*/manifest.json'))
    if args.images:
        refs = set(args.images)
    else:
        refs = {c['image'] for p in manifests for c in json.loads(p.read_text())['components']}
    output = args.output or args.root / 'image-lock.json'
    previous = json.loads(output.read_text()) if output.exists() else {}
    results = dict(previous)
    verified_pins={v.get('pinned'):v for v in previous.values() if 'digest' in v}
    for ref in refs:
        if ref not in results and ref in verified_pins:
            results[ref]=verified_pins[ref]
    todo = [r for r in sorted(refs) if r not in results or 'error' in results[r]]
    def work(ref):
        try:
            return ref, resolve(ref)
        except Exception as exc:
            return ref, {'reference': ref, 'error': str(exc), 'method': 'OCI registry request failed'}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as executor:
        for ref, result in executor.map(work, todo):
            results[ref] = result
            print(('OK ' if 'digest' in result else 'ERROR ') + ref, flush=True)
            output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    if args.pin:
        for p in manifests:
            m = json.loads(p.read_text())
            for c in m['components']:
                if 'pinned' in results.get(c['image'], {}):
                    c['image'] = results[c['image']]['pinned']
            p.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n')
    failures = sum('error' in results.get(r, {}) for r in refs)
    print(json.dumps({'requested': len(refs), 'failed': failures, 'output': str(output)}))
    raise SystemExit(1 if failures else 0)

if __name__ == '__main__':
    main()
