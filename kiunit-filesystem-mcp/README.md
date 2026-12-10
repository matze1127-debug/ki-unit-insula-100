# Filesystem MCP

Authentifizierte MCP-Dateiwerkzeuge für ein eigens zugewiesenes persistentes Arbeitsverzeichnis.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Eigenständiges MCP-Integrationsmodul. **Lizenz:** MIT/Apache-2.0 laut Übergangslizenz des MCP-Projekts.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `node:24-bookworm@sha256:cc20f01f0ea153efb1ec65804424f45637920784bba93874171d228c386fcb5f` | 3001 |

## Zugang und Ersteinrichtung

- Hermes am authentifizierten /mcp-Endpunkt verbinden und mit dem bereitgestellten /workspace-Verzeichnis arbeiten.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `packages` | `/opt/kiunit-packages` |
| `workspace` | `/workspace` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## Paketbereitstellung

Das geprüfte Standard-Runtime-Image installiert die exakt genannten Pakete beim ersten Start in das persistente Paketvolume. Kein eigener Image-Build ist erforderlich. Der erste Start benötigt Zugriff auf den Paketindex; spätere Starts verwenden den vorbereiteten Datenbestand. Abhängigkeiten sind dadurch noch nicht als vollständiger Offline-Lockfile eingefroren.
- `@modelcontextprotocol/server-filesystem==2.4.1` (npm).

## MCP / API

Offizieller MCP-Referenzserver für Dateisystemwerkzeuge; die HTTP-Variante verlangt ausdrücklich das feste erlaubte Verzeichnis /workspace.

Hermes-Konfiguration nach dem Bereitstellen (URL und Secret als Umgebungswerte hinterlegen):

```yaml
mcp_servers:
  filesystem_mcp:
    url: ${KIUNIT_MCP_URL}
    headers:
      Authorization: Bearer ${KIUNIT_MCP_TOKEN}
    connect_timeout: 60
```

`KIUNIT_MCP_URL` ist `https://<App-Hostname>/mcp`; `KIUNIT_MCP_TOKEN` ist der generierte `MCP_ACCESS_TOKEN`. Der Client spricht mit dem fertigen HTTP-Dienst und benötigt keinen Docker-Socket.

## Betrieb

- Nur das eigens zugewiesene PVC ist freigegeben. Keine Hostwurzel, kein Docker-Socket und kein fremdes App-Volume werden eingebunden.
- Lesen und Schreiben sind innerhalb dieses Arbeitsverzeichnisses möglich; Datenzugriff bleibt auf den Deployment-Arbeitsbereich beschränkt.

Planungswert: 1 CPU, 1Gi RAM, 20Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem
- https://www.npmjs.com/package/@modelcontextprotocol/server-filesystem/v/2.4.1
