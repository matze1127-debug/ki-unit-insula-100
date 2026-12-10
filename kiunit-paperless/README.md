# Paperless-ngx

Dokumentenarchiv mit OCR, Volltextsuche, Tags, Korrespondenten und automatischem Posteingang.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: GPL-3.0.
- Empfohlener Startwert: 2 CPU, 4Gi RAM, 30Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `POSTGRES_PASSWORD`, `PAPERLESS_SECRET_KEY`, `PAPERLESS_ADMIN_PASSWORD`.

## Ersteinrichtung

- Mit PAPERLESS_ADMIN_USER und dem generierten PAPERLESS_ADMIN_PASSWORD anmelden.
- Für Hermes einen eigenen App-Benutzer und API-Token mit den benötigten Dokumentrechten anlegen.

## MCP

API-Anbindung mit Token pro Kunde; passender MCP-Anschluss im Integrationsverzeichnis.

## Quellen

- https://github.com/paperless-ngx/paperless-ngx
- https://docs.paperless-ngx.com/configuration/
- https://docs.paperless-ngx.com/api/
