# HaVeWa Hausverwaltung

Immobilien, Einheiten, Mietverträge, Zahlungen und Betriebskosten mit lokalem Datenbestand verwalten.

**Status:** native Insula-Manifestdefinition. Schema und Konfiguration sind statisch geprüft; ein Live-Deployment auf deiner Installation ist noch nicht erfolgt.

## Bereitstellung

| Komponente | Festgelegtes Image | Interner Port |
|---|---|---|
| app | `ghcr.io/fgilde/hausverwaltung:0.4.6@sha256:0c56110ccba0b59682d17a66676bfea5f5ec5c73e753d76f4518a9bd90c0b0f8` | 3000 |
| postgresql | `postgres:16-alpine` | 5432 |

## Einrichtung

1. APP_URL auf die tatsächliche HTTPS-Domain und ADMIN_EMAIL auf die E-Mail des ersten Administrators setzen. ADMIN_PASSWORD wird von Insula automatisch erzeugt.
2. Deployment starten. Datenbankinitialisierung, Prisma-Migration und Bootstrap abwarten; App kann währenddessen neu starten.
3. Anmelden, Firmen-/Objektdaten einrichten und eine Datei hochladen. Persistenz und Sicherung durch Wiederherstellung einer Testkopie prüfen.
4. Optional OIDC_ISSUER, OIDC_CLIENT_ID und OIDC_CLIENT_SECRET passend zum zentralen Identity Provider konfigurieren.

## Persistenz

| Volumenschlüssel | Containerpfad | Inhalt |
|---|---|---|
| `storage` | `/app/storage` | Dokumente und hochgeladene Dateien |
| `database` | `/var/lib/postgresql/data` | PostgreSQL-Daten |

## MCP / KI-Anbindung

**Status: `native`.** Das hier gepinnte HaVeWa **v0.4.6** enthält bereits einen MCP-Server unter `/api/mcp`. Er verwendet zustandsloses Streamable HTTP/JSON-RPC; ein zusätzlicher MCP-Adapter ist dafür nicht erforderlich.

Unter **Einstellungen → AI & API** einen persönlichen API-Token für das vorgesehene Konto erstellen und die dort angezeigte MCP-URL übernehmen. Hermes sendet den Token als `Authorization: Bearer …`; die passende Vorlage liegt unter [integrations/hermes-connectors/havewa.yaml](../integrations/hermes-connectors/havewa.yaml). Tokens sind an den Mandanten gebunden. Schreibaktionen benötigen eine schreibberechtigte Rolle, Konfigurationsaktionen Adminrechte. GET/SSE ist bei diesem zustandslosen Endpunkt nicht vorgesehen.

Belegt am ausgelieferten Quellstand: [README v0.4.6](https://github.com/fgilde/hausverwaltung/blob/v0.4.6/README.md) und [MCP-Implementierung v0.4.6](https://github.com/fgilde/hausverwaltung/blob/v0.4.6/src/app/api/mcp/route.ts). Ein Live-Verbindungstest auf der Zielappliance steht noch aus.

## Betriebs- und Lizenzhinweise

Lizenz der Anwendung: **AGPL-3.0-only**.

- Der HaVeWa-Tag und der Multiarch-Digest wurden am 2026-12-04 direkt aus GHCR gelesen (amd64/arm64). PostgreSQL folgt dem dokumentierten 16-alpine-Channel.
- Das Image führt Prisma-Migrationen und einen idempotenten Bootstrap beim Start aus. ADMIN_EMAIL und ADMIN_PASSWORD werden nur für ein leeres System verwendet; ein späterer ENV-Wechsel ändert kein bestehendes Kennwort.
- SEED_DEMO=false verhindert das Anlegen der öffentlichen Demo-Zugänge. App- und Datenbankdaten gemeinsam sichern; AUTH_SECRET dauerhaft beibehalten.
- Der offizielle Dockerfile setzt keinen USER. Das Manifest erzwingt deshalb keine unbelegte Nonroot-Konfiguration. Eine Instanz und ein Replikat verwenden; parallele Migrationen vermeiden.
- OIDC ist optional. Ein vorhandener Portal-Login allein stellt noch keine automatische SSO-Konfiguration in HaVeWa her.

Die Ressourcenwerte im Manifest sind Planungswerte für einen ersten Betrieb. Last, Dateigrößen und gleichzeitige Nutzung bestimmen die tatsächliche Ausstattung. Sicherungen müssen alle aufgeführten persistenten Daten einschließen.

## Primärquellen

- [https://github.com/fgilde/hausverwaltung](https://github.com/fgilde/hausverwaltung)
- [https://github.com/fgilde/hausverwaltung/blob/main/docker-compose.registry.yml](https://github.com/fgilde/hausverwaltung/blob/main/docker-compose.registry.yml)
- [https://github.com/fgilde/hausverwaltung/blob/main/Dockerfile](https://github.com/fgilde/hausverwaltung/blob/main/Dockerfile)
- [https://github.com/fgilde/hausverwaltung/blob/main/prisma/bootstrap.ts](https://github.com/fgilde/hausverwaltung/blob/main/prisma/bootstrap.ts)
- [https://github.com/fgilde/hausverwaltung/releases/tag/v0.4.6](https://github.com/fgilde/hausverwaltung/releases/tag/v0.4.6)

## Automatischer Erstzugang

ADMIN_PASSWORD wird für den ersten Start individuell von Insula erzeugt. Den gespeicherten Wert in den Deployment-Einstellungen auslesen; er ist kein hartcodiertes Standardpasswort.
