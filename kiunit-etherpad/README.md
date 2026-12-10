# Etherpad

Gemeinsame Echtzeit-Textdokumente für Besprechungen, Protokolle und Arbeitsgruppen.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| app | `etherpad/etherpad:latest@sha256:a6c5adbdf315beac5062e01059fd3021f2f790bfaf1669372a72bb300527b323` | 9001 · Ingress |
| database | `postgres:16-alpine@sha256:f2f98726820d0342055351c6e9d36e705f5bfffb3dd53ff556325114b08afb6d` | 5432 · intern |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Mit dem Benutzer admin und ADMIN_PASSWORD oder dem normalen Benutzer user und USER_PASSWORD anmelden. Für unternehmensweite individuelle Konten einen freien Authentifizierungsprovider gezielt konfigurieren.
3. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `ADMIN_PASSWORD`, `POSTGRES_PASSWORD`, `USER_PASSWORD`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `database` | `/var/lib/postgresql/data` | PostgreSQL-Daten |
| `var` | `/opt/etherpad-lite/var` | Lokale Laufzeitdaten |
| `plugins` | `/opt/etherpad-lite/src/plugin_packages` | Separat geprüfte Plugins |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** Apache-2.0.

- Die mitgelieferte Grundauthentifizierung nutzt ein Admin- und ein gemeinsames Benutzerkonto. Pluginpakete können eigene Lizenzen und Sicherheitsanforderungen besitzen; keine kostenpflichtigen Plugins werden installiert.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/ether/etherpad-lite](https://github.com/ether/etherpad-lite)
- [https://github.com/ether/etherpad-lite/blob/develop/settings.json.template](https://github.com/ether/etherpad-lite/blob/develop/settings.json.template)
- [https://github.com/ether/etherpad-lite/blob/develop/doc/docker.md](https://github.com/ether/etherpad-lite/blob/develop/doc/docker.md)
- [https://github.com/ether/etherpad-lite/blob/develop/LICENSE](https://github.com/ether/etherpad-lite/blob/develop/LICENSE)
- [https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/etherpad/docker-compose.yml](https://github.com/Dokploy/templates/blob/508eccf9ee1cca2067242bbd2133d8c92c13d152/blueprints/etherpad/docker-compose.yml)
