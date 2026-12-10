#!/usr/bin/env python3
"""Rebuild the original KI Unit manifests (not the imported third-party recipes)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = '2026.12.4'

def comp(name, image, port=None, mounts=(), public=False, command=None, database=None):
    c = dict(name=name, type='deployment', image=image,
             ports=[] if port is None else [dict(port=port, protocol='TCP', ingress=public)],
             volumes=list(mounts))
    if command: c['command'] = command
    if database: c['database'] = database
    return c

def param(key, label=None, default=None, secret=False, required=False, description=''):
    p = dict(key=key, label=label or key, type='secret' if secret else 'string', required=required)
    if default is not None: p['default'] = default
    if description: p['description'] = description
    return p

def url(key):
    return param(key, 'Öffentliche HTTPS-Adresse', required=True,
                 description='Vollständige HTTPS-URL der Website, die dieser Installation in Insula zugeordnet wird.')

def pg(name):
    return comp('database','postgres:16-alpine',5432,['database'],database='postgresql'), {
        'POSTGRES_DB':name,'POSTGRES_USER':name,'PGDATA':'/var/lib/postgresql/data/pgdata'}, ['POSTGRES_PASSWORD']

def maria(name):
    return comp('database','mariadb:11.4',3306,['database'],database='mariadb'), {
        'MARIADB_DATABASE':name,'MARIADB_USER':name}, ['MARIADB_PASSWORD','MARIADB_ROOT_PASSWORD']

def app(slug,name,description,image,port,mounts=None, *,
        components=None,fixed=None,generated=None,parameters=None,license='MIT',
        source='',docs='',category='productivity',cpu='1',memory='1Gi',storage='5Gi',
        notes=None,steps=None,mcp=None,command=None,public=True):
    mounts=mounts or {}; fixed=dict(fixed or {}); generated=list(generated or []);parameters=parameters or []
    if components is None:
        components=[comp('app',image,port,mounts,public,command)]
    for p in parameters:
        if 'default' in p: fixed[p['key']]=str(p['default'])
    m=dict(name=name,code='kiunit-'+slug,type='application',version=VERSION,
           versionLockMode='strict',description=description[:500],url=source,documentation=docs or source,
           category=category,tenancy=['single-tenant'],components=components,
           networking={'ingress_ports':[dict(port=443,protocol='TCP',tls=True)] if public else [],
                       'host_ports':[],'websocket':True,
                       'notes':'TLS und Website-Zuordnung erfolgen durch Insula. Eine Installation je Kunde.'},
           volumes=[dict(local_path=k,container_path=v) for k,v in mounts.items()],
           resources={'minimum':dict(cpu='0.5',memory='512Mi',storage=storage),
                      'recommended':dict(cpu=cpu,memory=memory,storage=storage)},
           health_check={'initial_delay_seconds':60,'period_seconds':30,'port':port},
           parameters=parameters,tags=['kiunit','open-source',category],
           env_vars={'fixed':fixed,'generated':generated,'configurable':[p['key'] for p in parameters]})
    if not public:
        m.update(type='service',runtime='go',has_dockerfile=False,min_plan='starter',deployment_strategy='deployment',provides={})
    # Each component receives a proportional share of the selected stack budget.
    # Database and cache floors prevent an equal split starving the primary app.
    if len(components)>1:
        for c in components:
            c['resourceShare']={'weight':4 if c['name']=='app' else 1,'minCpu':'0.05','minMemory':'64Mi'}
    d=ROOT/m['code'];d.mkdir(parents=True,exist_ok=True)
    lock_path=ROOT/'image-lock.json'
    if lock_path.exists():
        lock=json.loads(lock_path.read_text())
        for c in m['components']:
            if c['image'] in lock and 'pinned' in lock[c['image']]:
                c['image']=lock[c['image']]['pinned']
    (d/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
    md=dict(license=license,sourceUrls=[u for u in (source,docs) if u],notes=notes or [],setupSteps=steps or [],
            mcp=mcp or {'status':'none','description':'Kein geprüfter MCP-Server in diesem Paket.','sourceUrls':[]},
            verifiedImages=[],provenance='Originales KI-Unit-Rezept; keine Laufzeitabnahme in einem Cluster.',
            readiness='native-template',oneClickScope='Stack-Bereitstellung nach Admin-Konfiguration; App-Ersteinrichtung siehe README.')
    (d/'metadata.json').write_text(json.dumps(md,ensure_ascii=False,indent=2)+'\n')
    lines=[f'# {name}','',description,'','## Bereitstellung','',
           'Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.',
           '',f'- App-Lizenz: {license}.',f'- Empfohlener Startwert: {cpu} CPU, {memory} RAM, {storage} Speicher. Das ist eine Planungsvorgabe, kein Lasttest.',
           '- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.']
    if generated:
        lines += ['- Insula erzeugt und speichert diese Zugangswerte pro Installation: '+', '.join('`'+x+'`' for x in generated)+'.']
    lines+=['','## Ersteinrichtung','']+['- '+x for x in (steps or ['Einrichtungsdialog der App beim ersten Öffnen abschließen.'])]
    lines+=['','## MCP','',md['mcp']['description']]
    if notes: lines+=['','## Hinweise','']+['- '+x for x in notes]
    lines+=['','## Quellen','']+['- '+u for u in md['sourceUrls']+md['mcp'].get('sourceUrls',[])]
    (d/'README.md').write_text('\n'.join(lines)+'\n')

def api(desc,source):
    return {'status':'api-adapter','description':desc,'sourceUrls':[source]}

def main():
    db,e,g=pg('paperless')
    e.update(PAPERLESS_DBHOST='{{SERVICE:database}}',PAPERLESS_DBNAME='paperless',PAPERLESS_DBUSER='paperless',
             PAPERLESS_DBPASS='{{ENV:POSTGRES_PASSWORD}}',PAPERLESS_REDIS='redis://{{SERVICE:broker}}:6379',
             PAPERLESS_OCR_LANGUAGE='deu+eng',PAPERLESS_OCR_LANGUAGES='deu',PAPERLESS_TIME_ZONE='Europe/Berlin',
             PAPERLESS_CONSUMER_POLLING='30')
    vols={'data':'/usr/src/paperless/data','media':'/usr/src/paperless/media','consume':'/usr/src/paperless/consume',
          'export':'/usr/src/paperless/export','database':'/var/lib/postgresql/data','broker':'/data'}
    app('paperless','Paperless-ngx','Dokumentenarchiv mit OCR, Volltextsuche, Tags, Korrespondenten und automatischem Posteingang.',None,8000,vols,
        components=[comp('app','ghcr.io/paperless-ngx/paperless-ngx:latest',8000,['data','media','consume','export'],True),db,
                    comp('broker','valkey/valkey:8.1-alpine',6379,['broker'])],
        fixed=e,generated=g+['PAPERLESS_SECRET_KEY','PAPERLESS_ADMIN_PASSWORD'],parameters=[url('PAPERLESS_URL'),param('PAPERLESS_ADMIN_USER','Administrator','admin')],
        license='GPL-3.0',source='https://github.com/paperless-ngx/paperless-ngx',docs='https://docs.paperless-ngx.com/configuration/',cpu='2',memory='4Gi',storage='30Gi',
        steps=['Mit PAPERLESS_ADMIN_USER und dem generierten PAPERLESS_ADMIN_PASSWORD anmelden.','Für Hermes einen eigenen App-Benutzer und API-Token mit den benötigten Dokumentrechten anlegen.'],
        mcp=api('API-Anbindung mit Token pro Kunde; passender MCP-Anschluss im Integrationsverzeichnis.','https://docs.paperless-ngx.com/api/'))

    db,e,g=pg('nextcloud'); e.update(POSTGRES_HOST='{{SERVICE:database}}',OVERWRITEPROTOCOL='https',
        REDIS_HOST='{{SERVICE:cache}}',REDIS_HOST_PORT='6379')
    vols={'files':'/var/www/html','database':'/var/lib/postgresql/data','cache':'/data'}
    app('nextcloud','Nextcloud','Dateien, Freigaben, Kalender, Kontakte und die Integrationsbasis für Office im Browser.',None,80,vols,
        components=[comp('app','nextcloud:stable-apache',80,['files'],True),db,
          comp('cron','nextcloud:stable-apache',None,['files'],command=['/cron.sh']),
          comp('cache','valkey/valkey:8.1-alpine',6379,['cache'])],fixed=e,generated=g+['NEXTCLOUD_ADMIN_PASSWORD'],
        parameters=[param('NEXTCLOUD_TRUSTED_DOMAINS','Domain ohne https://',required=True),param('NEXTCLOUD_ADMIN_USER','Administrator','admin')],
        license='AGPL-3.0',source='https://github.com/nextcloud/server',docs='https://github.com/nextcloud/docker',cpu='2',memory='4Gi',storage='50Gi',
        steps=['Mit dem generierten Adminzugang anmelden.','Für ONLYOFFICE die freie Nextcloud-Connector-App installieren und Document-Server-URL plus JWT-Schlüssel eintragen.'],
        mcp={'status':'community-server','description':'Nextcloud-MCP kann Dateien, Kalender, Kontakte und Notizen anbinden. Einrichtung und App-Passwort je Kunde erforderlich.','sourceUrls':['https://github.com/cbcoutinho/nextcloud-mcp-server']})

    db,e,g=maria('bookstack');e.update(DB_HOST='{{SERVICE:database}}',DB_DATABASE='bookstack',DB_USERNAME='bookstack',DB_PASSWORD='{{ENV:MARIADB_PASSWORD}}',PUID='1000',PGID='1000',TZ='Europe/Berlin')
    app('bookstack','BookStack','Strukturiertes Firmenhandbuch und Wissensdatenbank mit Büchern, Kapiteln und Seiten.',None,80,
        {'config':'/config','database':'/var/lib/mysql'},components=[comp('app','lscr.io/linuxserver/bookstack:latest',80,['config'],True),db],fixed=e,
        generated=g+['APP_KEY'],parameters=[url('APP_URL')],license='MIT',source='https://www.bookstackapp.com/',docs='https://docs.linuxserver.io/images/docker-bookstack/',cpu='1',memory='2Gi',storage='10Gi',
        steps=['Vor einer Weitergabe an Nutzer den App-Administrator einrichten; beim offiziellen Image lautet der Erstzugang admin@admin.com / password.','Diesen Erstzugang sofort ändern und pro Kunde eigene Benutzer anlegen.'],
        mcp=api('BookStack REST-API; Token-ID und Token-Secret eines berechtigten Benutzers verwenden.','https://www.bookstackapp.com/docs/admin/hacking-bookstack/'))

    db,e,g=pg('wiki');e.update(DB_TYPE='postgres',DB_HOST='{{SERVICE:database}}',DB_PORT='5432',DB_USER='wiki',DB_NAME='wiki',DB_PASS='{{ENV:POSTGRES_PASSWORD}}')
    app('wikijs','Wiki.js','Mehrsprachiges Unternehmenswiki und technische Dokumentation.',None,3000,{'database':'/var/lib/postgresql/data'},
        components=[comp('app','ghcr.io/requarks/wiki:2',3000,[],True),db],fixed=e,generated=g,license='AGPL-3.0',source='https://github.com/requarks/wiki',docs='https://docs.requarks.io/install/docker',memory='2Gi',storage='10Gi',
        mcp=api('GraphQL-API; kein automatisch erzeugter OpenAPI-MCP-Server.','https://docs.requarks.io/dev/api'))

    app('vaultwarden','Vaultwarden','Passwort- und Geheimnisverwaltung mit kompatiblen Bitwarden-Clients.','vaultwarden/server:latest',80,{'data':'/data'},
        fixed={'SIGNUPS_ALLOWED':'false','INVITATIONS_ALLOWED':'true','WEBSOCKET_ENABLED':'true'},generated=['ADMIN_TOKEN'],parameters=[url('DOMAIN')],
        license='AGPL-3.0',source='https://github.com/dani-garcia/vaultwarden',docs='https://github.com/dani-garcia/vaultwarden/wiki',category='security',
        steps=['/admin mit dem generierten ADMIN_TOKEN öffnen.','Benutzer gezielt einladen; öffentliche Registrierung bleibt aus. SMTP für E-Mail-Einladungen konfigurieren.'],
        mcp={'status':'none','description':'Kein pauschaler Passwortzugriff für Hermes vorkonfiguriert. Geheimnisse gezielt über App-Zugangswerte bereitstellen.','sourceUrls':[]})

    app('uptime-kuma','Uptime Kuma','Verfügbarkeitsmonitoring, Benachrichtigungen und Statusseiten.','louislam/uptime-kuma:2',3001,{'data':'/app/data'},
        source='https://github.com/louislam/uptime-kuma',docs='https://github.com/louislam/uptime-kuma/wiki',category='monitoring',
        notes=['Bei der Erstöffnung das lokale Administratorkonto anlegen.','HTTP- und TCP-Monitore brauchen keine Hostprivilegien.'])

    app('bentopdf','BentoPDF','PDFs zusammenführen, trennen, komprimieren und bearbeiten; Verarbeitung überwiegend im Browser.','ghcr.io/alam00000/bentopdf-simple:latest',8080,
        source='https://github.com/alam00000/bentopdf',docs='https://bentopdf.com/docs/self-hosting/',license='AGPL-3.0',cpu='0.5',memory='512Mi',storage='1Gi',
        steps=['Website öffnen und Dateien im Browser bearbeiten.'],mcp={'status':'file-workflow','description':'Kein belegter nativer MCP-Server. Für Dokumentinhalt MarkItDown nutzen; die PDF-Browserwerkzeuge bleiben eine eigene Oberfläche.','sourceUrls':['https://github.com/microsoft/markitdown']})

    app('docuseal','DocuSeal Community','Formulare und elektronische Unterschriften mit lokalem Dokumentenspeicher.','docuseal/docuseal:latest',3000,{'data':'/data'},
        generated=['SECRET_KEY_BASE'],license='AGPL-3.0',source='https://github.com/docusealco/docuseal',docs='https://www.docuseal.com/docs',memory='2Gi',storage='10Gi',
        mcp=api('DocuSeal API: Vorlagen und Einreichungen; API-Schlüssel und Edition/Funktionsumfang prüfen.','https://www.docuseal.com/docs/api'))

    db,e,g=pg('metabase');e.update(MB_DB_TYPE='postgres',MB_DB_DBNAME='metabase',MB_DB_PORT='5432',MB_DB_USER='metabase',MB_DB_PASS='{{ENV:POSTGRES_PASSWORD}}',MB_DB_HOST='{{SERVICE:database}}')
    app('metabase','Metabase Open Source','Berichte, Kennzahlen, Abfragen und Dashboards für Unternehmensdaten.',None,3000,{'database':'/var/lib/postgresql/data'},
        components=[comp('app','metabase/metabase:latest',3000,[],True),db],fixed=e,generated=g,license='AGPL-3.0',source='https://github.com/metabase/metabase',docs='https://www.metabase.com/docs/latest/installation-and-operation/running-metabase-on-docker',cpu='2',memory='4Gi',storage='10Gi',
        mcp=api('API-Adapter mit eingeschränktem Servicekonto; Geschäftsdaten nur über berechtigte Fragen/Datenbanken freigeben.','https://www.metabase.com/docs/latest/api'))

    app('vikunja','Vikunja','Aufgaben, Projekte, Listen und Kanban für Teams.','vikunja/vikunja:latest',3456,
        {'files':'/app/vikunja/files','database':'/db'},fixed={'VIKUNJA_DATABASE_TYPE':'sqlite','VIKUNJA_DATABASE_PATH':'/db/vikunja.db'},
        generated=['VIKUNJA_SERVICE_JWTSECRET'],parameters=[url('VIKUNJA_SERVICE_PUBLICURL')],license='AGPL-3.0',source='https://github.com/go-vikunja/vikunja',docs='https://vikunja.io/docs/',
        mcp=api('REST-API mit App-Token; API-Schema unter /api/v1/docs.json der eigenen Instanz prüfen.','https://vikunja.io/docs/api-documentation/'))

    db,e,g=maria('wordpress');e.update(WORDPRESS_DB_HOST='{{SERVICE:database}}:3306',WORDPRESS_DB_NAME='wordpress',WORDPRESS_DB_USER='wordpress',WORDPRESS_DB_PASSWORD='{{ENV:MARIADB_PASSWORD}}')
    app('wordpress','WordPress','Firmenwebseiten, Blogs und ein erweiterbares Content-Management-System.',None,80,
        {'files':'/var/www/html','database':'/var/lib/mysql'},components=[comp('app','wordpress:latest',80,['files'],True),db],fixed=e,generated=g,
        license='GPL-2.0',source='https://github.com/WordPress/WordPress',docs='https://hub.docker.com/_/wordpress',category='cms',memory='2Gi',storage='10Gi',
        mcp={'status':'official-server','description':'Offizieller WordPress MCP Adapter als zusätzliches Plugin; nur freigegebene Abilities bereitstellen.','sourceUrls':['https://github.com/WordPress/mcp-adapter']})

    db,e,g=maria('espocrm');e.update(ESPOCRM_DATABASE_HOST='{{SERVICE:database}}',ESPOCRM_DATABASE_NAME='espocrm',ESPOCRM_DATABASE_USER='espocrm',ESPOCRM_DATABASE_PASSWORD='{{ENV:MARIADB_PASSWORD}}',ESPOCRM_LANGUAGE='de_DE',ESPOCRM_TIME_ZONE='Europe/Berlin')
    vols={'data':'/var/www/html/data','custom':'/var/www/html/custom','client':'/var/www/html/client/custom','database':'/var/lib/mysql'}
    app('espocrm','EspoCRM','Kunden, Kontakte, Vertriebschancen und Aufgaben für Vertrieb und Service.',None,80,vols,
        components=[comp('app','espocrm:latest',80,['data','custom','client'],True),comp('daemon','espocrm:latest',None,['data','custom','client'],command=['docker-daemon.sh']),db],fixed=e,
        generated=g+['ESPOCRM_ADMIN_PASSWORD'],parameters=[url('ESPOCRM_SITE_URL'),param('ESPOCRM_ADMIN_USERNAME','Administrator','admin')],
        license='AGPL-3.0',source='https://github.com/espocrm/espocrm',docs='https://docs.espocrm.com/administration/docker/installation/',memory='3Gi',storage='10Gi',
        steps=['Mit dem generierten Administratorzugang anmelden.','Für Hermes einen separaten API-Benutzer mit passenden Rollen anlegen.'],mcp=api('REST-API mit API-Key eines separaten CRM-Benutzers.','https://docs.espocrm.com/development/api/'))

    db,e,g=maria('kimai');e.update(DATABASE_URL='mysql://kimai:{{ENV_URLSAFE:MARIADB_PASSWORD}}@{{SERVICE:database}}:3306/kimai?charset=utf8mb4&serverVersion=11.4.0-MariaDB',APP_ENV='prod',MAILER_URL='null://null')
    app('kimai','Kimai','Zeiterfassung, Projekte, Kunden, Auswertungen und Abrechnungsvorbereitung.',None,8001,{'data':'/opt/kimai/var','database':'/var/lib/mysql'},
        components=[comp('app','kimai/kimai2:apache',8001,['data'],True),db],fixed=e,generated=g+['APP_SECRET','ADMINPASS'],
        parameters=[param('ADMINMAIL','E-Mail des Administrators',required=True)],license='AGPL-3.0',source='https://github.com/kimai/kimai',docs='https://www.kimai.org/documentation/docker.html',memory='2Gi',storage='10Gi',
        steps=['Mit Benutzer admin und dem generierten ADMINPASS anmelden.'],mcp=api('Kimai REST-API mit eigenem API-Token; konkrete Rechte des Benutzers gelten.','https://www.kimai.org/documentation/rest-api.html'))

    app('grafana','Grafana Open Source','Dashboards für Betrieb, Kennzahlen, Messwerte und Beobachtbarkeit.','grafana/grafana:latest',3000,{'data':'/var/lib/grafana'},
        fixed={'GF_USERS_ALLOW_SIGN_UP':'false','GF_AUTH_ANONYMOUS_ENABLED':'false'},generated=['GF_SECURITY_ADMIN_PASSWORD'],
        parameters=[url('GF_SERVER_ROOT_URL'),param('GF_SECURITY_ADMIN_USER','Administrator','admin')],license='AGPL-3.0',source='https://github.com/grafana/grafana',docs='https://grafana.com/docs/grafana/latest/setup-grafana/installation/docker/',category='monitoring',
        steps=['Mit dem generierten Adminzugang anmelden und Datenquellen verbinden.'],mcp={'status':'official-server','description':'Offizieller Grafana MCP-Server; eigener Service-Account-Token mit benötigten Dashboard-/Datenquellenrechten.','sourceUrls':['https://github.com/grafana/mcp-grafana']})

    db,e,g=pg('keycloak');e.update(KC_DB='postgres',KC_DB_URL='jdbc:postgresql://{{SERVICE:database}}:5432/keycloak',KC_DB_USERNAME='keycloak',KC_DB_PASSWORD='{{ENV:POSTGRES_PASSWORD}}',KC_HTTP_ENABLED='true',KC_PROXY_HEADERS='xforwarded',KC_HEALTH_ENABLED='true')
    app('keycloak','Keycloak','Single Sign-on, Benutzer, Gruppen, Rollen und OIDC/SAML für die Unternehmensanwendungen.',None,8080,{'database':'/var/lib/postgresql/data'},
        components=[comp('app','quay.io/keycloak/keycloak:latest',8080,[],True,command=['/opt/keycloak/bin/kc.sh','start']),db],
        fixed=e,generated=g+['KC_BOOTSTRAP_ADMIN_PASSWORD'],parameters=[url('KC_HOSTNAME'),param('KC_BOOTSTRAP_ADMIN_USERNAME','Bootstrap-Administrator','admin')],
        license='Apache-2.0',source='https://github.com/keycloak/keycloak',docs='https://www.keycloak.org/server/containers',category='identity',cpu='2',memory='3Gi',storage='10Gi',
        steps=['Bootstrap-Administrator verwenden und ein dauerhaftes Administratorkonto anlegen.','Je Kunde einen Realm und je Anwendung einen eigenen Client konfigurieren.'],
        mcp=api('Admin REST-API technisch anbindbar; Benutzerverwaltung ist eine gesondert berechtigte Administrationsfunktion.','https://www.keycloak.org/docs-api/latest/rest-api/index.html'))

    app('ollama-cpu','Ollama – CPU-Modellserver','Lokale Modell-API für Hermes und Open WebUI; dieses native Profil verwendet ausschließlich CPU.','ollama/ollama:latest',11434,{'models':'/root/.ollama'},
        fixed={'OLLAMA_HOST':'0.0.0.0:11434'},license='MIT',source='https://github.com/ollama/ollama',docs='https://docs.ollama.com/docker',category='runtime',cpu='4',memory='8Gi',storage='50Gi',public=False,
        notes=['Insulas nativer Manifestpfad in der geprüften Version kann keine GPU-Ressourcen zuweisen. Für GPU einen separat eingerichteten Modellserver verwenden.','Modellgewichte separat auswählen und ihre jeweilige Lizenz beachten.','Nur innerhalb des Kundennetzes verwenden; die Ollama-API selbst hat hier keine Benutzerauthentifizierung.'],
        steps=['Gewünschtes Modell über die interne Ollama-API laden.','Hermes/Open WebUI auf den internen Service dieses Deployments konfigurieren.'],mcp={'status':'none','description':'Modell-Backend; Hermes ist der MCP-Client. Ein zusätzlicher MCP-Server ist dafür nicht nötig.','sourceUrls':[]})

    app('it-tools','IT-Tools','Werkzeuge für Formate, Kodierung, Prüfsummen, Netzwerkadressen und Entwickleralltag.','corentinth/it-tools:latest',80,
        license='GPL-3.0',source='https://github.com/CorentinTh/it-tools',docs='https://github.com/CorentinTh/it-tools',category='devtools',cpu='0.5',memory='512Mi',storage='1Gi',
        steps=['Website öffnen; kein serverseitiges Benutzerkonto erforderlich.'])

    app('drawio','draw.io / diagrams.net','Flussdiagramme, Organigramme, technische Skizzen und Prozessdokumentation.','jgraph/drawio:latest',8080,
        license='Apache-2.0',source='https://github.com/jgraph/drawio',docs='https://github.com/jgraph/docker-drawio',cpu='1',memory='2Gi',storage='1Gi',
        steps=['Website öffnen und Diagramme lokal oder über eine eingerichtete Speicherintegration speichern.'],
        mcp={'status':'file-workflow','description':'Hermes kann .drawio/XML-Dateien erzeugen und bearbeiten; keine geprüfte Fernbedienung der gesamten Oberfläche.','sourceUrls':['https://github.com/jgraph/drawio']})

    app('memos','Memos','Teamnotizen und kurze Wissenseinträge mit Suche und API.','neosmemo/memos:stable',5230,{'data':'/var/opt/memos'},
        source='https://github.com/usememos/memos',docs='https://www.usememos.com/docs',
        mcp=api('REST-API mit persönlichem Zugriffstoken; nur freigegebene Notizen des Kunden.','https://www.usememos.com/docs/api'))

    app('trilium','Trilium Notes','Hierarchische Notizen und Wissenssammlungen mit lokalen Anhängen.','triliumnext/trilium:latest',8080,{'data':'/home/node/trilium-data'},
        license='AGPL-3.0',source='https://github.com/TriliumNext/Trilium',docs='https://docs.triliumnotes.org/user-guide/setup/server',memory='2Gi',storage='10Gi',
        mcp=api('ETAPI mit App-Token; Notizen und Anhänge gezielt anbinden.','https://github.com/TriliumNext/Trilium/wiki/ETAPI'))

    app('kanboard','Kanboard','Einfaches Projektmanagement mit Kanban, Aufgaben, Swimlanes und Automatisierungsregeln.','kanboard/kanboard:latest',80,
        {'data':'/var/www/app/data','plugins':'/var/www/app/plugins'},source='https://github.com/kanboard/kanboard',docs='https://docs.kanboard.org/v1/admin/docker/',
        steps=['Vor Nutzerfreigabe den Standardzugang admin / admin ändern.'],
        mcp=api('JSON-RPC-API mit eigenem Benutzer-API-Token; kein OpenAPI-Import.','https://docs.kanboard.org/v1/api/'))

    app('gitea','Gitea','Git-Repositories, Tickets, Dokumentation und Software-Zusammenarbeit.','gitea/gitea:latest-rootless',3000,
        {'data':'/var/lib/gitea','config':'/etc/gitea'},fixed={'GITEA__database__DB_TYPE':'sqlite3','GITEA__database__PATH':'/var/lib/gitea/data/gitea.db','GITEA__server__DISABLE_SSH':'true'},
        parameters=[url('GITEA__server__ROOT_URL')],source='https://github.com/go-gitea/gitea',docs='https://docs.gitea.com/installation/install-with-docker-rootless',category='development',memory='2Gi',storage='20Gi',
        notes=['Dieses Profil bietet HTTPS-Git; kein zusätzlicher SSH-Port.','Ersteinrichtung abschließen und danach öffentliche Registrierung deaktivieren.'],
        mcp={'status':'official-server','description':'Offizieller Gitea MCP-Server mit persönlichem Access Token; Rechte je Repository begrenzen.','sourceUrls':['https://gitea.com/gitea/gitea-mcp']})

if __name__ == '__main__':
    main()
