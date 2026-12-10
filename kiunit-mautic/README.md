# Mautic

Kontaktverwaltung, Kampagnen, Landingpages, Formulare und Marketing-Automation.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| database | `mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476` | 3306 · intern |
| bootstrap | `mautic/mautic:6-apache@sha256:be53deeadd15bbefab211cc7218467cb598bfdbd1dbb9406614ab03ede080017` |  |
| web | `mautic/mautic:6-apache@sha256:be53deeadd15bbefab211cc7218467cb598bfdbd1dbb9406614ab03ede080017` | 80 · Ingress |
| cron | `mautic/mautic:6-apache@sha256:be53deeadd15bbefab211cc7218467cb598bfdbd1dbb9406614ab03ede080017` |  |
| worker | `mautic/mautic:6-apache@sha256:be53deeadd15bbefab211cc7218467cb598bfdbd1dbb9406614ab03ede080017` |  |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Der Bootstrap verwendet die Volume-/DB-Prüfungen des offiziellen Images, installiert Mautic über seine CLI und legt den Administrator an. Erst anschließend starten Web, Cron und Worker.
3. Mit MAUTIC_ADMIN_USERNAME und MAUTIC_ADMIN_PASSWORD anmelden. Unternehmensangaben, Zeitzone, SMTP und die vertrauenswürdigen Proxy-/URL-Einstellungen kontrollieren.
4. Vor Kampagnenstart Zustellung, Formulare, Abmeldelinks, Verarbeitung der Queue und die eigenen Empfänger-/Einwilligungsprozesse prüfen.
5. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `MAUTIC_ADMIN_PASSWORD`, `MYSQL_PASSWORD`, `MYSQL_ROOT_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/mysql` | MariaDB-Daten |
| `config` | `/var/www/html/config` | Anwendungskonfiguration, Schlüssel und Bootstrap-Marker |
| `files` | `/var/www/html/docroot/media/files` | Dateien und Kampagnenmaterial |
| `images` | `/var/www/html/docroot/media/images` | Bilder und Layoutmedien |
| `logs` | `/var/www/html/var/logs` | Anwendungsprotokolle |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** GPL-3.0.

- Die freie Mautic-6-Apache-Distribution läuft mit eigener MariaDB und den von upstream vorgesehenen separaten Cron-/Worker-Rollen. Es wird kein leeres PVC über den Programmcode gemountet.
- mautic:install erkennt eine bereits installierte Datenbank und liefert Erfolg, ohne sie per --force zu überschreiben. Ein vorhandener Administrator wird nicht zurückgesetzt.
- SMTP und Kunden-Websites sind externe betriebliche Konfiguration. Die lokale Marketinganwendung, ihre Medienablage und die Hintergrundverarbeitung sind Bestandteil des Stacks.
- Bei einem Versionsupgrade den Bootstrap-Job kontrolliert erneut ausführen und die gemeinsam genutzten Konfigurations-/Mediendaten konsistent sichern.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/mautic/mautic](https://github.com/mautic/mautic)
- [https://github.com/mautic/docker-mautic](https://github.com/mautic/docker-mautic)
- [https://github.com/mautic/docker-mautic/blob/main/common/docker-entrypoint.sh](https://github.com/mautic/docker-mautic/blob/main/common/docker-entrypoint.sh)
- [https://github.com/mautic/docker-mautic/blob/main/common/entrypoint_mautic_web.sh](https://github.com/mautic/docker-mautic/blob/main/common/entrypoint_mautic_web.sh)
- [https://github.com/mautic/mautic/blob/6.x/app/bundles/InstallBundle/Command/InstallCommand.php](https://github.com/mautic/mautic/blob/6.x/app/bundles/InstallBundle/Command/InstallCommand.php)
- [https://github.com/mautic/mautic/blob/6.x/LICENSE.txt](https://github.com/mautic/mautic/blob/6.x/LICENSE.txt)
- [https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/mautic/docker-compose.yml](https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/mautic/docker-compose.yml)
