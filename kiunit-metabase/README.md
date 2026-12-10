# Metabase Open Source

Berichte, Kennzahlen, Abfragen und Dashboards für Unternehmensdaten.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: AGPL-3.0.
- Empfohlener Startwert: 2 CPU, 4Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `POSTGRES_PASSWORD`.

## Ersteinrichtung

- Einrichtungsdialog der App beim ersten Öffnen abschließen.

## MCP

API-Adapter mit eingeschränktem Servicekonto; Geschäftsdaten nur über berechtigte Fragen/Datenbanken freigeben.

## Quellen

- https://github.com/metabase/metabase
- https://www.metabase.com/docs/latest/installation-and-operation/running-metabase-on-docker
- https://www.metabase.com/docs/latest/api
