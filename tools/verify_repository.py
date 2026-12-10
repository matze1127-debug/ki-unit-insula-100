#!/usr/bin/env python3
import json,sys,pathlib,collections
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.')
index=json.loads((root/'catalog.json').read_text(encoding='utf-8'))
apps=json.loads((root/'apps.json').read_text(encoding='utf-8'))['apps']
entries=index['entries']
assert len(entries)==100 and len(set(entries))==100,'Expected 100 unique index entries'
assert [a['id'] for a in apps]==entries,'apps.json order or IDs mismatch'
assert (root/'index.html').is_file() and (root/'assets/style.css').is_file() and (root/'assets/app.js').is_file()
built=[]
for slug in entries:
    path=root/slug/'manifest.json'
    assert path.is_file(),f'Missing manifest {slug}'
    m=json.loads(path.read_text(encoding='utf-8'))
    assert m.get('code')==slug,f'Manifest code mismatch: {slug}'
    assert m.get('type') in ('application','service'),f'Unexpected type: {slug}'
    images=[c.get('image','') for c in m.get('components',[])]
    assert images,f'No component images {slug}'
    if any('REPLACE_OWNER' in x or 'BUILD_REQUIRED' in x for x in images):built.append(slug)
assert len(built)==7,f'Image build blockers changed: {len(built)} {built}'
assert (root/'kiunit-nextcloud/manifest.json').exists()
assert (root/'kiunit-n8n/manifest.json').exists()
assert (root/'kiunit-jitsi-meet/manifest.json').exists()
assert (root/'kiunit-moodle/manifest.json').exists()
assert 'kiunit-libretranslate' not in entries
print(f'VALID: {len(entries)} native Insula manifests; {len(built)} images need building; 0 live installation tests')
