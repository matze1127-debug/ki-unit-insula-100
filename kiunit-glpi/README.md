# GLPI

IT-Service-Management, Tickets, Geräteinventar und betriebliche Assets.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| database | `mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476` | 3306 · intern |
| app | `glpi/glpi:latest@sha256:6d553bd7d991ada792afde04bcd9ff8617f0483bc4c7dd87666e708dc5f501c2` | 80 · Ingress |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Die offizielle Image-Initialisierung installiert bzw. aktualisiert das Schema. Anschließend wird vor dem Webserverstart der anfängliche glpi-Zugang auf GLPI_ADMIN_PASSWORD gesetzt und die drei anderen Standardkonten werden deaktiviert.
3. Mit glpi und dem generierten Passwort anmelden. Eigene Nutzer, Kategorien, Standorte und Benachrichtigungen einrichten.
4. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `GLPI_ADMIN_PASSWORD`, `MYSQL_PASSWORD`, `MYSQL_ROOT_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/mysql` | MariaDB-Daten |
| `data` | `/var/glpi` | GLPI-Konfiguration, Anhänge, Logs und Plugins |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** GPL-3.0.

- Der Bootstrap-Marker und die GLPI-Datenbank gehören in dieselbe Sicherung. Ein fehlender Marker löst einen administrativen Passwortreset aus; bei Übernahme vorhandener GLPI-Daten diesen Vorgang bewusst berücksichtigen.
- Der offizielle GLPI-Container enthält einen Scheduler für die Anwendung. Kein eigener Host-Cronjob ist erforderlich.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/glpi-project/glpi](https://github.com/glpi-project/glpi)
- [https://github.com/glpi-project/docker-images/blob/main/README.md](https://github.com/glpi-project/docker-images/blob/main/README.md)
- [https://github.com/glpi-project/docker-images/blob/main/glpi/files/opt/glpi/entrypoint.sh](https://github.com/glpi-project/docker-images/blob/main/glpi/files/opt/glpi/entrypoint.sh)
- [https://github.com/glpi-project/glpi/blob/12.0.3/src/Glpi/Console/User/ResetPasswordCommand.php](https://github.com/glpi-project/glpi/blob/12.0.3/src/Glpi/Console/User/ResetPasswordCommand.php)
- [https://github.com/glpi-project/glpi/blob/12.0.3/COPYING.txt](https://github.com/glpi-project/glpi/blob/12.0.3/COPYING.txt)
- [https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/glpi/docker-compose.yml](https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/glpi/docker-compose.yml)
