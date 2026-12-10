# FreeScout

Gemeinsame Support-Postfächer, E-Mail-Tickets und interne Zusammenarbeit im Kundendienst.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| database | `mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476` | 3306 · intern |
| app | `ghcr.io/nfrastack/container-freescout:2.2.0@sha256:d838cb3c9086fbebb07794ba3b87ab6bc2493698b7c541115475c3c81a341df5` | 80 · Ingress |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Der Image-Bootstrap legt auf einer neuen Datenbank das Konto ADMIN_EMAIL mit ADMIN_PASS an. Die erste Initialisierung kann einige Minuten benötigen.
3. Postfächer und ausgehenden SMTP-Versand administrativ konfigurieren. Erst danach Supportmitarbeiter und Kundenkanäle aktivieren.
4. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `ADMIN_PASS`, `MYSQL_PASSWORD`, `MYSQL_ROOT_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/mysql` | MariaDB-Daten |
| `data` | `/data` | Konfiguration, Anhänge, Sitzungen, freie Module und Anwendungszustand |
| `logs` | `/logs` | Web- und PHP-Protokolle |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** AGPL-3.0.

- Verwendet wird der nachprüfbar verfügbare nfrastack-Container 2.2.0; das alte nicht mehr öffentlich erreichbare tiredofit/freescout-Image wurde nicht übernommen.
- Der Container ist MIT-lizenziert, der enthaltene freie FreeScout-Kern AGPL-3.0. Kostenpflichtige Module sind nicht Bestandteil dieses Pakets.
- Scheduler und Queue-Verarbeitung sind im betreuten Image integriert. Automatische Quellcode-Upgrades wurden zugunsten des gepinnten Images deaktiviert; Updates und Migrationen sind administrative Wartung.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/freescout-helpdesk/freescout](https://github.com/freescout-helpdesk/freescout)
- [https://github.com/nfrastack/container-freescout](https://github.com/nfrastack/container-freescout)
- [https://github.com/nfrastack/container-freescout/blob/main/examples/compose.yml](https://github.com/nfrastack/container-freescout/blob/main/examples/compose.yml)
- [https://github.com/freescout-help-desk/freescout/blob/dist/LICENSE](https://github.com/freescout-help-desk/freescout/blob/dist/LICENSE)
- [https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/freescout/docker-compose.yml](https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/freescout/docker-compose.yml)
