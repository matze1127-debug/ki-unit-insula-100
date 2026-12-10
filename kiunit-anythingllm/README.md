# AnythingLLM

Lokaler Dokumentenchat mit Arbeitsbereichen, integrierter SQLite-/LanceDB-Speicherung und MCP-Client.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `mintplexlabs/anythingllm:latest@sha256:98da7eaf1dcac3bc684556c340eeec69a056dc6d0133795d65c0189a5332e42a` | 3001 |

## Zugang und Ersteinrichtung

- Mit dem generierten AUTH_TOKEN anmelden, Workspace erstellen und Dokumente hochladen.
- Der lokale Ollama-Endpunkt und die Modell-ID werden im Angebot hinterlegt; kein externer Modell-API-Key ist nötig.
- Pro Installation erzeugt Insula: `AUTH_TOKEN`, `JWT_SECRET`, `SIG_KEY`, `SIG_SALT`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/app/server/storage` |
| `collector` | `/app/collector/hotdir` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

AnythingLLM enthält einen MCP-Client; freigegebene MCP-Server in der App konfigurieren. Dieser Eintrag behauptet keinen eigenen universellen MCP-Server.

## Betrieb

- Die Konfigurationsdatei wird vor dem Originalstart persistent verknüpft; App-Daten, Vektoren und hochgeladene Dokumente liegen im Datenvolume.
- Erstes Laden des lokalen Embedding-Modells benötigt Netzwerkzugriff oder vorbereiteten Modellcache. Browser-Scraping ist von den Chromium-/Sandboxbedingungen der Appliance abhängig; kein SYS_ADMIN oder Docker-Socket wird freigegeben.

Planungswert: 2 CPU, 4Gi RAM, 30Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/mintplex-labs/anything-llm
- https://github.com/mintplex-labs/anything-llm/blob/master/docker/.env.example
- https://github.com/mintplex-labs/anything-llm/blob/master/docker/docker-entrypoint.sh
