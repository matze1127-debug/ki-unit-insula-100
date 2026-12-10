# PrivateBin

Verschlüsselte Textfreigaben mit Ablaufzeit und optionalem Einmalabruf.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: Zlib.
- Empfohlener Startwert: 1 CPU, 1Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.

## Ersteinrichtung

- Text im Browser eintragen; Schlüssel verbleibt im Linkfragment.
- Eine geeignete Ablaufzeit wählen.

## MCP

Kein geprüfter MCP-Server in diesem Paket.

## Quellen

- https://github.com/PrivateBin/PrivateBin
- https://github.com/PrivateBin/docker-nginx-fpm-alpine

## Vorgeschalteter Zugang

Dieses Profil besitzt zusätzlich einen Caddy-Zugangsproxy. Am HTTPS-Eingang anmelden mit Benutzer `admin` und dem von Insula generierten `KI_WEB_PASSWORD`. Der interne App-Service bleibt innerhalb des Kundennetzes. Das ist eine gemeinsame Zugangsgrenze dieser Installation, kein vollständiges SSO oder ein Rollenmodell der App.

Quelle: https://caddyserver.com/docs/caddyfile/directives/basic_auth
