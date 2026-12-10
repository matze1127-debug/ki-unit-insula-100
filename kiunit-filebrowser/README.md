# File Browser

Filebrowser is a standalone file manager for uploading, deleting, previewing, renaming, and editing files, with support for multiple users, each with their own directory.

## Insula-Bereitstellung

Vollständige native Vorlage mit öffentlich auflösbaren, per SHA-256 fixierten Images. Eine Container- oder Cluster-Laufzeitprüfung wurde nicht durchgeführt.

1. Erforderliche Parameter in Insula ausfüllen.
2. Anwendung bereitstellen und Website/Domain zuordnen.
3. Die anwendungseigene Ersteinrichtung abschließen.

## Konfigurationsfelder

Keine zusätzlichen Pflichtparameter.

## Anwendungsspezifische Hinweise

- Die Dateiverwaltung ist direkt unter der Insula-Domain erreichbar. Ersten Administratorzugang anhand der Startausgabe der eingebundenen Filebrowser-Version einrichten und Dateien danach über die Weboberfläche hochladen.

## Persistenz und Start

Alle Volumes werden explizit nur den benötigten Komponenten zugeordnet. Die geprüfte Initialisierungsstrategie steht in metadata.json.
Das OCI-Startprogramm bleibt erhalten. Compose-Befehlsargumente werden mit dem Image-Entrypoint kombiniert; ein Docker-Befehl wird nicht versehentlich als neuer Kubernetes-Entrypoint verwendet.

## Quellen und Lizenz

- Anwendung: https://github.com/filebrowser/filebrowser
- Compose-Quelle: https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/filebrowser/docker-compose.yml
- Anwendungslizenz: Apache-2.0 – https://raw.githubusercontent.com/filebrowser/filebrowser/HEAD/LICENSE
- Die Lizenz des Compose-Repositories bezeichnet nur dessen Rezeptdateien, nicht die Anwendung.
- Rezept-Attribution: Dokploy contributors; Rezeptlizenz: MIT.

## MCP

Kein MCP-Server in diesem Anwendungsmanifest enthalten.
