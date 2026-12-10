# LimeSurvey Umfragen

Mitarbeiter-, Kunden- und Qualitätsbefragungen, Fragebögen und Auswertungen mit automatisch eingerichtetem lokalen Administrator.

**Status:** native Insula-Manifestdefinition. Schema und Konfiguration sind statisch geprüft; ein Live-Deployment auf deiner Installation ist noch nicht erfolgt.

## Bereitstellung

| Komponente | Festgelegtes Image | Interner Port |
|---|---|---|
| web | `martialblog/limesurvey:6.17.18-261119-apache@sha256:47a0e31b61b293aea7ded85b6a0e040ea375c8830653c99a8e43da74a87f8221` | 8080 |
| mariadb | `mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476` | 3306 |

## Einrichtung

1. PUBLIC_URL und ADMIN_EMAIL setzen; Administratornamen bei Bedarf anpassen.
2. Deployment starten. Konfiguration, Datenbanktabellen und Administrator werden automatisch angelegt. ADMIN_PASSWORD in den Insula-Deployment-Einstellungen auslesen.
3. Über /index.php/admin anmelden; Organisation, Mailversand, Sprache, Rollen und eine erste Testumfrage einrichten.
4. Anonyme bzw. identifizierte Teilnahme bewusst konfigurieren, Testantwort absenden und Ergebnisexport sowie Wiederherstellung prüfen; danach für die vorgesehenen Benutzer freigeben.

## Persistenz

| Volumenschlüssel | Containerpfad | Inhalt |
|---|---|---|
| `config` | `/kiunit-state` | Persistente App-Konfiguration einschließlich security.php und Verschlüsselungsschlüsseln |
| `uploads` | `/var/www/html/upload` | Hochgeladene Umfragebilder, Dateien und angepasste Vorlagen |
| `database` | `/var/lib/mysql` | MariaDB-Fragebögen, Antworten und Benutzer |

## MCP / KI-Anbindung

**Status: `api-adapter`.** Die offizielle RemoteControl2-API (JSON-RPC/XML-RPC) kann über einen separat installierten MCP-Adapter genutzt werden. API muss in LimeSurvey bewusst aktiviert werden; nur einen passenden Dienstbenutzer verwenden. Dieser Entry öffnet keinen separaten MCP-Port.

## Betriebs- und Lizenzhinweise

Lizenz der Anwendung: **GPL-2.0-or-later (LimeSurvey); MIT (Docker-Rezept)**.

- Das gepflegte Community-Image von martialblog wird verwendet; es ist nicht als offizielles LimeSurvey-Herstellerimage ausgewiesen. Tag6.17.18-261119-apache und Digest wurden direkt aus Docker Hub geprüft. Es bleibt bei der 6er-Linie; ein Wechsel zu7 ist ein eigener Upgradevorgang.
- Der Image-Entrypoint erzeugt Konfiguration und Administrator automatisch. Der Wrapper wartet vorher auf eine authentifizierte Datenbankverbindung und führt nach der Initialisierung eine weitere erfolgreiche updatedb-Prüfung und Kontrolle des Benutzerbestands aus, bevor Apache startet. ADMIN_PASSWORD wird individuell von Insula erzeugt.
- application/config wird vor dem Start in das persistente /kiunit-state/config kopiert und verknüpft. Damit bleiben security.php, Verschlüsselungsschlüssel und App-Konfiguration erhalten; nur Uploads und Datenbank zu sichern wäre unvollständig.
- Vorhandene Admin-Zugangsdaten werden vom Upstream-Installer bei Neustarts nicht überschrieben. Änderungen an ADMIN_* wirken nur bei einer leeren Installation. Persistierte App-Konfiguration bleibt bestehen; Domain-/DB-Veränderungen und Versionswechsel müssen daher gezielt mit der gespeicherten Konfiguration abgeglichen werden.
- Der App-Container läuft gemäß Dockerfile als www-data und nutzt Port8080. Die nativen Insula-PVC-Unterverzeichnisse müssen diesem Benutzer Schreibzugriff erlauben. Keine privileged-/Host-/GPU-Freigabe erforderlich; ein Replikat verwenden.
- Antwortdatenschutz, Anonymisierung, Einwilligungen und Zugriff auf Auswertungen sind Umfrageeinstellungen. Den Zweck einer Befragung und Benutzerrechte in der Anwendung konfigurieren. SMTP, LDAP/SSO und öffentliche Teilnahmebedingungen werden gesondert administriert.
- Bei Updates die neue Bildversion gegen die gespeicherte Konfiguration prüfen und nötige Standardkonfigurationsdateien bewusst übernehmen. Datenbank, upload und /kiunit-state gemeinsam sichern; Verschlüsselungsschlüssel nie regenerieren, solange damit verschlüsselte Antworten benötigt werden.

Die Ressourcenwerte im Manifest sind Planungswerte für einen ersten Betrieb. Last, Dateigrößen und gleichzeitige Nutzung bestimmen die tatsächliche Ausstattung. Sicherungen müssen alle aufgeführten persistenten Daten einschließen.

## Primärquellen

- [https://github.com/LimeSurvey/LimeSurvey](https://github.com/LimeSurvey/LimeSurvey)
- [https://github.com/martialblog/docker-limesurvey](https://github.com/martialblog/docker-limesurvey)
- [https://github.com/martialblog/docker-limesurvey/blob/master/6.0/apache/entrypoint.sh](https://github.com/martialblog/docker-limesurvey/blob/master/6.0/apache/entrypoint.sh)
- [https://github.com/martialblog/docker-limesurvey/blob/master/6.0/apache/Dockerfile](https://github.com/martialblog/docker-limesurvey/blob/master/6.0/apache/Dockerfile)
- [https://manual.limesurvey.org/Installation](https://manual.limesurvey.org/Installation)
- [https://manual.limesurvey.org/RemoteControl_2_API](https://manual.limesurvey.org/RemoteControl_2_API)
