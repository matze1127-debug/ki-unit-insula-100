# BookStack

Strukturiertes Firmenhandbuch und Wissensdatenbank mit Büchern, Kapiteln und Seiten.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MIT.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `MARIADB_PASSWORD`, `MARIADB_ROOT_PASSWORD`, `APP_KEY`.

## Ersteinrichtung

- Vor einer Weitergabe an Nutzer den App-Administrator einrichten; beim offiziellen Image lautet der Erstzugang admin@admin.com / password.
- Diesen Erstzugang sofort ändern und pro Kunde eigene Benutzer anlegen.

## MCP

BookStack REST-API; Token-ID und Token-Secret eines berechtigten Benutzers verwenden.

## Quellen

- https://www.bookstackapp.com/
- https://docs.linuxserver.io/images/docker-bookstack/
- https://www.bookstackapp.com/docs/admin/hacking-bookstack/
