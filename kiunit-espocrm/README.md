# EspoCRM

Kunden, Kontakte, Vertriebschancen und Aufgaben für Vertrieb und Service.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: AGPL-3.0.
- Empfohlener Startwert: 1 CPU, 3Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `MARIADB_PASSWORD`, `MARIADB_ROOT_PASSWORD`, `ESPOCRM_ADMIN_PASSWORD`.

## Ersteinrichtung

- Mit dem generierten Administratorzugang anmelden.
- Für Hermes einen separaten API-Benutzer mit passenden Rollen anlegen.

## MCP

REST-API mit API-Key eines separaten CRM-Benutzers.

## Quellen

- https://github.com/espocrm/espocrm
- https://docs.espocrm.com/administration/docker/installation/
- https://docs.espocrm.com/development/api/
