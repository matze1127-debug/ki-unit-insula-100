# OpenAPI MCP Adapter

Ein begrenzter, authentifizierter MCP-Zugang zu einer vorhandenen OpenAPI-3-Schnittstelle pro Kundeninstanz.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MIT; FastMCP und Abhaengigkeiten behalten ihre freien Lizenzen.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `MCP_TOKEN`.

## Ersteinrichtung

- Ziel-API, ihr tatsaechliches OpenAPI-3-JSON-Schema, benoetigte operationIds und den dazu berechtigten App-Token eintragen.
- Hermes mit https://<Adapter-Domain>/mcp verbinden und den von Insula generierten MCP_TOKEN als Bearer-Token verwenden.

## MCP

Eigener MIT-MCP-Server unter /mcp mit getrenntem Caller-Token, expliziter Operationsliste und lesendem Standardzugriff auf OpenAPI3.

## Hinweise

- Es ist kein eigener Image-Build oder manuelles Anlegen einer Python-Umgebung erforderlich. Beim ersten Start werden die exakt festgelegten Python-Pakete in das eigene persistente Volume installiert; dafuer ist Paketnetzwerkzugriff erforderlich.
- Ein Adapter gehoert zu genau einer Zielinstanz. GET/HEAD und die ausdrueckliche Operationsliste begrenzen die verfuegbaren Werkzeuge. Schreiboperationen sind in diesem Standardprofil ausgeschaltet.
- MCP_TOKEN schuetzt den Adapter; API_TOKEN wird ausschliesslich an die konfigurierte Ziel-API gesendet. Der Client-Token wird nicht als App-Token weitergereicht.
- Das Schema muss OpenAPI3-JSON sein und dieselbe Origin wie die API haben. Swagger2, JSON-RPC, GraphQL und beliebige Fremdreferenzen werden nicht automatisch umgewandelt.
- Nach einer Aenderung der API oder ihrer operationIds muss das Operationsprofil passend zur App-Version angepasst werden. Eine API-only-Zuordnung anderer Produkte wird dadurch nicht pauschal zu einer getesteten Integration.

## Quellen

- https://insula-unternehmens-katalog.augustinuswe-0114.chatgpt.site/integrations/openapi-mcp/server.py
- https://insula-unternehmens-katalog.augustinuswe-0114.chatgpt.site/integrations/openapi-mcp/README.md
- https://insula-unternehmens-katalog.augustinuswe-0114.chatgpt.site/integrations/openapi-mcp/server.py
- https://gofastmcp.com/docs/integrations/openapi
