# Nextcloud

Dateien, Freigaben, Kalender, Kontakte und die Integrationsbasis für Office im Browser.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: AGPL-3.0.
- Empfohlener Startwert: 2 CPU, 4Gi RAM, 50Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `POSTGRES_PASSWORD`, `NEXTCLOUD_ADMIN_PASSWORD`.

## Ersteinrichtung

- Mit dem generierten Adminzugang anmelden.
- Für ONLYOFFICE die freie Nextcloud-Connector-App installieren und Document-Server-URL plus JWT-Schlüssel eintragen.

## MCP

Nextcloud-MCP kann Dateien, Kalender, Kontakte und Notizen anbinden. Einrichtung und App-Passwort je Kunde erforderlich.

## Quellen

- https://github.com/nextcloud/server
- https://github.com/nextcloud/docker
- https://github.com/cbcoutinho/nextcloud-mcp-server
