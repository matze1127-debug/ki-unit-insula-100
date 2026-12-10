# FileZilla im Browser

Dateien per SFTP, FTPS und FTP zu berechtigten Gegenstellen übertragen.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: GPL-2.0-or-later.
- Empfohlener Startwert: 2 CPU, 4Gi RAM, 20Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `PASSWORD`.

## Ersteinrichtung

- HTTPS-Website im Deployment zuordnen.
- Mit CUSTOM_USER und dem von Insula generierten PASSWORD anmelden.
- Arbeitsdateien im persistenten /config-Profil beziehungsweise dem ausdrücklich angebotenen Datenordner speichern.

## MCP

Dateien können über einen ausdrücklich freigegebenen Ordner mit dem Dateisystem-MCP ausgetauscht werden. Das ist keine installierte Fernsteuerung der Desktop-Oberfläche.

## Hinweise

- Eine Instanz stellt eine gemeinsame Desktop-Sitzung bereit. Für getrennte Arbeitsplätze eigene Instanzen verwenden.
- HTTPS und WebSocket-Weiterleitung über Insula sind erforderlich. Der Browserzugang ist mit dem generierten Passwort geschützt.
- LinuxServer empfiehlt 1 GiB Shared Memory. Das geprüfte native Insula-Format besitzt kein shm_size- beziehungsweise tmpfs-Feld; größere Dateien und gleichzeitige Arbeit benötigen eine Prüfung der Plattformressourcen.
- Die s6-Initialisierung des Images startet als Root und startet die Anwendung anschließend unter PUID/PGID. Es werden weder Host-Dateien noch Docker-Socket, zusätzliche Capabilities oder GPU-Geräte eingebunden.
- Die genannte Anwendung ist Open Source. Zusätzliche Distribution-, Firmware-, Schrift- oder Codec-Pakete im Basisimage haben eigene Lizenzen; dies ist keine Zusicherung einer ausschließlich freien Image-SBOM.

## Quellen

- https://filezilla-project.org/
- https://docs.linuxserver.io/images/docker-filezilla/
- https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem

## Geprüfter Image-Stand

Version: `3.69.6-1-ls46`. Architekturen: amd64, arm64.

Registry-Manifest und OCI-Konfiguration wurden gelesen; kein Container wurde hier ausgeführt.
