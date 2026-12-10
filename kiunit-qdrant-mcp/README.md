# Qdrant MCP

MCP-Suche in einer vorhandenen Qdrant-Collection mit lokalem Embedding-Modell.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Eigenständiges MCP-Integrationsmodul. **Lizenz:** Apache-2.0.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `python:3.12-bookworm@sha256:5f0cc9bc924d72614831d2b1575de5d7c4114609a0d42ca60dfc2f0abca10dd6` | 8000 |

## Zugang und Ersteinrichtung

- Qdrant-Verbindung, Collection und dazu passendes Embedding-Modell hinterlegen.
- Hermes am authentifizierten /mcp-Endpunkt verbinden. Der Standardzugriff ist lesend.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `packages` | `/opt/kiunit-packages` |
| `cache` | `/data/cache` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## Paketbereitstellung

Das geprüfte Standard-Runtime-Image installiert die exakt genannten Pakete beim ersten Start in das persistente Paketvolume. Kein eigener Image-Build ist erforderlich. Der erste Start benötigt Zugriff auf den Paketindex; spätere Starts verwenden den vorbereiteten Datenbestand. Abhängigkeiten sind dadurch noch nicht als vollständiger Offline-Lockfile eingefroren.
- `mcp-server-qdrant==0.8.1` (pip).
- `mcp==1.26.0` (pip).

## MCP / API

Offizieller Qdrant-MCP-Server unter /mcp; lesender Zugriff auf die ausdrücklich konfigurierte Collection.

Hermes-Konfiguration nach dem Bereitstellen (URL und Secret als Umgebungswerte hinterlegen):

```yaml
mcp_servers:
  qdrant_mcp:
    url: ${KIUNIT_MCP_URL}
    headers:
      Authorization: Bearer ${KIUNIT_MCP_TOKEN}
    connect_timeout: 60
```

`KIUNIT_MCP_URL` ist `https://<App-Hostname>/mcp`; `KIUNIT_MCP_TOKEN` ist der generierte `MCP_ACCESS_TOKEN`. Der Client spricht mit dem fertigen HTTP-Dienst und benötigt keinen Docker-Socket.

## Betrieb

- Keine zweite Qdrant-Datenbank: dieser Eintrag stellt ausschließlich den Konnektor bereit.
- Der gepinnte Release verwendet die älteren FASTMCP_SERVER_HOST/PORT-Namen. Eine kompatible MCP-SDK-Version ist zusätzlich festgelegt.
- Der erste Embedding-Download benötigt Netzwerk oder vorbereiteten persistenten Cache; das Modell muss zur vorhandenen Collection passen.

Planungswert: 2 CPU, 3Gi RAM, 10Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/qdrant/mcp-server-qdrant
- https://pypi.org/project/mcp-server-qdrant/0.8.1/
