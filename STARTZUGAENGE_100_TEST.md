# KIUnit: Startzugaenge der 100 Apps - Testkatalog

> **TEST - nicht produktiv validiert.** Die Tabelle beschreibt die hinterlegten Installationsvorlagen, nicht die Zugangsdaten einer bereits gestarteten Instanz.

> **Wichtig:** Das gewuenschte gemeinsame `admin/admin` ist **nicht** fuer alle Anwendungen eingerichtet. Bei vielen Apps werden Passwoerter automatisch je Installation generiert. Diese Werte stehen nicht in GitHub; der Betreiber muss sie in den geschuetzten Installations-Secrets abrufen.

> Aus Sicherheitsgruenden keine festen gemeinsamen Standardpasswoerter in oeffentlichen Kubernetes-/Container-Manifests ausliefern. Fuer abgeschottete Tests kann der Administrator, soweit vom Produkt unterstuetzt, temporaer ein Testkonto anlegen und vor Netzfreigabe zuruecksetzen.

| Nr. | Anwendung | Startbenutzer laut Vorlage | Passwort / erster Start |
|---:|---|---|---|
| 1 | Hermes Agent mit Webapp | admin | Passwort automatisch erzeugt |
| 2 | Open WebUI | Admin-E-Mail | Passwort automatisch erzeugt |
| 3 | Langflow | admin | Passwort automatisch erzeugt |
| 4 | AnythingLLM | Ersteinrichtung | App-Anmeldung pruefen; interne Tokens erzeugt |
| 5 | AutoGen Studio | admin | Passwort automatisch erzeugt |
| 6 | Agent Zero | admin | Passwort automatisch erzeugt |
| 7 | Vane (Perplexica) | admin | Passwort automatisch erzeugt |
| 8 | Paperless-AI | admin | Passwort automatisch erzeugt |
| 9 | code-server | kein Benutzername | Editor-Passwort automatisch erzeugt |
| 10 | IBM ContextForge | Admin-E-Mail | Admin-Passwort automatisch erzeugt |
| 11 | Filesystem MCP | kein Web-Login | MCP-Token automatisch erzeugt |
| 12 | Git Workspace MCP | kein Web-Login | MCP-Token automatisch erzeugt |
| 13 | Gitea MCP | kein Web-Login | MCP-Token und Gitea-Token benoetigt |
| 14 | Grafana MCP | kein Web-Login | Grafana-Service-Token erforderlich |
| 15 | OpenAPI MCP Adapter | kein Web-Login | API-Schluessel je angebundenem System |
| 16 | Playwright Browser MCP | kein Web-Login | MCP-Token automatisch erzeugt |
| 17 | SearXNG Recherche MCP | kein Web-Login | MCP-Token automatisch erzeugt |
| 18 | Qdrant MCP | kein Web-Login | MCP-Token, ggf. Qdrant-API-Schluessel |
| 19 | MarkItDown MCP | kein Web-Login | MCP-Token automatisch erzeugt |
| 20 | Knowledge Graph Memory MCP | kein Web-Login | MCP-Token automatisch erzeugt |
| 21 | Kiwix Offline-Bibliothek | kein Login | Kein Startpasswort im Manifest |
| 22 | ArchiveBox Webarchiv | admin | Admin-Passwort automatisch erzeugt |
| 23 | Docling Serve | kein Web-Login | API-Schluessel automatisch erzeugt |
| 24 | Apache Tika | kein Web-Login | API-Zugriffstoken automatisch erzeugt |
| 25 | SearXNG | admin | Passwort automatisch erzeugt |
| 26 | Change Detection | Ersteinrichtung | App-Anmeldung im Test pruefen |
| 27 | Linkwarden | Ersteinrichtung | Erster Benutzer wird in App eingerichtet |
| 28 | Readeck | admin | Passwort automatisch erzeugt |
| 29 | BookLore | Ersteinrichtung | App-Anmeldung im Test pruefen |
| 30 | Calibre-Web | App-Login ungeprueft | Web-Passwort automatisch erzeugt |
| 31 | Node-RED Automatisierung | admin | Admin-Passwort automatisch erzeugt |
| 32 | Kestra Open Source | App-Login ungeprueft | Web-Passwort automatisch erzeugt |
| 33 | Olivetin | kein Benutzer im Manifest | Anmeldung je installierter Konfiguration |
| 34 | Dagu | admin | Passwort automatisch erzeugt |
| 35 | ERPNext Komplett – ERP mit Finanz- und Anlagenbuchhaltung | Administrator | Passwort automatisch erzeugt |
| 36 | HaVeWa Hausverwaltung | Admin-E-Mail | Passwort automatisch erzeugt |
| 37 | EspoCRM | admin | Passwort automatisch erzeugt |
| 38 | OpenProject Community | admin | Passwort automatisch erzeugt |
| 39 | Kimai | Admin-E-Mail | Passwort automatisch erzeugt |
| 40 | Zammad | Ersteinrichtung | Admin-Zugang beim Start anlegen |
| 41 | GLPI | Ersteinrichtung | Admin-Passwort vorhanden, Username nicht belegt |
| 42 | Snipe-IT Asset-Verwaltung | admin | Passwort automatisch erzeugt |
| 43 | Easy!Appointments Terminbuchung | admin | Passwort automatisch erzeugt |
| 44 | Metabase Open Source | Ersteinrichtung | App-Erstregistrierung |
| 45 | LimeSurvey Umfragen | admin | Passwort automatisch erzeugt |
| 46 | Matomo | Ersteinrichtung | App-Login im Test pruefen |
| 47 | LibreOffice im Browser | admin | Passwort automatisch erzeugt |
| 48 | Nextcloud | admin | Passwort automatisch erzeugt |
| 49 | Paperless-ngx | admin | Passwort automatisch erzeugt |
| 50 | BookStack | Ersteinrichtung | App-Login im Test pruefen |
| 51 | BentoPDF | kein Login | Kein Startpasswort im Manifest |
| 52 | DocuSeal Community | Ersteinrichtung | App-Login im Test pruefen |
| 53 | HedgeDoc Team-Notizen | E-Mail des Besitzers | Passwort automatisch erzeugt |
| 54 | draw.io / diagrams.net | kein Login | Kein Startpasswort im Manifest |
| 55 | Gotenberg PDF-API | admin | API-Basic-Auth-Passwort automatisch erzeugt |
| 56 | LanguageTool | kein Login | Kein Startpasswort im Manifest |
| 57 | FreeCAD im Browser | admin | Passwort automatisch erzeugt |
| 58 | GIMP im Browser | admin | Passwort automatisch erzeugt |
| 59 | WordPress | Ersteinrichtung | WordPress-Admin in App anlegen |
| 60 | Mautic | admin | Passwort automatisch erzeugt |
| 61 | Etherpad | Ersteinrichtung | Admin-/Nutzerpasswort automatisch erzeugt |
| 62 | FreeScout | Admin-E-Mail | Passwort automatisch erzeugt |
| 63 | pretix Community | Admin-E-Mail | Passwort automatisch erzeugt |
| 64 | Calnode | Ersteinrichtung | App-Zugang / API-Schluessel pruefen |
| 65 | Gotify | admin | Passwort automatisch erzeugt |
| 66 | Gitea | Ersteinrichtung | Ersten Benutzer in App anlegen |
| 67 | Vaultwarden | kein Web-Login | Admin-Token fuer Verwaltungsseite erzeugt |
| 68 | Uptime Kuma | Ersteinrichtung | Ersten Benutzer in App anlegen |
| 69 | Keycloak | admin | Passwort automatisch erzeugt |
| 70 | Healthchecks | Superuser-E-Mail | Passwort automatisch erzeugt |
| 71 | Grafana Open Source | admin | Passwort automatisch erzeugt |
| 72 | Syncthing | App-Login ungeprueft | Web-Passwort automatisch erzeugt |
| 73 | JupyterLab | kein Benutzername | Jupyter-Token automatisch erzeugt |
| 74 | Apprise API | App-Login ungeprueft | Web-Passwort automatisch erzeugt |
| 75 | Khoj | admin | Web-Passwort plus App-Admin-Passwort erzeugt |
| 76 | Unstructured | kein Login | Kein Startpasswort im Manifest |
| 77 | Label Studio | Ersteinrichtung | Ersten Benutzer in App anlegen |
| 78 | Kokoro Web | kein Web-Login | API-Schluessel automatisch erzeugt |
| 79 | n8n - Workflow-Automatisierung (Fair-Code; Lizenzpruefung erforderlich) | Ersteinrichtung | Besitzerkonto in n8n anlegen |
| 80 | Omni-Tools | kein Login | Kein Startpasswort im Manifest |
| 81 | CyberChef | kein Login | Kein Startpasswort im Manifest |
| 82 | PrivateBin | App-Login ungeprueft | Web-Passwort automatisch erzeugt |
| 83 | Ntfy | App-Login je Konfiguration | Login / erster Benutzer ggf. anlegen |
| 84 | Zotero im Browser | admin | Passwort automatisch erzeugt |
| 85 | Memos | Ersteinrichtung | Ersten Benutzer in App anlegen |
| 86 | Openobserve | Admin-E-Mail | Root-Passwort automatisch erzeugt |
| 87 | PairDrop | kein Login | Kein Startpasswort im Manifest |
| 88 | File Browser | Ersteinrichtung | App-Login im Test pruefen |
| 89 | FileZilla im Browser | admin | Passwort automatisch erzeugt |
| 90 | Bonsai BIM (Blender-IFC) | admin | Passwort automatisch erzeugt |
| 91 | OpenECraft Elektroplanung | admin | Admin-Passwort automatisch erzeugt |
| 92 | OpenEMS Energiemanagement | kein Standardlogin | OpenEMS-Authentifizierung versionsabhaengig |
| 93 | OpenHeatLoss Heizlast | Ersteinrichtung | App-Login im Test pruefen |
| 94 | ERP-Handwerk | Ersteinrichtung | App-Login im Test pruefen |
| 95 | OpenGewerk Handwerk Elektro PV | Ersteinrichtung | App-Login im Test pruefen |
| 96 | Carstio KFZ-Werkstatt | Ersteinrichtung | App-Login im Test pruefen |
| 97 | Openfront Dealership Autohaus | Ersteinrichtung | App-Login im Test pruefen |
| 98 | ARK Core KFZ-Werkstatt | Ersteinrichtung | App-Login im Test pruefen |
| 99 | Jitsi Meet Videokonferenzen | kein Login standardmaessig | Konferenzbeitritt ohne Auth; interne Passwoerter automatisch erzeugt |
| 100 | Moodle LMS - E-Learning und Schulungen | admin | Passwort automatisch erzeugt |

## Hinweis zu Hermes

Bei einer Neuinstallation verwendet die Hermes-Vorlage standardmaessig den Startbenutzer `admin` und das automatisch erzeugte Secret `HERMES_DASHBOARD_BASIC_AUTH_PASSWORD`. Beim Start muss dieses Passwort aus dem geschuetzten Secret-Speicher der Installation angezeigt/ausgelesen werden. `admin/admin` ist derzeit NICHT eingerichtet.

## Weiterer Implementierungsbedarf

1. Pro Anwendung die Parameter fuer Admin-Benutzer und Startpasswort pruefen und - wo technisch moeglich - mit Insula-Installationsformular/Secret-Anzeige verknuepfen.
2. Passwortwerte nicht in GitHub speichern, sondern je Instanz geheim konfigurieren.
3. Nach der Installation Login, Passwortwechsel und Wiederanlauf pruefen.
4. Sieben Custom-Images und unvollstaendige One-Click-Bereitstellungen separat beheben.

Stand 16.12.2026: Die 18 bisherigen operator-Vorgaben wurden in den Manifesten fuer Neuinstallationen auf admin umgestellt. Die individuelle Passwortgenerierung bleibt aktiv. Siehe [One-Click-Standard](docs/ONE_CLICK_STANDARD.md).
