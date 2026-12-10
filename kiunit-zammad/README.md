# Zammad

Mehrkanal-Helpdesk mit Tickets, Kundendaten, Wissensartikeln und Teamprozessen.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| database | `postgres:17-alpine@sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73` | 5432 · intern |
| cache | `valkey/valkey:8.1-alpine@sha256:9971099af41c36e887aabdfe22b80c0fe45df949163dfc9cb434febc57cfc3fc` | 6379 · intern |
| memcache | `memcached:1.6-alpine@sha256:084fb554292d1447bc2c68b80c2331b98834514f56c866bc21a61be3c2ee376d` | 11211 · intern |
| init | `ghcr.io/zammad/zammad:7.3.1-0000@sha256:46921a3fdbcd9be8171d98347ff314892f354eee6fcde8bd11245d63200ddbf3` |  |
| rails | `ghcr.io/zammad/zammad:7.3.1-0000@sha256:46921a3fdbcd9be8171d98347ff314892f354eee6fcde8bd11245d63200ddbf3` | 3000 · intern |
| websocket | `ghcr.io/zammad/zammad:7.3.1-0000@sha256:46921a3fdbcd9be8171d98347ff314892f354eee6fcde8bd11245d63200ddbf3` | 6042 · intern |
| scheduler | `ghcr.io/zammad/zammad:7.3.1-0000@sha256:46921a3fdbcd9be8171d98347ff314892f354eee6fcde8bd11245d63200ddbf3` |  |
| nginx | `ghcr.io/zammad/zammad:7.3.1-0000@sha256:46921a3fdbcd9be8171d98347ff314892f354eee6fcde8bd11245d63200ddbf3` | 8080 · Ingress |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Der Init-Job migriert und seedet die Datenbank. Die offiziellen Rollen warten auf den abgeschlossenen Zammad-Schemazustand; Nginx wartet zusätzlich auf den Railsserver.
3. Den Erstinstallationsassistenten administrativ öffnen, das erste Administratorkonto anlegen und die Organisationsdaten setzen. Danach Mailkanäle und Mitarbeiter aktivieren.
4. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `POSTGRES_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/postgresql/data` | PostgreSQL-Daten |
| `cache` | `/data` | Persistente Warteschlangen-/Cache-Daten |
| `storage` | `/opt/zammad/storage` | Ticketanhänge und dateibasierter Storage |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** AGPL-3.0.

- Enthalten sind acht Rollen: PostgreSQL, Valkey, Memcached, Init-Job, Rails, WebSocket, Scheduler und Nginx. Der Upstream-Entrypoint wurde auf nicht benötigte Root-/chown-Schritte geprüft; das gepinnte Image startet mit seinem Benutzer 1000.
- Elasticsearch ist mit der von upstream unterstützten Option deaktiviert. Erweiterte Volltextsuche, insbesondere in Anhängen, ist damit eingeschränkt; eine proprietäre Elasticsearch-Distribution wird nicht stillschweigend mitgeliefert.
- Der Init-Job muss bei einem späteren Upgrade erneut ausgeführt werden. Gemeinsamer Zugriff der App-Rollen auf das Storage-PVC muss durch StorageClass bzw. Pod-Platzierung möglich sein.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/zammad/zammad](https://github.com/zammad/zammad)
- [https://github.com/zammad/zammad-docker-compose/blob/master/docker-compose.yml](https://github.com/zammad/zammad-docker-compose/blob/master/docker-compose.yml)
- [https://github.com/zammad/zammad/blob/7.3.1/bin/docker-entrypoint](https://github.com/zammad/zammad/blob/7.3.1/bin/docker-entrypoint)
- [https://docs.zammad.org/en/latest/install/docker-compose.html](https://docs.zammad.org/en/latest/install/docker-compose.html)
- [https://docs.zammad.org/en/latest/install/elasticsearch.html](https://docs.zammad.org/en/latest/install/elasticsearch.html)
- [https://github.com/zammad/zammad/blob/7.3.1/LICENSE](https://github.com/zammad/zammad/blob/7.3.1/LICENSE)
