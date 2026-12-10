# Langflow

Visuelle Agenten- und KI-Workflows mit lokalem Modellanschluss, API und flowbezogenem MCP.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `langflowai/langflow:latest@sha256:9d27b8a0020b9220185abf1d521213616d0aef8fae6cc79dafbcd0fa93fead9e` | 7860 |
| database | `postgres:16-alpine@sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d` | 5432 |

## Zugang und Ersteinrichtung

- Mit LANGFLOW_SUPERUSER und dem generierten LANGFLOW_SUPERUSER_PASSWORD anmelden.
- Für den Workflow einen lokalen Ollama-/OpenAI-kompatiblen Modellknoten konfigurieren.
- Pro Installation erzeugt Insula: `POSTGRES_PASSWORD`, `LANGFLOW_SUPERUSER_PASSWORD`, `LANGFLOW_SECRET_KEY`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/app/langflow` |
| `database` | `/var/lib/postgresql/data` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Langflow veröffentlicht konfigurierte Flows als API beziehungsweise MCP. Flow und Auth/API-Key in Langflow auswählen; kein anonymes universelles Werkzeugset voreingestellt.

Planungswert: 2 CPU, 4Gi RAM, 20Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/langflow-ai/langflow
- https://docs.langflow.org/deployment-docker
- https://docs.langflow.org/api-keys-and-authentication
