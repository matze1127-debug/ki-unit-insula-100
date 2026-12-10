# SearXNG Recherche MCP

MCP-Recherchewerkzeuge für eine vorhandene SearXNG-Instanz und das Lesen freigegebener öffentlicher Webseiten.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Eigenständiges MCP-Integrationsmodul. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `node:24-bookworm@sha256:cc20f01f0ea153efb1ec65804424f45637920784bba93874171d228c386fcb5f` | 8080 |

## Zugang und Ersteinrichtung

- Eine SearXNG-Instanz mit aktiviertem JSON-Ausgabeformat hinterlegen. Bei Portal-Basic-Auth die Zugangsdaten URL-kodiert in SEARXNG_URL aufnehmen.
- Hermes am authentifizierten /mcp-Endpunkt verbinden; Serverclients benötigen keinen Browser-Origin.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `packages` | `/opt/kiunit-packages` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## Paketbereitstellung

Das geprüfte Standard-Runtime-Image installiert die exakt genannten Pakete beim ersten Start in das persistente Paketvolume. Kein eigener Image-Build ist erforderlich. Der erste Start benötigt Zugriff auf den Paketindex; spätere Starts verwenden den vorbereiteten Datenbestand. Abhängigkeiten sind dadurch noch nicht als vollständiger Offline-Lockfile eingefroren.
- `mcp-searxng==2.12.0` (npm).

## MCP / API

Community-MCP-Server unter MIT, natives Streamable HTTP /mcp mit aktivierter statischer Authentifizierung.

Hermes-Konfiguration nach dem Bereitstellen (URL und Secret als Umgebungswerte hinterlegen):

```yaml
mcp_servers:
  searxng_mcp:
    url: ${KIUNIT_MCP_URL}
    headers:
      Authorization: Bearer ${KIUNIT_MCP_TOKEN}
    connect_timeout: 60
```

`KIUNIT_MCP_URL` ist `https://<App-Hostname>/mcp`; `KIUNIT_MCP_TOKEN` ist der generierte `MCP_ACCESS_TOKEN`. Der Client spricht mit dem fertigen HTTP-Dienst und benötigt keinen Docker-Socket.

## Betrieb

- Dies ist der Recherchekonnektor, keine zweite SearXNG-Installation.
- Öffentliche Websuche benötigt Internet. Das Abrufen privater/interner URLs ist standardmäßig deaktiviert.
- Zusätzlich zum vorgeschalteten Bearer-Proxy ist die native statische MCP-Authentifizierung aktiv.

Planungswert: 1 CPU, 1Gi RAM, 5Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/ihor-sokoliuk/mcp-searxng
- https://github.com/ihor-sokoliuk/mcp-searxng/blob/main/docs/configuration.md
- https://www.npmjs.com/package/mcp-searxng/v/2.12.0
