# OpenProject Community

Projektplanung, Arbeitspakete, Gantt-Diagramme, Aufgaben und Teamzusammenarbeit.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| database | `postgres:17-alpine@sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73` | 5432 · intern |
| cache | `memcached:1.6-alpine@sha256:084fb554292d1447bc2c68b80c2331b98834514f56c866bc21a61be3c2ee376d` | 11211 · intern |
| bootstrap | `openproject/openproject:17-slim@sha256:ab00f7b66207ba98b92f8d02a420e1003bb08c74ca5f698ac5b4e79d9d5910ea` |  |
| web | `openproject/openproject:17-slim@sha256:ab00f7b66207ba98b92f8d02a420e1003bb08c74ca5f698ac5b4e79d9d5910ea` | 8080 · Ingress |
| worker | `openproject/openproject:17-slim@sha256:ab00f7b66207ba98b92f8d02a420e1003bb08c74ca5f698ac5b4e79d9d5910ea` |  |
| cron | `openproject/openproject:17-slim@sha256:ab00f7b66207ba98b92f8d02a420e1003bb08c74ca5f698ac5b4e79d9d5910ea` |  |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Bootstrap-Job mit Migration und Seed abwarten. Erst danach starten Web, Worker und Cron ihre eigentlichen Prozesse.
3. Mit admin und OPENPROJECT_SEED__ADMIN__USER__PASSWORD anmelden; Passwortwechsel beim ersten Login ausführen.
4. Für Benachrichtigungen SMTP und für externe Einladungen die gewünschten Regeln in OpenProject einrichten.
5. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `OPENPROJECT_SEED__ADMIN__USER__PASSWORD`, `POSTGRES_PASSWORD`, `SECRET_KEY_BASE`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/postgresql/data` | PostgreSQL-Daten |
| `assets` | `/var/openproject/assets` | Anhänge, Projektdateien und Bootstrap-Marker |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** GPL-3.0.

- Der Stack enthält Webserver, Worker, Cron, Seeder, PostgreSQL und Memcached. Hocuspocus und simultane gemeinsame Rich-Text-Bearbeitung sind in diesem Profil deaktiviert; normale Projektarbeit ist enthalten.
- Nur die Community-Funktionen werden aktiviert. Ein Enterprise-Token wird weder mitgeliefert noch gesetzt.
- Bei einem späteren Versionsupgrade muss der Operator den Bootstrap-Job kontrolliert erneut ausführen. Der aktuelle Insula-Renderer ersetzt abgeschlossene Jobs nicht automatisch.
- Seeder, Web, Worker und Cron teilen ein Volume. Die StorageClass/Pod-Platzierung muss gemeinsamen Zugriff ermöglichen.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/opf/openproject](https://github.com/opf/openproject)
- [https://github.com/opf/openproject-docker-compose/blob/stable/17/docker-compose.yml](https://github.com/opf/openproject-docker-compose/blob/stable/17/docker-compose.yml)
- [https://github.com/opf/openproject/blob/stable/17/docker/prod/entrypoint-slim.sh](https://github.com/opf/openproject/blob/stable/17/docker/prod/entrypoint-slim.sh)
- [https://github.com/opf/openproject/blob/stable/17/docker/prod/seeder](https://github.com/opf/openproject/blob/stable/17/docker/prod/seeder)
- [https://www.openproject.org/docs/installation-and-operations/configuration/](https://www.openproject.org/docs/installation-and-operations/configuration/)
- [https://github.com/opf/openproject/blob/stable/17/LICENSE](https://github.com/opf/openproject/blob/stable/17/LICENSE)
- [https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/openproject/docker-compose.yml](https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/openproject/docker-compose.yml)
