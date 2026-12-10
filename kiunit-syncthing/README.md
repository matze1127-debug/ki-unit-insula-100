# Syncthing

Dateien zwischen ausdrücklich freigegebenen Geräten synchronisieren.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MPL-2.0.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 30Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.

## Ersteinrichtung

- Mit admin und dem generierten KI_WEB_PASSWORD öffnen.
- Zusätzlich in Syncthing einen GUI-Benutzer und ein Passwort setzen.
- Eigene Geräte per Geräte-ID koppeln und Ordner unter /data1 beziehungsweise /data2 freigeben.

## MCP

Kein geprüfter MCP-Server in diesem Paket.

## Hinweise

- Keine Host- oder öffentlichen Synchronisationsports. Internet-Gegenstellen nutzen die von Syncthing vorgesehenen ausgehenden Verbindungen/Relays; direkte Standortverbindungen benötigen passende Netzwerkfreigaben.

## Quellen

- https://github.com/syncthing/syncthing
- https://docs.linuxserver.io/images/docker-syncthing/

## Vorgeschalteter Zugang

Dieses Profil besitzt zusätzlich einen Caddy-Zugangsproxy. Am HTTPS-Eingang anmelden mit Benutzer `admin` und dem von Insula generierten `KI_WEB_PASSWORD`. Der interne App-Service bleibt innerhalb des Kundennetzes. Das ist eine gemeinsame Zugangsgrenze dieser Installation, kein vollständiges SSO oder ein Rollenmodell der App.

Quelle: https://caddyserver.com/docs/caddyfile/directives/basic_auth

## Geprüfter Image-Stand

Version: `v2.1.7-ls238`. Architekturen: amd64, arm64.

Registry-Manifest und OCI-Konfiguration wurden gelesen; kein Container wurde hier ausgeführt.
