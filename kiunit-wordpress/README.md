# WordPress

Firmenwebseiten, Blogs und ein erweiterbares Content-Management-System.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: GPL-2.0.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `MARIADB_PASSWORD`, `MARIADB_ROOT_PASSWORD`.

## Ersteinrichtung

- Einrichtungsdialog der App beim ersten Öffnen abschließen.

## MCP

Offizieller WordPress MCP Adapter als zusätzliches Plugin; nur freigegebene Abilities bereitstellen.

## Quellen

- https://github.com/WordPress/WordPress
- https://hub.docker.com/_/wordpress
- https://github.com/WordPress/mcp-adapter
