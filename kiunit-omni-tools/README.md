# Omni-Tools

Collection of powerful web-based tools for everyday tasks (coding, manipulating images/videos, PDFs or crunching numbers...).

## Insula-Bereitstellung

Vollständige native Vorlage mit öffentlich auflösbaren, per SHA-256 fixierten Images. Eine Container- oder Cluster-Laufzeitprüfung wurde nicht durchgeführt.

1. Erforderliche Parameter in Insula ausfüllen.
2. Anwendung bereitstellen und Website/Domain zuordnen.
3. Die anwendungseigene Ersteinrichtung abschließen.

## Konfigurationsfelder

Keine zusätzlichen Pflichtparameter.

## Persistenz und Start

Alle Volumes werden explizit nur den benötigten Komponenten zugeordnet. Die Vorlage benötigt kein persistentes Volume.
Das OCI-Startprogramm bleibt erhalten. Compose-Befehlsargumente werden mit dem Image-Entrypoint kombiniert; ein Docker-Befehl wird nicht versehentlich als neuer Kubernetes-Entrypoint verwendet.

## Quellen und Lizenz

- Anwendung: https://github.com/iib0011/omni-tools
- Compose-Quelle: https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/omni-tools/docker-compose.yml
- Anwendungslizenz: MIT – https://raw.githubusercontent.com/iib0011/omni-tools/HEAD/LICENSE
- Die Lizenz des Compose-Repositories bezeichnet nur dessen Rezeptdateien, nicht die Anwendung.
- Rezept-Attribution: Dokploy contributors; Rezeptlizenz: MIT.

## MCP

Kein MCP-Server in diesem Anwendungsmanifest enthalten.
