# Moodle LMS - E-Learning als Insula-Fachanwendung Nr. 100

**Open Source:** Moodle LMS = GPL-3.0; Container fuer Moodle (Alpine Moodle) aus Drittanbieterprojekt.

## Bereitstellung
- Zwei Komponenten in **einer** Insula-App: `erseco/alpine-moodle:5.3.2` (Weboberflaeche, eingebauter Cron) sowie PostgreSQL 17.
- Im Installationsformular Moodle-Domain, Administrator-E-Mail und Portalnamen eingeben.
- Geheimnisse `MOODLE_PASSWORD` und `POSTGRES_PASSWORD` durch Insula generieren lassen. Admin-Benutzer `admin`.
- DNS/HTTPS der angegebenen Domain und die Insula-Reverse-Proxy-Weiterleitung auf den internen App-Port 8080 aktivieren.
- Daten persistent in `moodledata`, `moodlehtml`, `database` halten. Fuer Updates zuerst DB- und Moodledata-Backup.
- Der Moodle-Code wird mit dem Upstream-Mechanismus `SYNC_MOODLE_CODE=auto` aktualisiert; vor einem Versionswechsel und jeder Plugin-Installation Kompatibilitaet pruefen.
- Der Container verwaltet periodische Aufgaben ueber den integrierten Cron (`RUN_CRON_TASKS=true`).

## Grenzen & pruefbare Risiken
- **Nur ein statisch erzeugtes Insula-Manifest.** Kein erfolgreiches Deployment, Start, Login, Session-Test oder Restore nachgewiesen.
- Pinned Docker-Tag fuer Alpine Moodle, aber kein Container-Digest aus Registry verifiziert. Image wird von einem Community-Maintainer betrieben, nicht Moodle HQ.
- Der Container startet ohne explizite K8s-Startup-Synchronisation zur DB. Die Upstream-Initialisierung und Wiederanlaufverhalten muessen auf Insula getestet werden.
- PostgreSQL- und Moodle-Container muessen im selben isolierten Stack passende `POSTGRES_PASSWORD`- bzw. `DB_PASS`-Werte erhalten; Schema-Validator kann die operative Secret-Verteilung nicht nachweisen.
- Persistente Volumes muessen mit dem non-root-UID 65534 beschreibbar sein. Insula-StorageClass und SecurityContext testen.
- HTTPS, Reverse-Proxy-Header, Mailversand, Datenschutz, Backups, Admin-Login und Kurs-/Pruefungsfunktionen vor Freigabe pruefen.

## Offizielle Quellen
- Moodle GPL: https://github.com/moodle/moodle
- Container und Dokumentation: https://github.com/erseco/alpine-moodle
- Container-Variablen: https://erseco.github.io/alpine-moodle/environment-variables/
- Compose-Beispiele: https://erseco.github.io/alpine-moodle/docker-compose/
