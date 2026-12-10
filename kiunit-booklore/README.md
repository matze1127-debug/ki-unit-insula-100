# BookLore

Unternehmensbibliothek für E-Books, Handbücher und PDF-Fachliteratur.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| app | `ghcr.io/booklore-app/booklore:latest@sha256:f92dae443c38098bf8348742465f6f3b17b619cb8f0e5c2cf195dcdfbb88eaeb` | 6060 · Ingress |
| database | `mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476` | 3306 · intern |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Erstkonto im Setup-Assistenten anlegen, Bibliothek auf /books einstellen und weitere Benutzer gezielt einladen.
3. Bei einem automatischen Import Dateien in /bookdrop ablegen.
4. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `MYSQL_PASSWORD`, `MYSQL_ROOT_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/mysql` | MariaDB-Daten |
| `data` | `/app/data` | Anwendungsdaten und Vorschauen |
| `books` | `/books` | Fachliteratur und Handbücher |
| `bookdrop` | `/bookdrop` | Importverzeichnis |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** GPL-3.0.

- Die verifizierte Image-Version 2.4.0 weist GPL-3.0 aus; der ältere Reviewregistereintrag AGPL wurde nicht übernommen.
- Buchdateien und Verlagsinhalte werden nicht mitgeliefert. Externe Metadatenanbieter sind optional; für Offlinebetrieb lokal vorhandene Metadaten verwenden.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/booklore-app/booklore](https://github.com/booklore-app/booklore)
- [https://github.com/booklore-app/booklore/blob/develop/example-docker/docker-compose.yml](https://github.com/booklore-app/booklore/blob/develop/example-docker/docker-compose.yml)
- [https://github.com/booklore-app/booklore/blob/develop/LICENSE](https://github.com/booklore-app/booklore/blob/develop/LICENSE)
- [https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/booklore/docker-compose.yml](https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/booklore/docker-compose.yml)
