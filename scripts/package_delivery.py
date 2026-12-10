#!/usr/bin/env python3
"""Package the complete validated catalog and update its existing static site.

Original code: MIT. Run after build_admin_artifacts.py and validate_catalog.py.
"""
import argparse
import hashlib
import json
import re
import shutil
import zipfile
from collections import Counter
from pathlib import Path

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--site',type=Path,required=True)
args=parser.parse_args()
root=Path(__file__).resolve().parents[1]
out=args.output.resolve();site=args.site.resolve()

def read(name):return json.loads((root/name).read_text())
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

registry=read('admin-registry.json');index=read('catalog.json')
validation=read('pruefbericht.json');mcp=read('integrations/mcp-catalog.json')
images=read('image-lock.json');overlap=read('baseline-overlap.json')
rows=registry['entries'];by_id={r['id']:r for r in rows}
native=[r for r in rows if r.get('nativeCode')]
published=index['entries'];count=len(published);native_count=len(native)
existing={r['oursCode'] for r in overlap['entries'] if r['classification']!='new'}
held=[r for r in native if not r['approvalEligible']]
connectors=len(mcp['connectors'])
fragments=len(list((root/'integrations/hermes-connectors').glob('*.yaml')))
assert len(rows)==len(by_id)
assert count==registry['counts']['defaultImportCount']
assert set(published)=={r['nativeCode'] for r in native if r['defaultIncluded']}
assert validation['status']=='passed'
assert validation['counts']['indexed']==count
assert validation['counts']['manifests']==native_count
assert validation['counts']['errors']==validation['counts']['warnings']==0
assert not (set(published)&existing)
assert 'kiunit-crawl4ai' not in published
image_refs=set()
for row in native:
    code=row['nativeCode']
    for filename,field in [('manifest.json','manifestSha256'),('metadata.json','metadataSha256')]:
        assert sha(root/code/filename)==row[field],(code,filename,'stale registry')
    for component in read(code+'/manifest.json')['components']:
        ref=component['image'];image_refs.add(ref)
        assert '@sha256:' in ref and ref in images,(code,ref,'missing OCI evidence')
for code in published:assert by_id[code]['approvalEligible'] is True
kinds=Counter(by_id[code]['entryKind'] for code in published)

# Keep the human-facing overview in step with the actual import index.
p=root/'README.md';text=p.read_text()
text=re.sub(r'\*\*\d+ zusätzliche Anwendungen und Module\*\*',f'**{count} zusätzliche Anwendungen und Module**',text)
text=re.sub(r'\*\*\d+ Anwendungen\*\* sind insgesamt.*?One-Click-Installern\.',
    f'**{len(rows)} Projekte und Module** sind insgesamt in der ergänzenden Projektübersicht erfasst. '
    'Einträge ohne native Insula-Vorlage sind dort ausdrücklich als Recherchebestand gekennzeichnet und stehen nicht im Importindex.',text)
text=re.sub(r'\*\*\d+ MCP-/API-Einträge und \d+ Hermes-Konfigurationsfragmente\*\*',
    f'**{connectors} MCP-/API-Einträge und {fragments} Hermes-Konfigurationsfragmente**',text)
text=re.sub(r'alle \d+ technischen Vorlagen',f'alle {native_count} technischen Vorlagen',text)
text=re.sub(r'optionale \d+er-Übersicht','optionale Projektübersicht',text)
text=text.replace('Fremde Compose-Rezepte sind Integrationsquellen und keine automatisch konvertierten Insula-Installer.',
    'Übernommene Compose-Rezepte sind als Quellen gekennzeichnet. Die daraus abgeleiteten nativen Manifeste enthalten '
    'die Insula-spezifische Variablenauflösung, Komponenten und geprüfte Image-Digests; ihre Herkunft und Vorlagenlizenz stehen in metadata.json.')
p.write_text(text)
p=root/'IMPORT_ANLEITUNG.md';text=p.read_text()
text=re.sub(r'\*\*\d+ zusätzliche Apps und Module\*\*',f'**{count} zusätzliche Apps und Module**',text)
text=text.replace('Diese Hosting-Adresse muss ohne ChatGPT-Anmeldung für den Insula-Server erreichbar sein. Eine noch private Freigabe ist kein funktionierender Serverimport. Der bestätigte Hostingstatus wird bei der Übergabe genannt.',
    'Der Katalog ist öffentlich erreichbar. Wenn diese Quelle bereits eingetragen ist, genügt eine erneute Synchronisierung desselben Repositorys. Die URL bleibt unverändert.')
p.write_text(text)

kind_labels={'application':'Webanwendungen und Fachprogramme','desktop-application':'Browserdesktops',
             'infrastructure-module':'Infrastruktur- und API-Module','mcp-connector':'Direkt bereitstellbare MCP-Konnektoren'}
lines=['# Lieferumfang und Prüfnachweis','','Stand: 4. Dezember 2026.','',
    f'**{count} zusätzliche Anwendungen und Module im fertigen Standardindex; ein Import über die unveränderte öffentliche URL.**','',
    'https://insula-unternehmens-katalog.augustinuswe-0114.chatgpt.site','',
    '| Bestandteil | Umfang |','|---|---:|',
    f'| Zusätzliche Einträge im Standardimport | {count} |']
for kind,n in sorted(kinds.items()):lines.append(f'| Davon: {kind_labels.get(kind,kind)} | {n} |')
lines += [f'| Optionale Varianten bereits vorhandener Community-Apps | {len(existing)} |',
    f'| Technische Vorlagen außerhalb der Freigabe | {len(held)} |',
    f'| Native Vorlagen insgesamt | {native_count} |',
    f'| Projekte und Module in der ergänzenden Übersicht | {len(rows)} |',
    f'| MCP-/API-Einträge in der Integrationsübersicht | {connectors} |',
    f'| Hermes-Konfigurationsfragmente | {fragments} |',
    f'| Beigelegte Compose-Quellen anderer Plattformen | {registry["counts"]["bundledComposeReferences"]} |','',
    'Datenbanken, Cache, Worker und Einrichtungsjobs innerhalb eines App-Stacks werden nicht als zusätzliche Anwendungen gezählt. '
    'MCP-Konnektoren und Infrastrukturmodule sind ausdrücklich gekennzeichnet. Die größere Projektübersicht enthält zusätzlich '
    'Recherchekandidaten ohne native Vorlage; diese werden nicht als fertige Importe ausgegeben.','',
    '## Nachgewiesene Prüfungen','',
    f'- {native_count} native Manifeste gegen das originale Insula-Schema geprüft.',
    f'- {validation["counts"]["nativeCases"]} Aufrufe des originalen Renderers mit simulierten Kubernetes-Schreibgrenzen: bestanden.',
    '- 0 Fehler und 0 Warnungen im abschließenden Bericht; Informationshinweise bleiben sichtbar.',
    f'- {len(image_refs)} unterschiedliche Image-Referenzen der nativen Vorlagen sind durch Registry-Nachweise belegt und auf Digests festgelegt.',
    '- Variablenauflösung, geheime Werte, Komponentenverbindungen, persistente Volumes und Entrypoint-Erhaltung sind im Validierungs- und Konvertierungsverfahren berücksichtigt.',
    '- Eigene Kiwix-Brücke, OpenAPI-MCP-Adapter und ausgewählte Einrichtungs-/Authentifizierungsverträge besitzen gezielte lokale Prüfungen; Nachweise liegen unter integrations/ und evidence/.',
    f'- Abgleich mit den tatsächlich indexierten Official- und Community-Katalogen: {len(existing)} vorhandene App-Identitäten bleiben als optionale Varianten außerhalb des Standardimports.','',
    '**Nicht ausgeführt:** vollständige Containerstarts, echte Kubernetes-Schreibvorgänge, Produktivmigrationen, '
    'Live-Anmeldungen oder Ende-zu-Ende-Aufrufe auf einer Insula-Kundeninstallation. '
    'Die Prüfung belegt importierbare Vorlagen und nachvollziehbare Konfiguration, keine garantierte Laufzeit aller Anwendungen.','',
    '## Einmaliger Import und notwendige Angaben','',
    'Der Standardindex benötigt keinen Generator, keinen Auswahlvorgang und keine Abnahme-Checkbox. '
    'Die bestehende Repository-URL erneut synchronisieren oder einmal unter Applications → Repositories hinzufügen. '
    'Insula aktiviert frisch importierte Angebote unmittelbar; im Admin-Katalog lassen sich Angebote danach ausblenden. '
    'Der Katalogimport ersetzt nicht die anschließende Bereitstellung einer Anwendung.','',
    'Domain, Dienstzugang, Firmenstammdaten oder Modellserver bleiben anwendungsspezifische Angaben. '
    'Kiwix benötigt ZIM-Dateien; Browserdesktops stellen je Instanz eine gemeinsame Sitzung bereit. '
    'Die native Insula-Struktur unterstützt nicht jede optionale Hardware-/GPU-/Shared-Memory-Einstellung eines Docker-Rezepts. '
    'Die betreffende App-Anleitung nennt diese Grenzen.','',
    'Zimit liegt zusätzlich als Website-zu-ZIM-Jobprofil bei. Die gesamte Website-zu-Kiwix-zu-Hermes-Kette ist nicht als automatisch verbundener Gesamtauftrag ausgeliefert. '
    'MCP-Ziele und deren Zugangsdaten müssen bewusst zugeordnet werden.','',
    '## Anwendungen und Module des Standardimports','',
    '| Anwendung/Modul | Bereich | Art | Anleitung |','|---|---|---|---|']
for code in sorted(published,key=lambda x:by_id[x]['name'].casefold()):
    row=by_id[code]
    lines.append(f'| {row["name"]} | {row["category"]} | {kind_labels.get(row["entryKind"],row["entryKind"])} | [{code}]({code}/README.md) |')
lines += ['','## Quellen und Lizenzzuordnung','',
    'Versionen und Quellen stehen im Originalbericht pruefbericht.json, im Image-Lockfile, in baseline-overlap.json, '
    'den App-Metadaten und den Lizenzdateien unter third_party/. Eigener Originalcode: MIT. '
    'Dokploy-basierte Vorlagen: MIT. Runtipi-basierte Vorlagen: GPL-3.0. '
    'Abgeleitete Awesome-Selfhosted-Metadaten: CC-BY-SA-3.0. '
    'Anwendungen und Inhalte behalten ihre jeweils dokumentierten Lizenzen. Open WebUI ist die ausdrücklich akzeptierte Ausnahme.','']
(root/'LIEFERUMFANG.md').write_text('\n'.join(lines))

def included(path):
    rel=path.relative_to(root)
    return path.is_file() and not path.is_symlink() and not any(x in {'__pycache__','.git','.venv','node_modules'} for x in rel.parts) and path.suffix not in {'.pyc','.pyo'}

files=sorted(p for p in root.rglob('*') if included(p) and p.name!='SHA256SUMS')
(root/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(root).as_posix()+'\n' for p in files))
files.append(root/'SHA256SUMS')
out.mkdir(parents=True,exist_ok=True)
zip_path=out/'KI_Unit_Insula_Erweiterungskatalog.zip'
with zipfile.ZipFile(zip_path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
    for p in sorted(files):archive.write(p,'ki-unit-insula-katalog/'+p.relative_to(root).as_posix())
with zipfile.ZipFile(zip_path) as archive:
    assert archive.testzip() is None
    assert json.loads(archive.read('ki-unit-insula-katalog/catalog.json'))['entries']==published
for name in ['ADMIN_KATALOG.html','APP_KATALOG.csv','IMPORT_ANLEITUNG.md','LIEFERUMFANG.md','MCP_ANBINDUNGEN.md']:
    shutil.copy2(root/name,out/name)
assert (site/'index.html').is_file(),'Existing landing page is required; do not create a different site.'
for p in files:
    target=site/p.relative_to(root);target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
shutil.copy2(zip_path,site/zip_path.name)
summary={'generatedAt':'2026-12-04','apps':[{'code':code,'name':by_id[code]['name'],
    'category':by_id[code]['category'],'kind':by_id[code]['entryKind'],
    'readmeUrl':code+'/README.md','manifestUrl':code+'/manifest.json'} for code in published],
    'counts':{'mcpConnectors':connectors,'hermesFragments':fragments,'newNativeEntries':count,
              'inventory':len(rows),'nativeTemplates':native_count,'entryKinds':dict(kinds)},
    'zipUrl':zip_path.name,'runtimeTested':False}
(site/'catalog-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'zip':str(zip_path),'bytes':zip_path.stat().st_size,'files':len(files),
    'sha256':sha(zip_path),'defaultEntries':count,'nativeTotal':native_count,
    'imageReferences':len(image_refs),'entryKinds':dict(kinds)},ensure_ascii=False))
