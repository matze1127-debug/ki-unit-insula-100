# Kimai

Zeiterfassung, Projekte, Kunden, Auswertungen und Abrechnungsvorbereitung.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: AGPL-3.0.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `MARIADB_PASSWORD`, `MARIADB_ROOT_PASSWORD`, `APP_SECRET`, `ADMINPASS`.

## Ersteinrichtung

- Mit Benutzer admin und dem generierten ADMINPASS anmelden.

## MCP

Kimai REST-API mit eigenem API-Token; konkrete Rechte des Benutzers gelten.

## Quellen

- https://github.com/kimai/kimai
- https://www.kimai.org/documentation/docker.html
- https://www.kimai.org/documentation/rest-api.html
