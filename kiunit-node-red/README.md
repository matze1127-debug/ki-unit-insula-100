# Node-RED Automatisierung

Node-RED ist der Apache-2.0-lizenzierte Workflowbaustein dieses Katalogs. Editor, Admin-API und HTTP-In-Endpunkte sind bereits beim ersten Start abgesichert. Zusätzliche Nodes können später gezielt ausgewählt werden.

## Zugang und Flows

`NODE_RED_ADMIN_USER` ist standardmäßig `operator`; Insula erzeugt `NODE_RED_ADMIN_PASSWORD` und den separaten `NODE_RED_CREDENTIAL_SECRET`. Der Startcode berechnet einen Bcrypt-Hash und lädt die verwaltete Datei `/data/kiunit-settings.js` über den originalen Image-Entrypoint.

`adminAuth` schützt den Editor. HTTP-In-Flows sind separat durch `httpNodeAuth` geschützt; aufrufende Geräte, Hermes-Werkzeuge oder APIs müssen ihre Basic-Auth-Zugangsdaten über HTTPS senden. Falls ein externer Webhook-Anbieter keine Basic-Auth unterstützt, einen gezielt verifizierenden Eingang entwerfen, statt die ganze Instanz zu öffnen.

## Persistenz

Das native Image verwendet UID 1000. `/data` enthält Flows, verschlüsselte Credentials und hinzugefügte Nodes. PVC und `NODE_RED_CREDENTIAL_SECRET` gemeinsam sichern und bei Updates erhalten. `kiunit-settings.js` wird vom Katalog verwaltet und beim nächsten Start neu geschrieben; eigene zusätzliche Runtime-Einstellungen müssen in dieser Vorlage bewusst ergänzt werden.

## MCP

Das Basisimage enthält keinen aktivierten offiziellen MCP-Server. Kleine, authentifizierte HTTP-Flows können über einen geprüften OpenAPI-/MCP-Adapter als begrenzte Werkzeuge für Hermes bereitgestellt werden. Community-MCP-Nodes sind mögliche spätere Erweiterungen, werden aber ohne Versions-, Lizenz- und Authprüfung nicht automatisch installiert. Diese Metadaten unterscheiden eine vorbereitete API-Anbindung von einem bereits laufenden nativen MCP-Server.

## Quellen und Prüfung

[Docker-Betrieb](https://nodered.org/docs/getting-started/docker), [Editor- und HTTP-Authentifizierung](https://nodered.org/docs/user-guide/runtime/securing-node-red), [Lizenz](https://nodered.org/about/license/).

Tag und Digest geprüft am 04.12.2026. Kein Docker-/Kubernetes-Laufzeittest verfügbar. Abnahme: Erststart, Editor-Anmeldung, HTTP-In-Auth, Testflow, Neustart sowie Entschlüsselung gespeicherter Test-Credentials.
