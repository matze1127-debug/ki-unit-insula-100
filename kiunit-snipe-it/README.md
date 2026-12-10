# Snipe-IT Asset-Verwaltung

IT-Geräte, Lizenzen, Zubehör, Ausgaben, Rücknahmen und Inventar mit automatisch eingerichtetem Administrator verwalten.

**Status:** native Insula-Manifestdefinition. Schema und Konfiguration sind statisch geprüft; ein Live-Deployment auf deiner Installation ist noch nicht erfolgt.

## Bereitstellung

| Komponente | Festgelegtes Image | Interner Port |
|---|---|---|
| web | `snipe/snipe-it:v8.8.6@sha256:9a97631866cf9afb08c041a50d9ec3b6e3fd9f369959a9f6bba3cf08931de889` | 80 |
| mariadb | `mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476` | 3306 |

## Einrichtung

1. APP_URL, Administrator-E-Mail und gewünschte Namen im Formular setzen; das Passwort und der Kryptografie-Seed werden von Insula generiert.
2. Deployment starten. Datenbank, Migrationen und erste Kontoeinrichtung laufen vor dem Webserverstart automatisch.
3. KIUNIT_ADMIN_PASSWORD aus den gespeicherten Deployment-Einstellungen auslesen und mit KIUNIT_ADMIN_USERNAME anmelden.
4. Standorte, Kategorien, Hersteller, Modelle, Assets und Benutzer einrichten. SMTP/SSO und persönliche Rollen konfigurieren; Inventarimport zunächst mit einer kleinen Datei prüfen.

## Persistenz

| Volumenschlüssel | Containerpfad | Inhalt |
|---|---|---|
| `storage` | `/var/lib/snipeit` | Uploads, private Dokumente, Schlüssel und anwendungsinterne Backups |
| `database` | `/var/lib/mysql` | MariaDB-Inventardaten |

## MCP / KI-Anbindung

**Status: `api-adapter`.** Snipe-IT besitzt eine dokumentierte REST-API. Einen eigenen eingeschränkten API-Benutzer/Token verwenden; ein separater MCP-Adapter kann Geräteabfragen und freigegebene Inventaroperationen anbieten. Kein nativer MCP-Server wird durch dieses Manifest behauptet.

## Betriebs- und Lizenzhinweise

Lizenz der Anwendung: **AGPL-3.0**.

- Der offizielle Snipe-IT-Tag v8.8.6 und sein Digest wurden direkt aus Docker Hub gelesen. App, MariaDB und Datenpfade sind vollständig enthalten; kein externer Installer erforderlich.
- Der Wrapper wartet authentifiziert auf MariaDB, leitet aus einem stabilen generierten Seed einen 32-Byte-Laravel-Schlüssel ab, führt Migrationen aus und erzeugt vor dem Webserverstart Benutzer und Grundeinstellungen über dieselben Modelle wie der offizielle SetupController. Erst danach startet /startup.sh den offiziellen Apache-/Scheduler-Unterbau.
- Vorhandene vollständige Installationen bleiben erhalten. Ein Zustand mit nur Benutzern oder nur Grundeinstellungen wird zur Reparatur angehalten; es werden keine vorhandenen Accounts ersetzt oder Kennwörter zurückgesetzt. Nur ein Replikat verwenden.
- KIUNIT_APP_KEY_SEED muss dauerhaft gesichert und unverändert bleiben. APP_KEY wird bei jedem Start identisch daraus abgeleitet. Ungeplante Rotation kann verschlüsselte Anwendungsdaten unlesbar machen.
- Das offizielle Image startet als Root zur Dateirechte- und Apache-Konfiguration; Anwendungsprozesse laufen unter dem Image-Benutzer docker. Keine privileged- oder Host-Freigaben werden benötigt.
- MAIL_MAILER=log erlaubt den lokalen Erstbetrieb ohne Mailkonto. Für Einladungen und Kennwortzurücksetzung vor Benutzerfreigabe SMTP gezielt konfigurieren. SSO/LDAP bleibt eine eigene Administrationseinstellung.
- Angebots-/Beschaffungsdaten, Geräte, Lizenznachweise und benutzerbezogene Inventardaten erfordern passende Snipe-IT-Rollen. Das zentrale Portal allein setzt diese fachlichen Rechte nicht.

Die Ressourcenwerte im Manifest sind Planungswerte für einen ersten Betrieb. Last, Dateigrößen und gleichzeitige Nutzung bestimmen die tatsächliche Ausstattung. Sicherungen müssen alle aufgeführten persistenten Daten einschließen.

## Primärquellen

- [https://github.com/grokability/snipe-it/tree/v8.8.6](https://github.com/grokability/snipe-it/tree/v8.8.6)
- [https://github.com/grokability/snipe-it/blob/v8.8.6/Dockerfile](https://github.com/grokability/snipe-it/blob/v8.8.6/Dockerfile)
- [https://github.com/grokability/snipe-it/blob/v8.8.6/docker/startup.sh](https://github.com/grokability/snipe-it/blob/v8.8.6/docker/startup.sh)
- [https://github.com/grokability/snipe-it/blob/v8.8.6/app/Http/Controllers/SetupController.php](https://github.com/grokability/snipe-it/blob/v8.8.6/app/Http/Controllers/SetupController.php)
- [https://snipe-it.readme.io/docs/docker](https://snipe-it.readme.io/docs/docker)
- [https://snipe-it.readme.io/docs/create-an-admin](https://snipe-it.readme.io/docs/create-an-admin)
- [https://snipe-it.readme.io/reference/api-overview](https://snipe-it.readme.io/reference/api-overview)
