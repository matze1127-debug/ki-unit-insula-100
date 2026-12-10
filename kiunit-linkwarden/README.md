# Linkwarden

Team-Lesezeichen, recherchierte Quellen und archivierte Webseiten verwalten.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| app | `ghcr.io/linkwarden/linkwarden:v2.9.3@sha256:0d9ab9dcf70aaf81fddbaf2d215a057670fff5eb01ef7cfd97b08900ffcddd1c` | 3000 · Ingress |
| database | `postgres:16-alpine@sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d` | 5432 · intern |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. NEXTAUTH_URL gemäß der Version als öffentliche Basis-URL samt /api/v1/auth konfigurieren. Das erste Konto administrativ anlegen, anschließend die Registrierung in den Anwendungseinstellungen begrenzen.
3. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `NEXTAUTH_SECRET`, `POSTGRES_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/postgresql/data` | PostgreSQL-Daten |
| `data` | `/data/data` | Gespeicherte Screenshots, PDFs und Webseiten |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** AGPL-3.0.

- Die konkrete Image-Version weist AGPL-3.0 aus; die MIT-Angabe des alten Reviewregisters wird nicht übernommen. Zum Archivieren externer Webseiten ist Internetzugang nötig; bereits gespeicherte Inhalte bleiben lokal.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/linkwarden/linkwarden](https://github.com/linkwarden/linkwarden)
- [https://github.com/linkwarden/linkwarden/blob/v2.9.3/docker-compose.yml](https://github.com/linkwarden/linkwarden/blob/v2.9.3/docker-compose.yml)
- [https://github.com/linkwarden/linkwarden/blob/v2.9.3/LICENSE](https://github.com/linkwarden/linkwarden/blob/v2.9.3/LICENSE)
- [https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/linkwarden/docker-compose.yml](https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/linkwarden/docker-compose.yml)
- [https://github.com/runtipi/runtipi-appstore/tree/59bfa921600df08e6737cdf45e58f0639b195cee/apps/linkwarden](https://github.com/runtipi/runtipi-appstore/tree/59bfa921600df08e6737cdf45e58f0639b195cee/apps/linkwarden)
