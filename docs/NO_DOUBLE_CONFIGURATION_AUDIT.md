# One-Click: Prüfung auf Doppelkonfiguration – 100/100 (16.12.2026)

**Statischer Prüfstand. Keine Live-Installation und keine Produktivfreigabe.**

Alle 100 aktuellen Manifestdateien in catalog.json einzeln gelesen (Parameter, Defaultwerte, env_vars, Komponenten, Startbefehle und Image-Referenzen). Die Pflichtfeldliste wurde gegen die sieben historischen Audit-Dateien abgeglichen und anhand der vorgenommenen Änderungen aktualisiert. Eine App ohne Pflichtfelder ist nicht automatisch lauffähig. Die Prüfung umfasst die Installationskonfiguration, keine vollständige Sicherheits- oder Funktionsprüfung.

## Ergebnis

- 100/100 Einträge erfasst; keine doppelten App-Codes.
- 10 Vorlagen überarbeitet: 16 fachliche Installationsparameter entfernt, 6 bereits vorbelegte Felder optional/erweitert.
- 57 ohne Pflichtfelder ohne Vorgabewert.
- 35 nur mit technisch benötigten, aus Tenant/Route ableitbaren Pflichtwerten.
- 8 mit mindestens einer echten technischen Abhängigkeit (ggf. zusätzlich Tenant/Route).
- 51 Tenant-/Routing-Feldzuordnungen in 37 Apps; 16 übrige technische Pflichtfelder.
- 7 Einträge mit BUILD_REQUIRED-/REPLACE_OWNER-Image-Platzhaltern (überschneiden sich mit den obigen Kategorien).

## Verbindlicher Standard

kiunit installiert Container, Datenbank, Speicher, Zugangsschutz, DNS, TLS und technische Verbindungen. Fachliche Einstellungen, Provider, Modelle, API-Zugänge zu fachlichen Fremdsystemen, Benutzerrollen und App-Workflows werden ausschließlich in der App eingerichtet, sofern die App einen eigenen unterstützten Einrichtungsweg hat. Kein erzwungener Modellserver und keine wiederholte Konfiguration durch Startskripte. Technische Abhängigkeiten ohne eigene UI bleiben erhalten. Authentifizierung und bestehende persistente Daten nicht deaktivieren. Keine festen gemeinsamen Kennwörter.

Die Zuordnung der Domain und Administrator-E-Mail erfolgt über docs/one-click-profile-map.json. Aktuell ist dafür nur ein externer Helfer vorhanden; automatisches Befüllen im Insula-Dialog setzt die native Plattformintegration voraus. Keine generischen erfundenen Manifest-Variablen.

## Vollständige Prüfliste

| Nr. | Katalogcode | Tenant/Route | Sonstige Pflichtfelder | Entscheidung | Image-Blocker |
|---:|---|---|---|---|---|
| 1 | kiunit-hermes | `HERMES_WEBAPP_PUBLIC_URL` | – | App-Konfiguration entfernt: `HERMES_MODEL_BASE_URL`, `HERMES_MODEL`, `HERMES_MODEL_API_KEY`, `CRAWL4AI_MCP_URL`, `CRAWL4AI_API_TOKEN`, `KIWIX_BASE_URL` | – |
| 2 | kiunit-open-webui | `WEBUI_URL`, `WEBUI_ADMIN_EMAIL` | – | App-Konfiguration entfernt: `OLLAMA_BASE_URL` | – |
| 3 | kiunit-langflow | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 4 | kiunit-anythingllm | – | – | App-Konfiguration entfernt: `OLLAMA_BASE_PATH`, `OLLAMA_MODEL_PREF` | – |
| 5 | kiunit-autogen-studio | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 6 | kiunit-agent-zero | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 7 | kiunit-perplexica | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 8 | kiunit-paperless-ai | – | – | App-Konfiguration entfernt: `PAPERLESS_API_URL`, `PAPERLESS_API_TOKEN`, `OLLAMA_API_URL`, `OLLAMA_MODEL` | – |
| 9 | kiunit-code-server | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 10 | kiunit-contextforge | `PLATFORM_ADMIN_EMAIL`, `APP_DOMAIN` | – | Tenant-/Routing-Daten beibehalten | – |
| 11 | kiunit-filesystem-mcp | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 12 | kiunit-git-mcp | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 13 | kiunit-gitea-mcp | – | `GITEA_HOST`, `GITEA_ACCESS_TOKEN` | Technische Abhängigkeit beibehalten | – |
| 14 | kiunit-grafana-mcp | – | `GRAFANA_URL`, `GRAFANA_SERVICE_ACCOUNT_TOKEN` | Technische Abhängigkeit beibehalten | – |
| 15 | kiunit-openapi-mcp | – | `API_BASE_URL`, `OPENAPI_URL`, `MCP_OPERATION_IDS` | Technische Abhängigkeit beibehalten | – |
| 16 | kiunit-playwright-mcp | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 17 | kiunit-searxng-mcp | – | `SEARXNG_URL` | Technische Abhängigkeit beibehalten | – |
| 18 | kiunit-qdrant-mcp | – | `QDRANT_URL`, `QDRANT_API_KEY`, `COLLECTION_NAME` | Technische Abhängigkeit beibehalten | – |
| 19 | kiunit-markitdown-mcp | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 20 | kiunit-memory-mcp | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 21 | kiunit-kiwix | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 22 | kiunit-archivebox | `BASE_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 23 | kiunit-docling-serve | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 24 | kiunit-tika | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 25 | kiunit-searxng | `SEARXNG_BASE_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 26 | kiunit-changedetection | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 27 | kiunit-linkwarden | `NEXTAUTH_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 28 | kiunit-readeck | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 29 | kiunit-booklore | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 30 | kiunit-calibre-web | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 31 | kiunit-node-red | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 32 | kiunit-kestra | `KI_PUBLIC_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 33 | kiunit-olivetin | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 34 | kiunit-dagu | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 35 | kiunit-erpnext | `FRAPPE_SITE_NAME` | – | Tenant-/Routing-Daten beibehalten | – |
| 36 | kiunit-havewa | `APP_URL`, `ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 37 | kiunit-espocrm | `ESPOCRM_SITE_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 38 | kiunit-openproject | `OPENPROJECT_HOST__NAME`, `OPENPROJECT_SEED__ADMIN__USER__MAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 39 | kiunit-kimai | `ADMINMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 40 | kiunit-zammad | `ZAMMAD_FQDN` | – | Tenant-/Routing-Daten beibehalten | – |
| 41 | kiunit-glpi | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 42 | kiunit-snipe-it | `APP_URL`, `KIUNIT_ADMIN_EMAIL` | – | Vorgaben erweitert: `KIUNIT_ADMIN_USERNAME` | – |
| 43 | kiunit-easyappointments | `BASE_URL`, `KIUNIT_ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 44 | kiunit-metabase | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 45 | kiunit-limesurvey | `PUBLIC_URL`, `ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 46 | kiunit-matomo | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 47 | kiunit-libreoffice | – | – | Vorgaben erweitert: `CUSTOM_USER` | – |
| 48 | kiunit-nextcloud | `NEXTCLOUD_TRUSTED_DOMAINS` | – | Tenant-/Routing-Daten beibehalten | – |
| 49 | kiunit-paperless | `PAPERLESS_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 50 | kiunit-bookstack | `APP_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 51 | kiunit-bentopdf | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 52 | kiunit-docuseal | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 53 | kiunit-hedgedoc | `CMD_DOMAIN`, `KIUNIT_OWNER_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 54 | kiunit-drawio | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 55 | kiunit-gotenberg | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 56 | kiunit-languagetool | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 57 | kiunit-freecad | – | – | Vorgaben erweitert: `CUSTOM_USER` | – |
| 58 | kiunit-gimp | – | – | Vorgaben erweitert: `CUSTOM_USER` | – |
| 59 | kiunit-wordpress | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 60 | kiunit-mautic | `MAUTIC_SITE_URL`, `MAUTIC_ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 61 | kiunit-etherpad | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 62 | kiunit-freescout | `APP_URL`, `ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 63 | kiunit-pretix | `PRETIX_URL`, `PRETIX_ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 64 | kiunit-calnode | `KIUNIT_PUBLIC_HOSTNAME` | `KIUNIT_CALNODE_ENCRYPTION_KEY` | Technische Abhängigkeit beibehalten | – |
| 65 | kiunit-gotify | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 66 | kiunit-gitea | `GITEA__server__ROOT_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 67 | kiunit-vaultwarden | `DOMAIN` | – | Tenant-/Routing-Daten beibehalten | – |
| 68 | kiunit-uptime-kuma | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 69 | kiunit-keycloak | `KC_HOSTNAME` | – | Tenant-/Routing-Daten beibehalten | – |
| 70 | kiunit-healthchecks | `SITE_ROOT`, `SUPERUSER_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 71 | kiunit-grafana | `GF_SERVER_ROOT_URL` | – | Tenant-/Routing-Daten beibehalten | – |
| 72 | kiunit-syncthing | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 73 | kiunit-jupyterlab | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 74 | kiunit-apprise-api | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 75 | kiunit-khoj | `KHOJ_ADMIN_EMAIL`, `KHOJ_DOMAIN` | – | App-Konfiguration entfernt: `OPENAI_BASE_URL`, `KHOJ_DEFAULT_CHAT_MODEL`, `OPENAI_API_KEY` | – |
| 76 | kiunit-unstructured | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 77 | kiunit-labelstudio | `KIUNIT_PUBLIC_HOSTNAME` | – | Tenant-/Routing-Daten beibehalten | – |
| 78 | kiunit-kokoro-web | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 79 | kiunit-n8n | `N8N_PUBLIC_DOMAIN` | – | Tenant-/Routing-Daten beibehalten | – |
| 80 | kiunit-omni-tools | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 81 | kiunit-cyberchef | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 82 | kiunit-privatebin | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 83 | kiunit-ntfy | `KIUNIT_PUBLIC_HOSTNAME` | – | Tenant-/Routing-Daten beibehalten | – |
| 84 | kiunit-zotero | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 85 | kiunit-memos | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 86 | kiunit-openobserve | `KIUNIT_ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |
| 87 | kiunit-pairdrop | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 88 | kiunit-filebrowser | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 89 | kiunit-filezilla | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 90 | kiunit-bonsai-bim | – | – | Keine zwingende Doppelangabe festgestellt | Image fehlt |
| 91 | kiunit-openecraft | `OPENECRAFT_PUBLIC_DOMAIN` | – | Tenant-/Routing-Daten beibehalten | – |
| 92 | kiunit-openems | – | – | Keine zwingende Doppelangabe festgestellt | – |
| 93 | kiunit-openheatloss | – | – | Keine zwingende Doppelangabe festgestellt | Image fehlt |
| 94 | kiunit-erp-handwerk | – | – | Keine zwingende Doppelangabe festgestellt | Image fehlt |
| 95 | kiunit-opengewerk | – | – | Keine zwingende Doppelangabe festgestellt | Image fehlt |
| 96 | kiunit-carstio | – | – | Keine zwingende Doppelangabe festgestellt | Image fehlt |
| 97 | kiunit-openfront-dealership | – | `S3_ENDPOINT`, `S3_ACCESS_KEY_ID`, `S3_SECRET_ACCESS_KEY` | Vorgaben erweitert: `S3_BUCKET_NAME`, `S3_REGION` | Image fehlt |
| 98 | kiunit-ark-core | – | – | Keine zwingende Doppelangabe festgestellt | Image fehlt |
| 99 | kiunit-jitsi-meet | `JITSI_DOMAIN` | `JVB_PUBLIC_IP` | Technische Abhängigkeit beibehalten | – |
| 100 | kiunit-moodle | `MOODLE_DOMAIN`, `MOODLE_ADMIN_EMAIL` | – | Tenant-/Routing-Daten beibehalten | – |

## Offene technische Punkte

- Calnode benötigt einen kryptografischen Schlüssel in spezifischem Format; nicht durch einen unvalidierten generischen Generator ersetzen. Die vorhandene BASE_URL-Vorlage (`http:{{ENV:KIUNIT_PUBLIC_HOSTNAME}}`) wirkt fehlerhaft und muss separat gegen den Original-Container verifiziert werden.
- Label Studio nutzt HTTP-Werte für Host/CSRF in der Vorlage, obwohl HTTPS-Ingress vorgesehen ist; TLS/CSRF im Test prüfen.
- Jitsi: Medienserver-IP muss aus der tatsächlichen Netzkonfiguration stammen. Openfront: S3-Dienst und dessen Zugangsdaten sind echte Infrastrukturabhängigkeiten.
- Einige MCP-/Studio-Container installieren Pakete beim ersten Start. Offline-Betrieb erfordert vorgebaute Images oder interne Paketquellen.
- App-Login/Startassistenten, persistente Einstellungen nach Neustart, Secrets, funktionierender Ingress und tatsächliche Container-Images für alle 100 live abnehmen. Bestehende Installationen nicht automatisch umstellen.

## Herstellerdokumentation der geänderten KI-Anwendungen

- https://github.com/NousResearch/hermes-agent/blob/v1.0.4/apps/docs/content/en/user-guide/desktop.md
- https://docs.openwebui.com/getting-started/quick-start/settings/
- https://docs.anythingllm.com/installation-docker/built-in-llm
- https://github.com/clusterzx/paperless-ai/blob/main/.env.example
- https://docs.khoj.dev/get-started/setup/
