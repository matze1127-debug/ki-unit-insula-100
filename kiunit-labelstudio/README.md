# Label Studio

Label Studio is an open-source data labeling and annotation platform for text, images, audio, video and time-series data, with ML-assisted pre-labeling — the standard tool for building training datasets.

## Insula-Bereitstellung

Vollständige native Vorlage mit öffentlich auflösbaren, per SHA-256 fixierten Images. Eine Container- oder Cluster-Laufzeitprüfung wurde nicht durchgeführt.

1. Erforderliche Parameter in Insula ausfüllen.
2. Anwendung bereitstellen und Website/Domain zuordnen.
3. Die anwendungseigene Ersteinrichtung abschließen.

## Konfigurationsfelder

- **KIUNIT_PUBLIC_HOSTNAME**: Vollständiger DNS-Name ohne https:// und ohne Pfad. Dieselbe Domain anschließend in Insula dieser Anwendung zuordnen. Pflichtfeld.

## Persistenz und Start

Alle Volumes werden explizit nur den benötigten Komponenten zugeordnet. Die geprüfte Initialisierungsstrategie steht in metadata.json.
Das OCI-Startprogramm bleibt erhalten. Compose-Befehlsargumente werden mit dem Image-Entrypoint kombiniert; ein Docker-Befehl wird nicht versehentlich als neuer Kubernetes-Entrypoint verwendet.

## Quellen und Lizenz

- Anwendung: https://github.com/humansignal/label-studio
- Compose-Quelle: https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/labelstudio/docker-compose.yml
- Anwendungslizenz: Apache-2.0 – https://raw.githubusercontent.com/HumanSignal/label-studio/HEAD/LICENSE
- Die Lizenz des Compose-Repositories bezeichnet nur dessen Rezeptdateien, nicht die Anwendung.
- Rezept-Attribution: Dokploy contributors; Rezeptlizenz: MIT.

## MCP

Kein MCP-Server in diesem Anwendungsmanifest enthalten.
