# Olivetin

Web interface for running Linux shell commands.

## Insula-Bereitstellung

Vollständige native Vorlage mit öffentlich auflösbaren, per SHA-256 fixierten Images. Eine Container- oder Cluster-Laufzeitprüfung wurde nicht durchgeführt.

1. Erforderliche Parameter in Insula ausfüllen.
2. Anwendung bereitstellen und Website/Domain zuordnen.
3. Die anwendungseigene Ersteinrichtung abschließen.

## Konfigurationsfelder

Keine zusätzlichen Pflichtparameter.

## Persistenz und Start

Alle Volumes werden explizit nur den benötigten Komponenten zugeordnet. Die geprüfte Initialisierungsstrategie steht in metadata.json.
Das OCI-Startprogramm bleibt erhalten. Compose-Befehlsargumente werden mit dem Image-Entrypoint kombiniert; ein Docker-Befehl wird nicht versehentlich als neuer Kubernetes-Entrypoint verwendet.

## Quellen und Lizenz

- Anwendung: https://github.com/olivetin/olivetin
- Compose-Quelle: https://github.com/runtipi/runtipi-appstore/blob/59bfa921600df08e6737cdf45e58f0639b195cee/apps/olivetin/docker-compose.yml
- Anwendungslizenz: AGPL-3.0 – https://raw.githubusercontent.com/olivetin/olivetin/HEAD/LICENSE
- Die Lizenz des Compose-Repositories bezeichnet nur dessen Rezeptdateien, nicht die Anwendung.
- Rezept-Attribution: Runtipi appstore contributors; Rezeptlizenz: GPL-3.0.

## MCP

Kein MCP-Server in diesem Anwendungsmanifest enthalten.
