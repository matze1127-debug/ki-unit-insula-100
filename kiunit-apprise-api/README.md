# Apprise API

Einheitlicher Benachrichtigungsdienst für eigene Anwendungen und konfigurierte Zustellziele.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MIT.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.

## Ersteinrichtung

- Mit admin und dem generierten KI_WEB_PASSWORD öffnen.
- Gewünschte Zustellziele mit deren Zugangsdaten konfigurieren.

## MCP

REST-API mit vorgeschaltetem Zugangsschutz. Im OpenAPI-MCP-Adapter nur ausdrücklich freigegebene Benachrichtigungsoperationen eintragen.

## Quellen

- https://github.com/caronc/apprise-api
- https://docs.linuxserver.io/images/docker-apprise-api/
- https://github.com/caronc/apprise-api

## Vorgeschalteter Zugang

Dieses Profil besitzt zusätzlich einen Caddy-Zugangsproxy. Am HTTPS-Eingang anmelden mit Benutzer `admin` und dem von Insula generierten `KI_WEB_PASSWORD`. Der interne App-Service bleibt innerhalb des Kundennetzes. Das ist eine gemeinsame Zugangsgrenze dieser Installation, kein vollständiges SSO oder ein Rollenmodell der App.

Quelle: https://caddyserver.com/docs/caddyfile/directives/basic_auth

## Geprüfter Image-Stand

Version: `v2.2.0-ls273`. Architekturen: amd64, arm64.

Registry-Manifest und OCI-Konfiguration wurden gelesen; kein Container wurde hier ausgeführt.
