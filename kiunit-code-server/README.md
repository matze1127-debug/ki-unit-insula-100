# code-server

Browser-IDE für Entwicklung, Automatisierung und kundeneigene Projekte.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MIT.
- Empfohlener Startwert: 2 CPU, 4Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `PASSWORD`.

## Ersteinrichtung

- Mit dem generierten PASSWORD anmelden.

## MCP

Dateisystem-/Git-MCP für gezielt freigegebene Projekte. Die IDE selbst ist kein MCP-Server.

## Hinweise

- Kein Host-Dateisystem und kein Docker-Socket eingebunden.

## Quellen

- https://github.com/coder/code-server
- https://docs.linuxserver.io/images/docker-code-server/
- https://github.com/modelcontextprotocol/servers
