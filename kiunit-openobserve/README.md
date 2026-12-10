# Openobserve

OpenObserve (O2) is a cloud-native observability platform that unifies logs, metrics, and traces into one solution. 

## Insula-Bereitstellung

Vollständige native Vorlage mit öffentlich auflösbaren, per SHA-256 fixierten Images. Eine Container- oder Cluster-Laufzeitprüfung wurde nicht durchgeführt.

1. Erforderliche Parameter in Insula ausfüllen.
2. Anwendung bereitstellen und Website/Domain zuordnen.
3. Die anwendungseigene Ersteinrichtung abschließen.

## Konfigurationsfelder

- **KIUNIT_ADMIN_EMAIL**: Wert aus der ursprünglichen Compose-Konfiguration. Vor dem Start passend zur Installation setzen. Pflichtfeld.

## Persistenz und Start

Alle Volumes werden explizit nur den benötigten Komponenten zugeordnet. Die geprüfte Initialisierungsstrategie steht in metadata.json.
Das OCI-Startprogramm bleibt erhalten. Compose-Befehlsargumente werden mit dem Image-Entrypoint kombiniert; ein Docker-Befehl wird nicht versehentlich als neuer Kubernetes-Entrypoint verwendet.

## Quellen und Lizenz

- Anwendung: https://github.com/openobserve/openobserve
- Compose-Quelle: https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/openobserve/docker-compose.yml
- Anwendungslizenz: AGPL-3.0 – https://raw.githubusercontent.com/openobserve/openobserve/HEAD/LICENSE
- Die Lizenz des Compose-Repositories bezeichnet nur dessen Rezeptdateien, nicht die Anwendung.
- Rezept-Attribution: Dokploy contributors; Rezeptlizenz: MIT.

## MCP

Kein MCP-Server in diesem Anwendungsmanifest enthalten.
