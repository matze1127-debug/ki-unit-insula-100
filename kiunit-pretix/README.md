# pretix Community

Veranstaltungen, Anmeldungen, Tickets, Teilnehmerverwaltung und Check-in für Firmenveranstaltungen.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| database | `postgres:16-alpine@sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d` | 5432 · intern |
| cache | `valkey/valkey:8.1-alpine@sha256:9971099af41c36e887aabdfe22b80c0fe45df949163dfc9cb434febc57cfc3fc` | 6379 · intern |
| bootstrap | `pretix/standalone:stable@sha256:ac1331d28ebc5038307529fbd3ca220b5ac8c8206c9cf2d608b78784c655a106` |  |
| app | `pretix/standalone:stable@sha256:ac1331d28ebc5038307529fbd3ca220b5ac8c8206c9cf2d608b78784c655a106` | 80 · Ingress |
| periodic | `pretix/standalone:stable@sha256:ac1331d28ebc5038307529fbd3ca220b5ac8c8206c9cf2d608b78784c655a106` |  |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Der Bootstrap schreibt die persistente Konfiguration, migriert die Datenbank und legt das erste Administratorkonto an. Mit PRETIX_ADMIN_EMAIL und PRETIX_ADMIN_PASSWORD anmelden.
3. Organisator und Veranstaltung anlegen. Vor produktiven Anmeldungen den SMTP-Abschnitt in /etc/pretix/pretix.cfg einrichten und Ticket-/Bestätigungsmails prüfen.
4. Der offizielle all-Modus führt Web und Taskworker aus; der zusätzliche Periodic-Job erledigt regelmäßige Aufräum- und Fristaufgaben.
5. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `POSTGRES_PASSWORD`, `PRETIX_ADMIN_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/postgresql/data` | PostgreSQL-Daten |
| `cache` | `/data` | Persistente Warteschlangen-/Cache-Daten |
| `data` | `/data` | Tickets, Medien, Logs, Instanzschlüssel und Bootstrap-Marker |
| `config` | `/etc/pretix` | pretix.cfg mit Instanz- und Mailkonfiguration |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** AGPL-3.0.

- Die freie Standalone-Distribution enthält keine zugebuchten kommerziellen Plugins. Externe Zahlungen und E-Mail-Zustellung sind bewusst kundenspezifische Konfiguration.
- Die Vorlage startet ohne periodischen Wechselkursdownload. Für Veranstaltungen mit mehreren Währungen die erforderliche Kursversorgung gezielt aktivieren.
- Die Konfigurationsroutine erhält weitere vorhandene Abschnitte, beispielsweise mail. Ein Update erfordert erneuten kontrollierten Bootstrap; ein bestehendes Administratorkonto wird nicht zurückgesetzt.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/pretix/pretix](https://github.com/pretix/pretix)
- [https://docs.pretix.eu/self-hosting/installation/docker_smallscale/](https://docs.pretix.eu/self-hosting/installation/docker_smallscale/)
- [https://docs.pretix.eu/self-hosting/config/](https://docs.pretix.eu/self-hosting/config/)
- [https://github.com/pretix/pretix/blob/master/deployment/docker/pretix.bash](https://github.com/pretix/pretix/blob/master/deployment/docker/pretix.bash)
- [https://github.com/pretix/pretix/blob/master/src/pretix/base/models/auth.py](https://github.com/pretix/pretix/blob/master/src/pretix/base/models/auth.py)
- [https://github.com/pretix/pretix/blob/master/LICENSE](https://github.com/pretix/pretix/blob/master/LICENSE)
