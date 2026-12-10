#!/usr/bin/env python3
"""Additional original native recipes; upstream sources are recorded per app."""
import json
from build_core import app,comp,param,api,ROOT

def protect(slug, port):
    """Add authenticated ingress to an app that has no own user login."""
    p=ROOT/('kiunit-'+slug)/'manifest.json';m=json.loads(p.read_text())
    for c in m['components']:
        for item in c['ports']: item['ingress']=False
    cmd='''set -eu
test -n "$KI_WEB_PASSWORD"
HASH="$(caddy hash-password --plaintext "$KI_WEB_PASSWORD")"
cat > /tmp/Caddyfile <<EOF
:8080 {
  basic_auth {
    admin $HASH
  }
  reverse_proxy $KI_PROXY_UPSTREAM
}
EOF
exec caddy run --config /tmp/Caddyfile --adapter caddyfile
'''
    m['components'].append(comp('access','caddy:2-alpine',8080,[],True,['/bin/sh','-c',cmd]))
    m['env_vars']['generated'].append('KI_WEB_PASSWORD')
    m['env_vars']['fixed']['KI_PROXY_UPSTREAM']='{{SERVICE:app}}:'+str(port)
    m['health_check']={'initial_delay_seconds':30,'period_seconds':30,'port':8080}
    for c in m['components']:c['resourceShare']={'weight':4 if c['name']=='app' else 1,'minCpu':'0.05','minMemory':'64Mi'}
    m['resources']['recommended']['memory']='2Gi'
    m['resources']['recommended']['cpu']='1'
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
    readme=p.with_name('README.md')
    readme.write_text(readme.read_text()+'\n## Vorgeschalteter Zugang\n\nDieses Profil besitzt zusätzlich einen Caddy-Zugangsproxy. Am HTTPS-Eingang anmelden mit Benutzer `admin` und dem von Insula generierten `KI_WEB_PASSWORD`. Der interne App-Service bleibt innerhalb des Kundennetzes. Das ist eine gemeinsame Zugangsgrenze dieser Installation, kein vollständiges SSO oder ein Rollenmodell der App.\n\nQuelle: https://caddyserver.com/docs/caddyfile/directives/basic_auth\n')

def main():
    ls={'PUID':'1000','PGID':'1000','TZ':'Europe/Berlin'}
    app('dokuwiki','DokuWiki','Dateibasiertes Unternehmenswiki ohne externe Datenbank.','lscr.io/linuxserver/dokuwiki:latest',80,{'config':'/config'},
        fixed=ls,source='https://github.com/dokuwiki/dokuwiki',docs='https://docs.linuxserver.io/images/docker-dokuwiki/',license='GPL-2.0',category='documentation',
        steps=['Einmalig /install.php aufrufen und Administrator, Wiki-Name und Zugriffsmodus einrichten.','Den Installer danach nach DokuWiki-Anleitung entfernen beziehungsweise deaktivieren.'],mcp=api('DokuWiki Remote API kann nach expliziter Aktivierung angebunden werden; XML-RPC/JSON-RPC, kein automatisches OpenAPI.','https://www.dokuwiki.org/devel:xmlrpc'))
    app('silverbullet','SilverBullet','Markdown-Wissensraum mit verlinkten Notizen und lokaler Dateispeicherung.','zefhemel/silverbullet:3.0.1',3000,{'space':'/space'},
        fixed={'SB_USER':'admin:{{ENV:KI_NOTE_PASSWORD}}'},generated=['KI_NOTE_PASSWORD'],source='https://github.com/silverbulletmd/silverbullet',docs='https://silverbullet.md/Install/Docker',
        steps=['Mit admin und dem generierten KI_NOTE_PASSWORD anmelden.'],mcp={'status':'file-workflow','description':'Markdown-Dateien des freigegebenen Space können über einen begrenzten Dateizugriff an Hermes angebunden werden.','sourceUrls':['https://silverbullet.md/']})
    app('freshrss','FreshRSS','RSS-Lesegerät für Branchenmeldungen, Marktbeobachtung und interne Nachrichtenquellen.','lscr.io/linuxserver/freshrss:1.31.0',80,{'config':'/config'},
        fixed=ls,license='AGPL-3.0',source='https://github.com/FreshRSS/FreshRSS',docs='https://docs.linuxserver.io/images/docker-freshrss/',
        steps=['Ersteinrichtung mit SQLite abschließen und ein persönliches Konto anlegen.'],mcp=api('FreshRSS bietet eine aktivierbare API und Feed-Exporte; separaten API-Zugang verwenden.','https://freshrss.github.io/FreshRSS/en/developers/06_Fever_API.html'))
    app('tasks-md','Tasks.md','Aufgaben als Markdown-Dateien in einer übersichtlichen Kanban-Oberfläche.','baldissaramatheus/tasks.md:3.3.0',8080,
        {'tasks':'/tasks','config':'/config'},parameters=[param('TITLE','Name des Aufgabenboards','Aufgaben')],source='https://github.com/BaldissaraMatheus/Tasks.md',
        docs='https://github.com/BaldissaraMatheus/Tasks.md',steps=['Mit dem vorgeschalteten Zugang anmelden. Aufgaben im Board anlegen.'],
        mcp={'status':'file-workflow','description':'Markdown-Dateien können über einen administrativ begrenzten Dateizugriff bearbeitet werden; keine geprüfte Web-API-Bridge.','sourceUrls':[]})
    protect('tasks-md',8080)
    app('librespeed','LibreSpeed','Interner Geschwindigkeitstest für Standorte, WLAN und Netzwerkzugänge.','lscr.io/linuxserver/librespeed:6.3.1',80,{'config':'/config'},
        fixed=ls,generated=['PASSWORD'],source='https://github.com/librespeed/speedtest',docs='https://docs.linuxserver.io/images/docker-librespeed/',license='LGPL-3.0',category='devtools',
        notes=['Misst die Verbindung zum aufgestellten Server. Keine Aussage über die gesamte Internetleistung eines Unternehmens.'])
    protect('librespeed',80)
    app('cyberchef','CyberChef','Datenformate, Kodierungen, Prüfsummen und wiederverwendbare Verarbeitungsschritte im Browser.','ghcr.io/gchq/cyberchef:11.6.0',8080,
        source='https://github.com/gchq/CyberChef',license='Apache-2.0',category='devtools',memory='512Mi',cpu='0.5',storage='1Gi',steps=['Website öffnen; die Verarbeitung findet im Browser statt.'])
    app('excalidraw','Excalidraw','Whiteboard und Skizzen für Workshops, Prozesse und technische Entwürfe.','excalidraw/excalidraw:latest',80,
        source='https://github.com/excalidraw/excalidraw',memory='512Mi',cpu='0.5',storage='1Gi',
        notes=['Dieses Profil stellt den Editor bereit. Ein eigener Collaboration-Server ist nicht enthalten; keine vollständige selbst gehostete Echtzeit-Zusammenarbeit behauptet.'],
        steps=['Zeichnungen im Browser bearbeiten und als .excalidraw/SVG/PNG exportieren.'],mcp={'status':'file-workflow','description':'Hermes kann .excalidraw-JSON-Dateien erzeugen; keine automatische Fernsteuerung einer laufenden Sitzung.','sourceUrls':['https://github.com/excalidraw/excalidraw']})
    app('privatebin','PrivateBin','Verschlüsselte Textfreigaben mit Ablaufzeit und optionalem Einmalabruf.','privatebin/nginx-fpm-alpine:2.1.1',8080,{'data':'/srv/data'},
        source='https://github.com/PrivateBin/PrivateBin',docs='https://github.com/PrivateBin/docker-nginx-fpm-alpine',license='Zlib',category='security',
        steps=['Text im Browser eintragen; Schlüssel verbleibt im Linkfragment.','Eine geeignete Ablaufzeit wählen.'])
    protect('privatebin',8080)
    app('grocy','Grocy','Kleine Lager-, Verbrauchsmaterial- und Bestandsverwaltung.','lscr.io/linuxserver/grocy:4.7.1',80,{'config':'/config'},
        fixed=ls,source='https://github.com/grocy/grocy',docs='https://docs.linuxserver.io/images/docker-grocy/',
        steps=['Den Standardzugang admin / admin beim ersten Öffnen ändern.'],
        notes=['Für kleine Bestände und Verbrauchsmaterial; keine vollständige industrielle Warenwirtschaft.'],mcp=api('Dokumentierte REST-API mit App-Key; Werkzeugauswahl für Artikel und Bestände möglich.','https://demo.grocy.info/api'))
    app('homebox','HomeBox','Einfaches Inventar mit Geräten, Kategorien, Standorten und Anhängen.','ghcr.io/sysadminsmedia/homebox:0.27.1-rootless',7745,{'data':'/data'},
        fixed={'HBOX_LOG_LEVEL':'info'},generated=['HBOX_AUTH_API_KEY_PEPPER'],parameters=[param('HBOX_OPTIONS_ALLOW_REGISTRATION','Erstregistrierung zulassen','true')],
        source='https://github.com/sysadminsmedia/homebox',docs='https://homebox.software/',license='AGPL-3.0',
        steps=['Erstes Konto registrieren.','Nach Anlage der benötigten Benutzer HBOX_OPTIONS_ALLOW_REGISTRATION auf false setzen.'],mcp=api('Inventar-API vorhanden; Authentifizierung und Version des Schemas müssen beim Anschluss geprüft werden.','https://homebox.software/en/api/'))
    app('gotify','Gotify','Lokale Push-Benachrichtigungen für Systeme, Abläufe und Anwendungen.','gotify/server:3.1.1',80,{'data':'/app/data'},
        parameters=[param('GOTIFY_DEFAULTUSER_NAME','Administrator','admin')],generated=['GOTIFY_DEFAULTUSER_PASS'],source='https://github.com/gotify/server',docs='https://gotify.net/docs/install',category='communication',
        steps=['Mit dem generierten Administratorzugang anmelden. Je sendender App einen eigenen Token anlegen.'],mcp=api('REST-API für Benachrichtigungen. Senden benötigt einen eigenen App-Token.','https://gotify.net/docs/pushmsg'))
    app('code-server','code-server','Browser-IDE für Entwicklung, Automatisierung und kundeneigene Projekte.','lscr.io/linuxserver/code-server:4.146.0',8443,{'config':'/config','projects':'/projects'},
        fixed=dict(ls,DEFAULT_WORKSPACE='/projects'),generated=['PASSWORD'],source='https://github.com/coder/code-server',docs='https://docs.linuxserver.io/images/docker-code-server/',category='development',cpu='2',memory='4Gi',storage='10Gi',
        steps=['Mit dem generierten PASSWORD anmelden.'],notes=['Kein Host-Dateisystem und kein Docker-Socket eingebunden.'],
        mcp={'status':'file-workflow','description':'Dateisystem-/Git-MCP für gezielt freigegebene Projekte. Die IDE selbst ist kein MCP-Server.','sourceUrls':['https://github.com/modelcontextprotocol/servers']})
    app('spoolman','Spoolman','Filament- und Spulenverwaltung für 3D-Druck in Werkstatt und Prototypenbau.','ghcr.io/donkie/spoolman:0.27.1',8000,
        {'data':'/home/app/.local/share/spoolman'},fixed={'TZ':'Europe/Berlin'},source='https://github.com/Donkie/Spoolman',docs='https://github.com/Donkie/Spoolman/wiki',
        steps=['Über den vorgeschalteten Zugang öffnen und Materialbestand erfassen.'],mcp=api('OpenAPI-basierte REST-API; ein passendes Operationsprofil für Spulen/Material kann im mitgelieferten OpenAPI-Adapter hinterlegt werden.','https://github.com/Donkie/Spoolman/wiki'))
    protect('spoolman',8000)
    app('flatnotes','Flatnotes','Kompakte Markdown-Notizen mit Suche und unkomplizierter lokaler Speicherung.','dullage/flatnotes:v5.5.5',8080,{'data':'/data'},
        fixed={'FLATNOTES_AUTH_TYPE':'password'},parameters=[param('FLATNOTES_USERNAME','Benutzer','admin')],generated=['FLATNOTES_PASSWORD','FLATNOTES_SECRET_KEY'],
        source='https://github.com/Dullage/flatnotes',docs='https://github.com/Dullage/flatnotes/wiki',steps=['Mit dem generierten Passwort anmelden.'],
        mcp={'status':'file-workflow','description':'Dateiablage für ausgewählte Markdown-Notizen; separaten lesenden oder schreibenden Dateizugriff freigeben.','sourceUrls':[]})
    app('pairdrop','PairDrop','Dateien direkt zwischen Geräten im Browser übertragen.','lscr.io/linuxserver/pairdrop:1.11.3',3000,
        fixed=dict(ls,RATE_LIMIT='true',WS_FALLBACK='false'),source='https://github.com/schlagmichdoch/PairDrop',docs='https://docs.linuxserver.io/images/docker-pairdrop/',license='AGPL-3.0',
        steps=['Website auf beiden Geräten öffnen und die Übertragung bestätigen.'],notes=['WebRTC-Verbindungen hängen von Netzwerk und Firewall ab. Ein eigener TURN-Dienst ist nicht enthalten.'])
    app('wallos','Wallos','Laufende Verträge, Abonnements und wiederkehrende Ausgaben im Überblick.','bellamy/wallos:5.13.0',80,
        {'database':'/var/www/html/db','logos':'/var/www/html/images/uploads/logos'},fixed={'TZ':'Europe/Berlin'},source='https://github.com/ellite/Wallos',license='GPL-3.0',category='billing',
        notes=['Übersicht und Erinnerung; keine Finanzbuchhaltung.'])
    app('libretranslate','LibreTranslate','Selbst gehostete Übersetzungsoberfläche und Übersetzungs-API.','libretranslate/libretranslate:v1.10.0',5000,
        {'models':'/home/libretranslate/.local'},fixed={'LT_LOAD_ONLY':'de,en'},source='https://github.com/LibreTranslate/LibreTranslate',docs='https://docs.libretranslate.com/',license='AGPL-3.0',cpu='2',memory='4Gi',storage='10Gi',
        notes=['Der erste Start lädt Sprachmodelle und benötigt Internetzugang. Die Lizenzen der Sprachmodelle gelten zusätzlich.'],
        steps=['Ersten Modell-Download abwarten. Anschließend über den vorgeschalteten Zugang öffnen.'],mcp=api('REST-API für Übersetzung; im geschützten Profil ist zusätzlich die Proxy-Authentifizierung nötig.','https://docs.libretranslate.com/api/'))
    protect('libretranslate',5000)
    # Keep the translation model budget after adding the small auth proxy.
    p=ROOT/'kiunit-libretranslate/manifest.json';m=json.loads(p.read_text());m['resources']['recommended'].update(cpu='2',memory='4Gi');p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')

    app('qdrant','Qdrant','Vektordatenbank für semantische Suche und dokumentenbezogene KI-Anwendungen.','qdrant/qdrant:latest',6333,{'data':'/qdrant/storage'},
        generated=['QDRANT__SERVICE__API_KEY'],license='Apache-2.0',source='https://github.com/qdrant/qdrant',docs='https://qdrant.tech/documentation/guides/installation/',category='database',cpu='2',memory='2Gi',storage='20Gi',public=False,
        steps=['Den internen Endpunkt und generierten API-Schlüssel im Qdrant-MCP beziehungsweise der RAG-Anwendung hinterlegen.'],
        mcp={'status':'official-server','description':'Offizieller Qdrant MCP-Server; stdio-Konfiguration ist im MCP-Integrationsverzeichnis enthalten.','sourceUrls':['https://github.com/qdrant/mcp-server-qdrant']})
    p=ROOT/'kiunit-qdrant/manifest.json';m=json.loads(p.read_text());m['runtime']='rust';p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')

    app('grafana-mcp','Grafana MCP','Offizieller MCP-Dienst für den Zugriff von Hermes auf ein konfiguriertes Grafana.','grafana/mcp-grafana:latest',8000,
        fixed={'KIUNIT_MCP_ALLOWED_HOSTS':'{{SERVICE:app}}:8000,{{SERVICE:app}},localhost:8000,127.0.0.1:8000'},
        parameters=[param('GRAFANA_URL','Grafana-URL',required=True),param('GRAFANA_SERVICE_ACCOUNT_TOKEN','Grafana Service-Account-Token',secret=True,required=True)],
        generated=['MCP_GRAFANA_SERVER_TOKEN'],source='https://github.com/grafana/mcp-grafana',docs='https://github.com/grafana/mcp-grafana',license='Apache-2.0',category='monitoring',public=False,
        command=['/bin/sh','-ec','exec /app/mcp-grafana -t streamable-http --address :8000 --allowed-hosts "$KIUNIT_MCP_ALLOWED_HOSTS"'],
        steps=['Admin: Grafana-Servicekonto und Token einmalig konfigurieren.','Hermes verbindet sich mit http://<Deployment-Service>:8000/mcp und sendet den generierten MCP_GRAFANA_SERVER_TOKEN als Bearer-Token.'],
        mcp={'status':'native','description':'MCP Streamable HTTP unter /mcp, separater Caller-Token; App-Servicekonto bestimmt die tatsächlichen Grafana-Rechte.','sourceUrls':['https://github.com/grafana/mcp-grafana']})

if __name__=='__main__':main()
