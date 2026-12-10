# HedgeDoc Team-Notizen

Gemeinsame Markdown-Notizen, Protokolle, Dokumentation und Präsentationen mit lokalem Datenbestand und automatisch angelegtem Erstkonto.

**Status:** native Insula-Manifestdefinition. Schema und Konfiguration sind statisch geprüft; ein Live-Deployment auf deiner Installation ist noch nicht erfolgt.

## Bereitstellung

| Komponente | Festgelegtes Image | Interner Port |
|---|---|---|
| web | `quay.io/hedgedoc/hedgedoc:1.12.3@sha256:9e5b57ef05b476d2e849042d7915872410a667380c1c29231ff17456e78897a2` | 3000 |
| postgresql | `postgres:17-alpine@sha256:f9cf3e1f0066f0eb0c48707d864f0ac5941e9ff454a072077d97a4d278d07d73` | 5432 |

## Einrichtung

1. CMD_DOMAIN und KIUNIT_OWNER_EMAIL setzen; Domain muss dem HTTPS-Ingress entsprechen.
2. Deployment starten. Migration und Erstkonto werden automatisch angelegt; das generierte KIUNIT_OWNER_PASSWORD in Insula auslesen.
3. Mit der E-Mail anmelden, eine private Notiz erstellen, einen berechtigten zweiten Nutzer einrichten und gemeinsames Bearbeiten prüfen.
4. Für weitere Beschäftigte den gewünschten SSO-Anbieter oder die offizielle Benutzerverwaltung konfigurieren. Die offene Selbstregistrierung bleibt deaktiviert.

## Persistenz

| Volumenschlüssel | Containerpfad | Inhalt |
|---|---|---|
| `uploads` | `/hedgedoc/public/uploads` | Hochgeladene Bilder und Dateien |
| `database` | `/var/lib/postgresql/data` | PostgreSQL-Notizen, Konten und Berechtigungen |

## MCP / KI-Anbindung

**Status: `file-workflow`.** Markdown-Exporte und freigegebene Anhänge können über einen separaten Datei-/Wissens-MCP verarbeitet werden. Dieser Entry installiert keinen behaupteten nativen HedgeDoc-MCP-Server; direkte Notiz-API-Adapter müssen Sitzungen und Dokumentberechtigungen respektieren.

## Betriebs- und Lizenzhinweise

Lizenz der Anwendung: **AGPL-3.0**.

- Der offizielle Quay-Tag 1.12.3 samt Multiarch-Digest wurde direkt aus der Quay-API geprüft. PostgreSQL17 wird mit dem am Prüftag aufgelösten Digest des 17-alpine-Channels festgelegt.
- Registrierung, Gastkonten und anonyme Änderungen sind deaktiviert. Der Wrapper startet die offizielle Datenbankmigration und wartet anschließend auf die User-Tabelle. Das Erstkonto wird wie im offiziellen manage_users über das User-Modell angelegt; dessen Passwort-Hook hasht das generierte Kennwort. Bestehende Konten behalten ihr Passwort.
- HedgeDoc1 hat kein mit einer klassischen Unternehmenssuite vergleichbares Administratorkonto. Das Erstkonto besitzt seine Dokumente; Notizberechtigungen und Zugänge müssen bewusst vergeben werden. Weitere Konten über SSO oder das dokumentierte manage_users-Werkzeug verwalten.
- Eine Instanz und ein Replikat verwenden. Der offizielle Entrypoint richtet Upload-Rechte ein und startet die Anwendung anschließend als hedgedoc-Benutzer. Kein Root-/GPU-Zugriff außerhalb des Containers.
- CMD_USECDN=false dient lokalem Betrieb. Externe Bilder, eingebettete Inhalte, Links und Authentifizierungsanbieter benötigen weiterhin die jeweils angegebenen Ziele.
- WebSockets und HTTPS sind nötig. Domain und Protokollparameter müssen zum Insula-Ingress passen. Uploads und PostgreSQL gemeinsam sichern; Session-Secret stabil halten.

Die Ressourcenwerte im Manifest sind Planungswerte für einen ersten Betrieb. Last, Dateigrößen und gleichzeitige Nutzung bestimmen die tatsächliche Ausstattung. Sicherungen müssen alle aufgeführten persistenten Daten einschließen.

## Primärquellen

- [https://github.com/hedgedoc/hedgedoc/tree/1.12.3](https://github.com/hedgedoc/hedgedoc/tree/1.12.3)
- [https://github.com/hedgedoc/container](https://github.com/hedgedoc/container)
- [https://github.com/hedgedoc/container/blob/master/resources/docker-entrypoint.sh](https://github.com/hedgedoc/container/blob/master/resources/docker-entrypoint.sh)
- [https://github.com/hedgedoc/hedgedoc/blob/1.12.3/bin/manage_users](https://github.com/hedgedoc/hedgedoc/blob/1.12.3/bin/manage_users)
- [https://github.com/hedgedoc/hedgedoc/blob/1.12.3/lib/models/user.js](https://github.com/hedgedoc/hedgedoc/blob/1.12.3/lib/models/user.js)
- [https://docs.hedgedoc.org/setup/docker/](https://docs.hedgedoc.org/setup/docker/)
- [https://docs.hedgedoc.org/configuration/](https://docs.hedgedoc.org/configuration/)
- [https://docs.hedgedoc.org/](https://docs.hedgedoc.org/)
