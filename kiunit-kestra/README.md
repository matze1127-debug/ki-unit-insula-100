# Kestra Open Source

Workflow- und Datenprozess-Orchestrierung mit Weboberfläche, persistentem PostgreSQL und der freien vollständigen Plugin-Ausgabe.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: Apache-2.0.
- Empfohlener Startwert: 4 CPU, 6Gi RAM, 20Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `POSTGRES_PASSWORD`, `KI_WEB_PASSWORD`.

## Ersteinrichtung

- Öffentliche HTTPS-Adresse angeben.
- Das Portal mit admin und dem generierten KI_WEB_PASSWORD öffnen.
- Einen Workflow anlegen; externe Dienste mit eigenen berechtigten Zugangsdaten konfigurieren.

## MCP

Kestra-API und Workflow-Integrationen sind vorhanden; einen MCP-Weg anhand der eingesetzten Plugin-Version gesondert aktivieren. Kein vorkonfigurierter MCP-Endpunkt in diesem Profil.

## Hinweise

- Das öffentliche Portal ist durch generierte HTTP-Basic-Zugangsdaten geschützt. Dahinter läuft die freie Ausgabe; keine Enterprise-Lizenz wird benötigt.
- Interner Verwaltungsport 8081 und Docker-Socket werden nicht veröffentlicht. Für lokale Skripte einen Process-Runner wählen; Docker-Runner benötigen zusätzliche Operator-Infrastruktur.
- Der Prozess führt die normalen PostgreSQL-Migrationen aus; bei noch nicht bereiter Datenbank startet Kubernetes den Prozess erneut. Kein garantierter Startzeitpunkt wird behauptet.
- Dies ist eine einzelne Instanz mit einem gemeinsamen Portalzugang, kein hochverfügbarer Cluster und kein Enterprise-Rollenmodell.

## Quellen

- https://github.com/kestra-io/kestra
- https://kestra.io/docs/installation/docker-compose
- https://kestra.io/docs/installation/docker-compose

## Image und Herkunft

- database: `postgres:16-alpine@sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d`
- app: `kestra/kestra:v2.1.0@sha256:8c147902ddba73aa0937664325f5634746ee77dab413b31c427e166c5a339b93`
- gateway: `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0`

- https://github.com/kestra-io/kestra/tree/v2.1.0
- https://github.com/kestra-io/kestra/blob/v2.1.0/docker-compose.yml
