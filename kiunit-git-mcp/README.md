# Git Workspace MCP

MCP-Werkzeuge für ein lokales persistentes Git-Arbeitsrepository: Status, Unterschiede, Verlauf und Änderungen.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Eigenständiges MCP-Integrationsmodul. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `python:3.12-bookworm@sha256:5f0cc9bc924d72614831d2b1575de5d7c4114609a0d42ca60dfc2f0abca10dd6` | 3001 |

## Zugang und Ersteinrichtung

- Hermes am geschützten /mcp-Endpunkt verbinden.
- Der erste Start initialisiert ein leeres lokales Repository. Bestehende Projektdateien bei Bedarf gezielt in /data/repository importieren.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `packages` | `/opt/kiunit-packages` |
| `data` | `/data` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## Paketbereitstellung

Das geprüfte Standard-Runtime-Image installiert die exakt genannten Pakete beim ersten Start in das persistente Paketvolume. Kein eigener Image-Build ist erforderlich. Der erste Start benötigt Zugriff auf den Paketindex; spätere Starts verwenden den vorbereiteten Datenbestand. Abhängigkeiten sind dadurch noch nicht als vollständiger Offline-Lockfile eingefroren.
- `mcp-server-git==2026.11.27` (pip).

## MCP / API

Offizieller Git-MCP-Referenzserver, Release mit nativem Streamable HTTP unter /mcp.

Hermes-Konfiguration nach dem Bereitstellen (URL und Secret als Umgebungswerte hinterlegen):

```yaml
mcp_servers:
  git_mcp:
    url: ${KIUNIT_MCP_URL}
    headers:
      Authorization: Bearer ${KIUNIT_MCP_TOKEN}
    connect_timeout: 60
```

`KIUNIT_MCP_URL` ist `https://<App-Hostname>/mcp`; `KIUNIT_MCP_TOKEN` ist der generierte `MCP_ACCESS_TOKEN`. Der Client spricht mit dem fertigen HTTP-Dienst und benötigt keinen Docker-Socket.

## Betrieb

- Das Modul arbeitet mit seinem lokalen Repository. Gitea-Issues und Pull Requests gehören zum getrennten Gitea-MCP-Modul.
- Das Python-bookworm-Image stammt von buildpack-deps und enthält Git. Die persistente lokale Commit-Identität kann je Kundenprojekt angepasst werden.

Planungswert: 1 CPU, 1Gi RAM, 20Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/modelcontextprotocol/servers/tree/main/src/git
- https://pypi.org/project/mcp-server-git/2026.11.27/
- https://github.com/docker-library/python/blob/master/3.12/bookworm/Dockerfile
