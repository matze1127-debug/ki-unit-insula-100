# Vaultwarden

Passwort- und Geheimnisverwaltung mit kompatiblen Bitwarden-Clients.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: AGPL-3.0.
- Empfohlener Startwert: 1 CPU, 1Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `ADMIN_TOKEN`.

## Ersteinrichtung

- /admin mit dem generierten ADMIN_TOKEN öffnen.
- Benutzer gezielt einladen; öffentliche Registrierung bleibt aus. SMTP für E-Mail-Einladungen konfigurieren.

## MCP

Kein pauschaler Passwortzugriff für Hermes vorkonfiguriert. Geheimnisse gezielt über App-Zugangswerte bereitstellen.

## Quellen

- https://github.com/dani-garcia/vaultwarden
- https://github.com/dani-garcia/vaultwarden/wiki
