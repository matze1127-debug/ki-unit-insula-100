# Ntfy

Push notifications to phone or desktop using HTTP PUT/POST, with Android app, CLI and web app, similar to Pushover and Gotify.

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

- Anwendung: https://github.com/binwiederhier/ntfy
- Compose-Quelle: https://github.com/runtipi/runtipi-appstore/blob/59bfa921600df08e6737cdf45e58f0639b195cee/apps/ntfy/docker-compose.yml
- Anwendungslizenz: Apache-2.0 – https://raw.githubusercontent.com/binwiederhier/ntfy/HEAD/LICENSE
- Die Lizenz des Compose-Repositories bezeichnet nur dessen Rezeptdateien, nicht die Anwendung.
- Rezept-Attribution: Runtipi appstore contributors; Rezeptlizenz: GPL-3.0.

## MCP

Kein MCP-Server in diesem Anwendungsmanifest enthalten.
