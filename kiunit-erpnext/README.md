# ERPNext Komplett – Buchhaltung, ERP, Lager und Fertigung

ERP mit integrierter Finanz- und Anlagenbuchhaltung, Einkauf, Vertrieb, Lager, Fertigung und Projekten; der vorhandene Stack erzeugt eine ERPNext-Site und ein individuelles Administratorkennwort.

**Achtung: Frappe HR ist im Standardimage `frappe/erpnext:v16.62.0` nicht enthalten.** Fuer einen echten One-Click-Eintrag `ERPNext + Frappe HR` muss vorab das kombinierte Image in `erpnext-hrms-image/` gebaut, signiert, in einer Container-Registry bereitgestellt, per unveraenderlichem Digest im Manifest eingesetzt und durch einen Bootstrap-Test um `hrms` ergaenzt werden. Finanzbuchhaltung braucht keinen solchen Zusatzbau.

**Status:** native Insula-Manifestdefinition. Schema und Konfiguration sind statisch geprüft; ein Live-Deployment auf deiner Installation ist noch nicht erfolgt.

## Bereitstellung

| Komponente | Festgelegtes Image | Interner Port |
|---|---|---|
| frontend | `frappe/erpnext:v16.62.0@sha256:419d63c0d5f1b48fe748b4ba4e135b6255e458729dd17de16546e3c6743e741e` | 8080 |
| backend | `frappe/erpnext:v16.62.0@sha256:419d63c0d5f1b48fe748b4ba4e135b6255e458729dd17de16546e3c6743e741e` | 8000 |
| websocket | `frappe/erpnext:v16.62.0@sha256:419d63c0d5f1b48fe748b4ba4e135b6255e458729dd17de16546e3c6743e741e` | 9000 |
| worker-short | `frappe/erpnext:v16.62.0@sha256:419d63c0d5f1b48fe748b4ba4e135b6255e458729dd17de16546e3c6743e741e` | kein Webport |
| worker-long | `frappe/erpnext:v16.62.0@sha256:419d63c0d5f1b48fe748b4ba4e135b6255e458729dd17de16546e3c6743e741e` | kein Webport |
| scheduler | `frappe/erpnext:v16.62.0@sha256:419d63c0d5f1b48fe748b4ba4e135b6255e458729dd17de16546e3c6743e741e` | kein Webport |
| bootstrap | `frappe/erpnext:v16.62.0@sha256:419d63c0d5f1b48fe748b4ba4e135b6255e458729dd17de16546e3c6743e741e` | kein Webport |
| mariadb | `mariadb:11.8.6@sha256:78a5047d3ba33975f183f183c2464cc7f1eab13ec8667e57cc9a5821d6da7577` | 3306 |
| redis-cache | `redis:8.6-alpine@sha256:91c71f9ea78fa3fe268ff832a985c48e592244f707993773f8b3e1b244ac1137` | 6379 |
| redis-queue | `redis:8.6-alpine@sha256:91c71f9ea78fa3fe268ff832a985c48e592244f707993773f8b3e1b244ac1137` | 6379 |

## Einrichtung

1. In Insula eine HTTPS-Domain und mindestens 2 CPU / 6 GiB RAM / 20 GiB Speicher für den gesamten Stack wählen; FRAPPE_SITE_NAME exakt auf diesen DNS-Namen setzen. Ein Replikat verwenden.
2. Deployment starten. Datenbank, Redis und Bootstrap laufen automatisch; der erste Start kann mehrere Minuten dauern. Der Job muss Completed erreichen, bevor die wartenden Rollen starten.
3. In den gespeicherten Insula-Deployment-Einstellungen FRAPPE_ADMIN_PASSWORD auslesen. Auf der Instanz mit dem Benutzernamen Administrator anmelden. Das Kennwort wird automatisch individuell erzeugt und erscheint nicht als überschreibbares Formularfeld.
4. Im ERPNext-Assistenten die realen Unternehmensdaten, Zeitzone, Währung und den passenden Kontenrahmen festlegen. Danach persönliche Benutzer mit passenden Rollen anlegen und die benötigten Module konfigurieren.
5. Eine Firma, einen Testartikel und einen nicht produktiven Beleg anlegen; Hintergrundjobs, Dateiupload und Wiederanmeldung prüfen. Datenbank und Sites gemeinsam sichern und in einer getrennten Testinstanz wiederherstellen, bevor der Administrator das Modul für weitere Nutzer freigibt.

## Persistenz

| Volumenschlüssel | Containerpfad | Inhalt |
|---|---|---|
| `sites` | `/home/frappe/frappe-bench/sites` | Site-Konfiguration, private/öffentliche Uploads, Assets-Link und Bootstrap-Marker |
| `logs` | `/home/frappe/frappe-bench/logs` | Frappe-Protokolle der Anwendungsrollen |
| `database` | `/var/lib/mysql` | MariaDB-Daten und standortspezifische Datenbanken |
| `queue` | `/data` | Persistente Redis-Warteschlange mit AOF |

## MCP / KI-Anbindung

**Status: `api-adapter`.** Die offizielle Frappe REST-/RPC-API kann über einen separat installierten MCP-Adapter angebunden werden. Dafür einen eigenen ERPNext-API-Benutzer mit minimalen Rollen und API-Key/Secret verwenden; Buchungen, Zahlungen und Löschvorgänge nur gezielt freigeben. Dieses Manifest installiert keinen ungeprüften Community-MCP-Server.

## Betriebs- und Lizenzhinweise

Lizenz der Anwendung: **ERPNext GPL-3.0; Frappe MIT; MariaDB GPL-2.0; Redis AGPL-3.0-Lizenzoption**.

- Vollständiger nativer Stack mit zehn Komponenten: Frontend, Backend, WebSocket, zwei Worker, Scheduler, Bootstrap-Job, MariaDB und zwei Redis-Dienste. Keine Demo-Daten und keine festen Standardkennwörter.
- Drei Image-Tags samt Multiarch-Digests wurden am 2026-12-04 direkt aus Docker Hub gelesen. Der ERPNext-OCI-Config wurde ebenfalls geprüft: USER frappe, WORKDIR /home/frappe/frappe-bench, ENTRYPOINT /usr/local/bin/entrypoint.sh, CMD start.sh. x86 ist das vorgesehene KI-Unit-Ziel; ein ARM64-Manifest existiert, wurde hier aber nicht gestartet.
- ERPNext GPLv3, Frappe MIT, MariaDB GPLv2. Für Redis 8 wird ausdrücklich die angebotene AGPLv3-Option gewählt; weder RSAL noch SSPL sind die Grundlage dieses Pakets. Alle Komponenten dieses Eintrags haben eine Open-Source-Lizenzoption.
- Der Bootstrap wartet mit authentifizierten Verbindungen auf MariaDB und Redis, schreibt die globale Frappe-Konfiguration, installiert ERPNext in eine neue Site und legt Administrator an. Bei vorhandener Site wird weder gelöscht noch erzwungen neu erstellt und kein bestehendes Kennwort zurückgesetzt. Eine beschädigte Teilinstallation wird zur manuellen Reparatur angehalten.
- Die Service-Rollen warten auf den erfolgreichen Bootstrap-Marker. Der offizielle Image-Entrypoint zur Assets-Verknüpfung wird im Bootstrap ausdrücklich ausgeführt; die übrigen Rollen starten nach der Freigabe direkt, damit mehrere Pods nicht gleichzeitig denselben Assets-Link entfernen.
- Native Insula-Jobs haben drei Wiederholungsversuche (backoffLimit 3), restartPolicy Never und werden bei Namenskonflikt nicht ersetzt. Nach ausgeschöpften Versuchen bzw. für einen kontrollierten Versionswechsel muss der Operator den konkreten Bootstrap-Job nach Fehlerbehebung gezielt neu erzeugen. Das Manifest enthält keinen Datenlösch- oder automatischen Major-Migrationspfad.
- Genau ein Replikat je Rolle verwenden. Sites und Logs werden zwischen mehreren Pods gemeinsam benötigt; Insulas PVC-/Node-Platzierung muss das sicherstellen. PVC-Unterverzeichnisse werden durch den nativen Insula-Init-Container erstellt. Der ERPNext-Prozess selbst läuft als frappe (UID1000). MariaDB und Redis verwenden ihre offiziellen Initialisierungs-Entrypoints.
- Insula gibt globale Manifest-Umgebungsvariablen an alle Komponenten eines Stacks weiter. Dieser Stack ist deshalb eine gemeinsame Vertrauensgrenze; keine fremden Apps oder unkontrollierten Custom-Apps in denselben Stack aufnehmen.
- Der Site-Name muss der Ingress-Domain entsprechen und ist nach Initialisierung persistent. Ein Domainwechsel erfordert den dokumentierten Frappe-Site-Umzug; das bloße Ändern der Formularvariable erzeugt keine sichere Migration.
- TLS endet am Insula-Ingress; TRUST_UPSTREAM_FORWARDED_PROTO=on setzt einen vertrauenswürdigen, korrekt bereinigenden Ingress voraus. Die internen Services nicht zusätzlich öffentlich veröffentlichen. Der native Renderer bietet keinen gesonderten Lifecycle-/SIGQUIT-Hook für Nginx.
- Der ERPNext-Assistent für Firma, Land, Sprache, Geschäftsjahr, Währung und Kontenrahmen bleibt eine fachliche Ersteinrichtung in der Weboberfläche. SMTP, SSO, Steuer-/E-Rechnungs- und Ländererweiterungen werden nicht mit erfundenen Standarddaten vorkonfiguriert. HRMS ist eine separate Frappe-Anwendung und nicht im offiziellen ERPNext-Image enthalten.
- Sicherung umfasst konsistente MariaDB-Dumps plus das vollständige Sites-Verzeichnis einschließlich site_config.json/encryption_key und private files. Redis-Queue und Logs sind ebenfalls persistent. Ein PVC-Snapshot allein ersetzt keinen geprüften anwendungskonsistenten Wiederherstellungsweg.

Die Ressourcenwerte im Manifest sind Planungswerte für einen ersten Betrieb. Last, Dateigrößen und gleichzeitige Nutzung bestimmen die tatsächliche Ausstattung. Sicherungen müssen alle aufgeführten persistenten Daten einschließen.

## Bootstrap, Neustart und Upgrade

`bootstrap.py` und `wait-for-site.py` dienen der lesbaren Prüfung. Derselbe Code ist vollständig im `command`-Array des Manifests eingebettet; für den Import sind keine externen ConfigMaps, Downloads oder manuell kopierten Skripte nötig.

Ein gewöhnlicher Containerneustart bewahrt Site, Benutzer und Kennwörter. Ein erneuter Bootstrap gegen eine gesunde bestehende Site bestätigt die installierte Anwendung und verwendet die vorhandenen Daten. Teilinitialisierte oder nicht erreichbare Bestandsdaten werden nicht als leere Neuinstallation behandelt.

Für einen Versionswechsel zunächst konsistente Sicherung und Wiederherstellungstest durchführen, Benutzerzugriff stoppen, Scheduler/Worker kontrolliert anhalten und den offiziellen Frappe-Migrationsablauf verwenden. Der Bootstrap führt absichtlich kein unbeaufsichtigtes `bench migrate` durch. Der Marker enthält die Image-Version; nach einem freigegebenen Update müssen die Version im Bootstrap/Starter und der Job gemeinsam aktualisiert werden. Der vorhandene Kubernetes-Job muss gezielt entfernt und durch Insula neu angelegt werden, weil der aktuelle Renderer bestehende Jobs nicht verändert. Bei Bootstrapfehlern zuerst die Job-Logs und PVC-/Datenbankverfügbarkeit prüfen; keine PVCs löschen und kein `bench new-site --force` verwenden.

## Offline-Betrieb

Die Installation startet keine externen Paketinstallationen. Alle drei gepinnten Images vorab in die lokale Registry spiegeln. Nach dem initialen Pull können ERP-Kernfunktionen lokal laufen. E-Mail, Webhooks, Banken, Versand, externe Identitätsanbieter und weitere Integrationen benötigen die jeweils konfigurierten Netzzugänge. Offline-Betrieb ersetzt keine Datensicherung und keine Prüfung der Buchhaltungsprozesse.


## Primärquellen

- [https://github.com/frappe/erpnext/tree/v16.62.0](https://github.com/frappe/erpnext/tree/v16.62.0)
- [https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/compose.yaml](https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/compose.yaml)
- [https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/overrides/compose.mariadb.yaml](https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/overrides/compose.mariadb.yaml)
- [https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/overrides/compose.redis.yaml](https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/overrides/compose.redis.yaml)
- [https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/images/production/Containerfile](https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/images/production/Containerfile)
- [https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/resources/core/main-entrypoint.sh](https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/resources/core/main-entrypoint.sh)
- [https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/resources/core/nginx/nginx-entrypoint.sh](https://github.com/frappe/frappe_docker/blob/1699b5454183fb2002b5b95d5af26b617f2a2098/resources/core/nginx/nginx-entrypoint.sh)
- [https://github.com/frappe/frappe/blob/version-16/frappe/commands/site.py](https://github.com/frappe/frappe/blob/version-16/frappe/commands/site.py)
- [https://github.com/frappe/helm/tree/main/erpnext](https://github.com/frappe/helm/tree/main/erpnext)
- [https://hub.docker.com/r/frappe/erpnext/tags?name=v16.62.0](https://hub.docker.com/r/frappe/erpnext/tags?name=v16.62.0)
- [https://hub.docker.com/_/mariadb](https://hub.docker.com/_/mariadb)
- [https://github.com/redis/redis/blob/8.6.1/LICENSE.txt](https://github.com/redis/redis/blob/8.6.1/LICENSE.txt)
- [https://docs.frappe.io/framework/user/en/api/rest](https://docs.frappe.io/framework/user/en/api/rest)

## Integrierte Buchhaltung – Pruef- und Einrichtungsumfang

- Kontenplan, Geschaeftsjahr und Belegkreise nach Firmenanforderung
- Hauptbuch, Debitoren-/Kreditorenbuchhaltung, Ausgangs-/Eingangsrechnungen
- Zahlungen, Bankimport, offene Posten, Bankabstimmung
- Anlagegueter, Anlagenbuchhaltung und Abschreibungen
- Kostenstellen, Projekte, Bilanz, Gewinn- und Verlustrechnung
- Rollen/Freigaben und Nachvollziehbarkeit der Belegbuchungen

**Deutschland:** Steuerkennzeichen, SKR03/SKR04, DATEV-Schnittstelle, E-Rechnung (XRechnung/ZUGFeRD), GoBD-Verfahren, Umsatzsteuer-Voranmeldung und deutsche Lohnabrechnung sind gesondert auf Eignung und Rechtskonformitaet zu pruefen. Kein automatischer Nachweis durch einen Softwarestart.

**ERPNext-Dokumentation:** https://docs.frappe.io/erpnext/accounting-introduction

**HRMS-Buildverfahren:** https://github.com/frappe/frappe_docker/blob/main/docs/02-setup/02-build-setup.md
