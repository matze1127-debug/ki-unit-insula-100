# Easy!Appointments Terminbuchung

Online-Termine, Leistungen, Anbieter, Arbeitszeiten und Kunden lokal verwalten; Administrator wird automatisch ohne Demo-Kontakte angelegt.

**Status:** native Insula-Manifestdefinition. Schema und Konfiguration sind statisch geprüft; ein Live-Deployment auf deiner Installation ist noch nicht erfolgt.

## Bereitstellung

| Komponente | Festgelegtes Image | Interner Port |
|---|---|---|
| web | `alextselegidis/easyappointments:1.6.1@sha256:6d3a927dc16db11827018bcbc708e6ee7d4be7f577e5d0967e90a1b08b71e2e0` | 80 |
| mariadb | `mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476` | 3306 |

## Einrichtung

1. BASE_URL, Firmenname und Administrator-E-Mail im Formular setzen; bei Bedarf SMTP gleich konfigurieren.
2. Deployment starten. Die Initialisierung erzeugt den Administrator mit dem von Insula generierten KIUNIT_ADMIN_PASSWORD; keine öffentliche Installerübernahme ist nötig.
3. Am Verwaltungszugang mit KIUNIT_ADMIN_USERNAME und dem gespeicherten Passwort anmelden. Echte Anbieter, Leistungen und Arbeitszeiten anlegen.
4. Eine Testbuchung mit Bestätigung, Änderung und Absage durchführen. Bei SMTP- und Kalenderanbindung die Erreichbarkeit prüfen, anschließend Modul freigeben.

## Persistenz

| Volumenschlüssel | Containerpfad | Inhalt |
|---|---|---|
| `storage` | `/var/www/html/storage` | Uploads, lokale Sicherungen, Sitzungen, Cache und Logs |
| `database` | `/var/lib/mysql` | MariaDB-Termine, Kontakte und Einstellungen |

## MCP / KI-Anbindung

**Status: `api-adapter`.** Easy!Appointments besitzt eine REST-API für Termine und Stammdaten. Ein separat berechtigter MCP-Adapter kann darauf aufsetzen; Schreiboperationen und Kundendatenzugriff begrenzen. API-Zugang ist gesondert zu aktivieren/abzusichern, kein vorinstallierter nativer MCP-Endpunkt.

## Betriebs- und Lizenzhinweise

Lizenz der Anwendung: **GPL-3.0**.

- Tag1.6.1 und Digest des offiziellen App-Images wurden direkt aus Docker Hub geprüft. MariaDB ist als vollständiger separater Dienst mit eigenem Datenbankbenutzer enthalten; die Anwendung arbeitet nicht mit dem Root-Datenbankkonto.
- Der Upstream-Befehl console install setzt in dieser Version ein Demo-Kennwort und erzeugt Beispielpersonen. Der hier eingebettete CLI-Controller verwendet stattdessen die verifizierten Anwendungsmodelle für Migration, Erstadministrator und echte Firmenangaben; keine Demo-Konten, Anbieter oder Kunden werden erzeugt.
- Der eigene Startwrapper übernimmt die ENV-Konfiguration des Images mit sicherem PHP-var_export, wartet auf eine authentifizierte Datenbankverbindung und startet Apache erst nach bestätigtem Benutzerbestand. Der temporäre Bootstrap-Controller wird vor Webfreigabe entfernt. Bestehende Benutzer und ihre Kennwörter bleiben erhalten.
- PHP-/Apache-Imageinitialisierung läuft mit Root-Rechten; der Webserver verwendet www-data. Persistenz ist auf storage und Datenbank beschränkt; der Anwendungscode wird nicht in ein dauerhaft veraltendes App-Code-Volume kopiert. Ein Replikat verwenden.
- Vor produktiver Buchung echte Leistungen, Anbieter, Arbeitszeiten, Feiertage und Buchungsregeln einrichten. Ohne diese betrieblichen Angaben ist noch kein sinnvoller Termin buchbar. SMTP ist für Bestätigungen und Rücksetzungen gesondert einzurichten; externe Kalendersynchronisation bleibt aus.
- CodeIgniter speichert unter anderem Sessions/Cache/Logs im storage-Verzeichnis. Dieses Verzeichnis und MariaDB konsistent sichern. Upgrades nach dem dokumentierten Migrationsweg mit vorheriger Sicherung durchführen.

Die Ressourcenwerte im Manifest sind Planungswerte für einen ersten Betrieb. Last, Dateigrößen und gleichzeitige Nutzung bestimmen die tatsächliche Ausstattung. Sicherungen müssen alle aufgeführten persistenten Daten einschließen.

## Primärquellen

- [https://github.com/alextselegidis/easyappointments/tree/1.6.1](https://github.com/alextselegidis/easyappointments/tree/1.6.1)
- [https://github.com/alextselegidis/easyappointments-docker](https://github.com/alextselegidis/easyappointments-docker)
- [https://github.com/alextselegidis/easyappointments-docker/blob/main/assets/docker-entrypoint.sh](https://github.com/alextselegidis/easyappointments-docker/blob/main/assets/docker-entrypoint.sh)
- [https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/controllers/Installation.php](https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/controllers/Installation.php)
- [https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/controllers/Console.php](https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/controllers/Console.php)
- [https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/libraries/Instance.php](https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/libraries/Instance.php)
- [https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/models/Admins_model.php](https://github.com/alextselegidis/easyappointments/blob/1.6.1/application/models/Admins_model.php)
- [https://easyappointments.org/documentation/rest-api/](https://easyappointments.org/documentation/rest-api/)
