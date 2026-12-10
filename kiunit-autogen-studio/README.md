# AutoGen Studio

Visuelle Erstellung und Erprobung von Agententeams mit lokaler SQLite-Speicherung.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `python:3.12-bookworm@sha256:5f0cc9bc924d72614831d2b1575de5d7c4114609a0d42ca60dfc2f0abca10dd6` | 8081 |

## Zugang und Ersteinrichtung

- Portalzugang verwenden, Team erstellen und einen lokalen OpenAI-kompatiblen Model Client konfigurieren.
- Pro Installation erzeugt Insula: `KIUNIT_WEB_PASSWORD`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Der vorgeschaltete Webzugang verlangt `KIUNIT_WEB_USER` und das generierte `KIUNIT_WEB_PASSWORD`, auch während der Ersteinrichtung. Nur den app-Service veröffentlichen. Ein internes Backend nicht direkt über eine zweite Route freigeben.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `packages` | `/opt/kiunit-packages` |
| `data` | `/data` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## Paketbereitstellung

Das geprüfte Standard-Runtime-Image installiert die exakt genannten Pakete beim ersten Start in das persistente Paketvolume. Kein eigener Image-Build ist erforderlich. Der erste Start benötigt Zugriff auf den Paketindex; spätere Starts verwenden den vorbereiteten Datenbestand. Abhängigkeiten sind dadurch noch nicht als vollständiger Offline-Lockfile eingefroren.
- `autogenstudio==0.4.2.2` (pip).

## MCP / API

Kein nativer MCP-Server für diese Anwendung behauptet.

## Betrieb

- Die Studio-Paketversion ist MIT; das übergeordnete Repository unterscheidet Dokumentations- und Codelizenzen.
- Agenten führen freigegebene Werkzeuge innerhalb dieses Containers aus; kein Host-Docker-Socket wird eingebunden.

Planungswert: 2 CPU, 4Gi RAM, 15Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/microsoft/autogen/tree/main/python/packages/autogen-studio
- https://pypi.org/project/autogenstudio/0.4.2.2/
