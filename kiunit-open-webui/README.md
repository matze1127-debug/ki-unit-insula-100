# Open WebUI

Open WebUI verbindet die Weboberfläche mit dem im Formular angegebenen lokalen Ollama-Dienst. Das Image enthält keine LLM-Modellgewichte. Cloud-OpenAI-Verbindungen sind in dieser Vorlage deaktiviert und können später gezielt eingerichtet werden.

## Einrichtung

1. Den Hostnamen in Insula wählen und die dazu passende `WEBUI_URL`, `WEBUI_ADMIN_EMAIL` sowie `OLLAMA_BASE_URL` setzen. Die Ollama-URL zeigt auf den realen Kubernetes-Service der Modellinstanz, nicht auf `localhost` oder `host.docker.internal`.
2. Das von Insula generierte `WEBUI_ADMIN_PASSWORD` abrufen. Auf einer frischen Datenbank erzeugt Open WebUI daraus den ersten Administrator. Die öffentliche Registrierung ist abgeschaltet.
3. Bei erneuter Bereitstellung dieselben Secrets und denselben Datenbestand verwenden. Die Bootstrap-Variablen setzen das Passwort eines bestehenden Administrators nicht automatisch zurück.

`/app/backend/data` wird persistent eingebunden. Darin liegen Benutzer, Chats, Dokumente, SQLite-Daten und Laufzeitkonfiguration. Das Standardimage startet upstream als root; diese Vorlage erzwingt keinen ungetesteten alternativen UID-Modus.

## Offline und MCP

Lokaler Chat benötigt einen vorbereiteten Modellserver. Für Dokumentensuche benötigte Embedding-Modelle und Reranker vor der Trennung vom Internet bereitstellen. Erst danach `OFFLINE_MODE=true` setzen und Chat sowie Dokumentensuche ohne Internet testen.

Remote-MCP- und OpenAPI-Werkzeuge werden in der administrativen Werkzeugkonfiguration verbunden. Die offizielle [Tool-Dokumentation](https://docs.openwebui.com/features/extensibility/mcp/) beschreibt unterstützte Transporte und Authentifizierung. Crawl4AI stellt native SSE bereit; dessen OpenAPI-Endpunkt oder ein Transportgateway verwenden, falls die konfigurierte Open-WebUI-Verbindung Streamable HTTP erwartet. Ein SSE-Endpunkt wird nicht als Streamable-HTTP-Endpunkt ausgegeben.

## Lizenz und Prüfstand

Open WebUI ist die vom Nutzer ausdrücklich freigegebene Ausnahme von der reinen OSS-Auswahl. Die [aktuellen Branding-Bedingungen](https://github.com/open-webui/open-webui/blob/v0.13.5/LICENSE) gelten insbesondere für White-Label-/OEM-Angebote. Diese Vorlage entfernt keine Markenhinweise.

Image-Tag und Manifest-Digest sind am 04.12.2026 geprüft. Die Admin-Initialisierung folgt der [offiziellen ENV-Referenz](https://docs.openwebui.com/reference/env-configuration/). Kein Docker-/Kubernetes-Laufzeittest verfügbar; auf der Appliance Anmeldung, Modellzugriff, Benutzerrollen und Dokumentensuche abnehmen.
