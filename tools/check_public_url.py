#!/usr/bin/env python3
"""Post-deploy smoke check; no live Insula installation is performed."""
import urllib.request,json,sys,urllib.parse
base=sys.argv[1].rstrip('/')+'/' if len(sys.argv)>1 else ''
if not base.startswith('https://'):sys.exit('Usage: python tools/check_public_url.py https://your-public-site.example/')
def get(path):
    url=urllib.parse.urljoin(base,path)
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'KI-Unit-check/1.0'}),timeout=15) as res:
        if res.status!=200:raise Exception(f'HTTP {res.status}: {url}')
        return res.read()
index=json.loads(get('catalog.json'))
assert len(index['entries'])==len(set(index['entries']))==100
for slug in index['entries']:
    m=json.loads(get(slug+'/manifest.json'))
    assert m['code']==slug,slug
get('index.html');get('apps.json');get('assets/app.js');get('assets/style.css')
print('PASS: 100/100 native Manifest HTTP paths and website files are accessible. Insula import and One-Click start NOT tested.')
