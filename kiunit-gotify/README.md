# Gotify

Lokale Push-Benachrichtigungen für Systeme, Abläufe und Anwendungen.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MIT.
- Empfohlener Startwert: 1 CPU, 1Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `GOTIFY_DEFAULTUSER_PASS`.

## Ersteinrichtung

- Mit dem generierten Administratorzugang anmelden. Je sendender App einen eigenen Token anlegen.

## MCP

REST-API für Benachrichtigungen. Senden benötigt einen eigenen App-Token.

## Quellen

- https://github.com/gotify/server
- https://gotify.net/docs/install
- https://gotify.net/docs/pushmsg
