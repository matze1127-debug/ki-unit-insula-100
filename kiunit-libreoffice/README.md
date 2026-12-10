# LibreOffice im Browser

Writer, Calc, Impress und Draw als lokal betriebene Desktop-Sitzung im Browser.

**Status:** native Insula-Manifestdefinition. Schema und Konfiguration sind statisch geprüft; ein Live-Deployment auf deiner Installation ist noch nicht erfolgt.

## Bereitstellung

| Komponente | Festgelegtes Image | Interner Port |
|---|---|---|
| desktop | `lscr.io/linuxserver/libreoffice:25.8.7.3-r0-ls13` | 3000 |

## Einrichtung

1. In Insula eine eigene HTTPS-Domain und die Ressourcen für diese Instanz wählen.
2. CUSTOM_USER prüfen. Insula erzeugt PASSWORD automatisch; den gespeicherten Wert in den Deployment-Einstellungen auslesen.
3. Nach dem ersten Start anmelden und Dateien innerhalb von /config bzw. dessen Benutzerordnern speichern. Externe Datenfreigaben gesondert verbinden.
4. Ein Beispieldokument erstellen, speichern, den Container neu starten und das erneute Öffnen prüfen. Bei größeren Dateien die /dev/shm-Grenze prüfen.

## Persistenz

| Volumenschlüssel | Containerpfad | Inhalt |
|---|---|---|
| `config` | `/config` | Benutzerprofil, Einstellungen und dort gespeicherte Arbeitsdateien |

## MCP / KI-Anbindung

**Status: `community-server`.** joelandman/libreoffice-mcp (Apache-2.0) steuert eine eigene headless LibreOffice-Instanz über UNO. Separat auf dem Agent-Worker mit LibreOffice und Python-UNO bereitstellen; nicht automatisch im Browserdesktop installiert und nicht derselbe interaktive Prozess.

## Betriebs- und Lizenzhinweise

Lizenz der Anwendung: **MPL-2.0; weitere freie Komponentenlizenzen**.

- Eine Instanz stellt eine gemeinsame Desktop-Sitzung bereit. Für voneinander getrennte Arbeitsplätze jeweils eigene Instanzen und Datenbereiche verwenden; kein nativer Mehrbenutzer-Webeditor.
- Das Image startet seine s6-Initialisierung mit Root-Rechten und wechselt für die Anwendung zum über PUID/PGID bestimmten Benutzer. PUID/PGID bedeuten nicht runAsNonRoot für den gesamten Container.
- Keine privileged-Einstellung, kein Host-Netzwerk, kein Docker-Socket und keine GPU-Geräte werden eingerichtet. START_DOCKER=false deaktiviert den nicht benötigten Docker-in-Docker-Start.
- LinuxServer empfiehlt 1 GiB /dev/shm. Das aktuelle native Insula-Manifest bietet kein shm_size/emptyDir-Memory-Feld. Dieser Entry ändert /dev/shm deshalb nicht. Vor größerer produktiver Nutzung den verfügbaren Shared-Memory-Bereich prüfen und gegebenenfalls durch den Operator vergrößern; ein PVC ist kein Ersatz für tmpfs.
- HTTPS und WebSocket-Weiterleitung sind erforderlich. HTTP Basic Auth schützt die Sitzung; für externen Zugriff zusätzlich zentralen Zugangsschutz des Portals/Reverse-Proxys einsetzen. Die Desktop-Sitzung enthält eine Shell und kann umfangreiche Rechte innerhalb ihres Containers haben.
- Der Image-Tag ist einem veröffentlichten LinuxServer-Release entnommen. Ein Containerlauf oder eine Funktionsprüfung mit diesem Insula-Renderer wurde nicht durchgeführt.
- Die Anwendung ist Open Source. LinuxServer-Desktopimages und deren Basis enthalten weitere Pakete mit eigenen Lizenzen; insbesondere Debian/Ubuntu-Varianten können unfreie Firmware-/Treiberbestandteile enthalten. Dieser Eintrag ist keine Zusicherung eines vollständig nur aus freier Software bestehenden Image-SBOM. Bei einem solchen Beschaffungsziel bereinigtes Image bauen und separat prüfen.
- Für gleichzeitiges gemeinsames Bearbeiten derselben Office-Datei eine Dokumentserver-Integration verwenden. Dieser Entry bietet den LibreOffice-Desktop, keine automatische Nextcloud-/WOPI-Kopplung.

Die Ressourcenwerte im Manifest sind Planungswerte für einen ersten Betrieb. Last, Dateigrößen und gleichzeitige Nutzung bestimmen die tatsächliche Ausstattung. Sicherungen müssen alle aufgeführten persistenten Daten einschließen.

## Primärquellen

- [https://www.libreoffice.org/](https://www.libreoffice.org/)
- [https://docs.linuxserver.io/images/docker-libreoffice/](https://docs.linuxserver.io/images/docker-libreoffice/)
- [https://github.com/linuxserver/docker-libreoffice/releases/tag/25.8.7.3-r0-ls13](https://github.com/linuxserver/docker-libreoffice/releases/tag/25.8.7.3-r0-ls13)
- [https://github.com/linuxserver/docker-libreoffice](https://github.com/linuxserver/docker-libreoffice)
- [https://docs.linuxserver.io/selkies/](https://docs.linuxserver.io/selkies/)
- [https://github.com/joelandman/libreoffice-mcp](https://github.com/joelandman/libreoffice-mcp)
