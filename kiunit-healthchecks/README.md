# Healthchecks

Fehlende Cronjobs, Backups und wiederkehrende Arbeitsläufe erkennen.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: BSD-3-Clause.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `SECRET_KEY`, `SUPERUSER_PASSWORD`.

## Ersteinrichtung

- Mit SUPERUSER_EMAIL und dem generierten SUPERUSER_PASSWORD anmelden.
- Für Jobs eigene Ping-URLs anlegen und gegebenenfalls SMTP konfigurieren.

## MCP

HTTP-API und einzelne Ping-URLs; einen eigenen Projekt-API-Schlüssel verwenden.

## Quellen

- https://github.com/healthchecks/healthchecks
- https://docs.linuxserver.io/images/docker-healthchecks/
- https://healthchecks.io/docs/api/

## Geprüfter Image-Stand

Version: `v5.0.3-ls374`. Architekturen: amd64, arm64.

Registry-Manifest und OCI-Konfiguration wurden gelesen; kein Container wurde hier ausgeführt.
