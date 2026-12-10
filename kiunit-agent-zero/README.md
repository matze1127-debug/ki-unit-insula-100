# Agent Zero

Agenten-Arbeitsplatz mit Browseroberfläche und persistenten eigenen Dateien innerhalb des App-Containers.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `agent0ai/agent-zero:latest@sha256:0490714bf25bf481ea50d59ead21acec04344cee410a86b4e159908cb92ed8a2` | 80 |

## Zugang und Ersteinrichtung

- Geschützten Portalzugang verwenden und in Agent Zero den lokalen Modellanbieter mit Modell-ID hinterlegen.
- Die App arbeitet mit ihrem eigenen persistenten Benutzerverzeichnis; zusätzliche Kundendaten gezielt importieren.
- Pro Installation erzeugt Insula: `KIUNIT_WEB_PASSWORD`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Der vorgeschaltete Webzugang verlangt `KIUNIT_WEB_USER` und das generierte `KIUNIT_WEB_PASSWORD`, auch während der Ersteinrichtung. Nur den app-Service veröffentlichen. Ein internes Backend nicht direkt über eine zweite Route freigeben.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/a0/usr` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Agent Zero kann als MCP-Client freigegebene Werkzeuge einbinden. Der Katalogeintrag veröffentlicht keinen ungeschützten MCP-Werkzeugserver.

## Betrieb

- Nur der Webport wird veröffentlicht. Die im Upstream-Image zusätzlich vorhandenen SSH-/Hilfsports bekommen keine Insula-Route.
- Das Original-Initialisierungsskript bleibt erhalten. Kein Host-Docker-Socket und keine zusätzlichen Host-Verzeichnisse sind eingebunden.
- Der vorgelagerte Portalzugang schützt auch die erstmalige Einrichtung; die Agent-Zero-eigenen Authentifizierungseinstellungen können zusätzlich gesetzt werden.

Planungswert: 2 CPU, 4Gi RAM, 30Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/agent0ai/agent-zero
- https://github.com/agent0ai/agent-zero/blob/main/docker/run/Dockerfile
- https://github.com/agent0ai/agent-zero/blob/main/docs/setup/vps-deployment.md
