# Calibre-Web

Vorhandene Calibre-Bibliotheken mit Konten und Lesefunktionen im Browser bereitstellen.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: GPL-3.0.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 20Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.

## Ersteinrichtung

- Mit admin und dem generierten KI_WEB_PASSWORD öffnen.
- Auch im Calibre-Web-Login mit admin und dem generierten KI_WEB_PASSWORD anmelden. Das Administrator-Passwort und die Bibliothek /books sind beim ersten Start bereits eingerichtet.

## MCP

Kein geprüfter MCP-Server in diesem Paket.

## Hinweise

- Ein automatischer Einmaljob erzeugt eine gültige Calibre-Bibliothek mit einer eigenen kurzen Beispieldatei. Beide Volumes bleiben persistent.
- Die App-Lizenz ist frei; LinuxServers Calibre-Web-Paket enthält zusätzlich unrar mit eigener nicht freier Lizenz. Bei einem vollständig freien Image-SBOM ein bereinigtes Image verwenden.
- Native Insula-Jobs werden bei einem Image-Upgrade nicht automatisch erneut ausgeführt. Die Bibliotheksinitialisierung wird bei vorhandener metadata.db übersprungen; die App wartet auf den Abschlussmarker nach dem vollständigen Calibre-Lauf.
- Das native Administrator-Passwort wird mit dem offiziellen -s-CLI nur für eine neue App-Datenbank gesetzt. Vorhandene Konten und bereits gewählte Bibliothekspfade bleiben erhalten. Portal- und App-Passwort beginnen mit demselben generierten Wert; spätere App-Passwortänderungen verändern das Portalpasswort nicht.

## Quellen

- https://github.com/janeczku/calibre-web
- https://docs.linuxserver.io/images/docker-calibre-web/

## Vorgeschalteter Zugang

Dieses Profil besitzt zusätzlich einen Caddy-Zugangsproxy. Am HTTPS-Eingang anmelden mit Benutzer `admin` und dem von Insula generierten `KI_WEB_PASSWORD`. Der interne App-Service bleibt innerhalb des Kundennetzes. Das ist eine gemeinsame Zugangsgrenze dieser Installation, kein vollständiges SSO oder ein Rollenmodell der App.

Quelle: https://caddyserver.com/docs/caddyfile/directives/basic_auth

## Geprüfter Image-Stand

Version: `0.6.27-ls412`. Architekturen: amd64, arm64.

Registry-Manifest und OCI-Konfiguration wurden gelesen; kein Container wurde hier ausgeführt.

## Automatische App-Ersteinrichtung

Der dokumentierte Calibre-Web-CLI legt die App-Datenbank an und setzt das generierte Administrator-Passwort, bevor der Webprozess startet. Danach wird der vorhandene Settings-Eintrag auf /books gesetzt, sofern noch kein Bibliothekspfad gewählt wurde. Die Initialisierung hat persistente Abschluss-/Wiederaufnahme-Marker und setzt bestehende Konten nicht zurück.

Quellen:

- https://github.com/janeczku/calibre-web/blob/0.6.27/cps/cli.py
- https://github.com/janeczku/calibre-web/blob/0.6.27/cps/__init__.py
- https://github.com/janeczku/calibre-web/blob/0.6.27/cps/config_sql.py
