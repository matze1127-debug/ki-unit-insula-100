# MarkItDown MCP

Datei- und Webinhalte über MCP in Markdown umwandeln, damit Hermes sie weiterverarbeiten kann.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Eigenständiges MCP-Integrationsmodul. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `python:3.12-bookworm@sha256:5f0cc9bc924d72614831d2b1575de5d7c4114609a0d42ca60dfc2f0abca10dd6` | 3001 |

## Zugang und Ersteinrichtung

- Hermes am geschützten /mcp-Endpunkt verbinden.
- Eine berechtigte HTTP-/HTTPS-Quelle oder eine im eigenen /data/files-Volume vorhandene Datei zur Konvertierung angeben.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `packages` | `/opt/kiunit-packages` |
| `files` | `/data/files` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## Paketbereitstellung

Das geprüfte Standard-Runtime-Image installiert die exakt genannten Pakete beim ersten Start in das persistente Paketvolume. Kein eigener Image-Build ist erforderlich. Der erste Start benötigt Zugriff auf den Paketindex; spätere Starts verwenden den vorbereiteten Datenbestand. Abhängigkeiten sind dadurch noch nicht als vollständiger Offline-Lockfile eingefroren.
- `markitdown-mcp==0.0.1a9` (pip).

## MCP / API

Offizielles Microsoft-MarkItDown-MCP-Paket mit convert_to_markdown über Streamable HTTP /mcp.

Hermes-Konfiguration nach dem Bereitstellen (URL und Secret als Umgebungswerte hinterlegen):

```yaml
mcp_servers:
  markitdown_mcp:
    url: ${KIUNIT_MCP_URL}
    headers:
      Authorization: Bearer ${KIUNIT_MCP_TOKEN}
    connect_timeout: 60
```

`KIUNIT_MCP_URL` ist `https://<App-Hostname>/mcp`; `KIUNIT_MCP_TOKEN` ist der generierte `MCP_ACCESS_TOKEN`. Der Client spricht mit dem fertigen HTTP-Dienst und benötigt keinen Docker-Socket.

## Betrieb

- Dateipfade bezeichnen Dateien im Konvertercontainer, nicht beliebige Dateien auf der Appliance oder im Hermes-Container.
- OCR und optionale multimodale/Audio-Funktionen können zusätzliche Modelle, Bibliotheken oder Anbieterkonfiguration benötigen; die Basisvorlage ist für die nativen Dokument-/HTML-Konverter ausgelegt.

Planungswert: 2 CPU, 2Gi RAM, 10Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp
- https://pypi.org/project/markitdown-mcp/0.0.1a9/
