# Grafana Open Source

Dashboards für Betrieb, Kennzahlen, Messwerte und Beobachtbarkeit.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: AGPL-3.0.
- Empfohlener Startwert: 1 CPU, 1Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `GF_SECURITY_ADMIN_PASSWORD`.

## Ersteinrichtung

- Mit dem generierten Adminzugang anmelden und Datenquellen verbinden.

## MCP

Offizieller Grafana MCP-Server; eigener Service-Account-Token mit benötigten Dashboard-/Datenquellenrechten.

## Quellen

- https://github.com/grafana/grafana
- https://grafana.com/docs/grafana/latest/setup-grafana/installation/docker/
- https://github.com/grafana/mcp-grafana
