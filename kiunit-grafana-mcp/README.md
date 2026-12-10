# Grafana MCP

Offizieller MCP-Dienst für den Zugriff von Hermes auf ein konfiguriertes Grafana.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: Apache-2.0.
- Empfohlener Startwert: 1 CPU, 1Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `MCP_GRAFANA_SERVER_TOKEN`.

## Ersteinrichtung

- Admin: Grafana-Servicekonto und Token einmalig konfigurieren.
- Hermes verbindet sich mit http://<Deployment-Service>:8000/mcp und sendet den generierten MCP_GRAFANA_SERVER_TOKEN als Bearer-Token.

## MCP

MCP Streamable HTTP unter /mcp, separater Caller-Token; App-Servicekonto bestimmt die tatsächlichen Grafana-Rechte.

## Quellen

- https://github.com/grafana/mcp-grafana
- https://github.com/grafana/mcp-grafana
- https://github.com/grafana/mcp-grafana
