# ArchiveBox Webarchiv

Dieses Modul speichert Websites als privates, durch Anmeldung geschütztes Archiv. Es nutzt das tatsächlich veröffentlichte Image 0.9.77 auf Port 5797. Der Datenbestand liegt unter `/data`; der originale Initialisierungs- und Privilegienwechsel des Images bleibt aktiv.

## Einrichtung

`BASE_URL` auf die vollständige HTTPS-Adresse des gewählten Ingress-Hostnamens setzen. `ADMIN_USERNAME` ist standardmäßig `operator`; `ADMIN_PASSWORD` und `SECRET_KEY` erzeugt Insula individuell. Beim ersten Start legt ArchiveBox daraus den Administrator an. Ein existierendes Passwort wird durch erneute ENV-Bootstrap-Werte nicht automatisch zurückgesetzt.

`PUBLIC_INDEX=False`, `PUBLIC_ADD_VIEW=False` und `PERMISSIONS=private` schützen den Katalog und neu erstellte Snapshots. Die automatische Übermittlung archivierter URLs an Archive.org ist mit `ARCHIVEDOTORG_ENABLED=False` deaktiviert.

## Anzeige und Speicherung

Der gesetzte Sicherheitsmodus `safe-onedomain-nojsreplay` funktioniert mit einem einzelnen Hostnamen. Archiviertes fremdes JavaScript wird dabei nicht mit den Rechten der administrativen Oberfläche ausgeführt. Vollständiges JavaScript-Replay ist ein gesonderter Betriebsmodus mit isolierten Subdomains und entsprechender Wildcard-DNS-/TLS-Konfiguration; dieses Modul schaltet ihn nicht stillschweigend ein.

Die SQLite-Datenbank und Konfiguration gehören auf Speicher mit zuverlässigem FSYNC, vorzugsweise lokale SSD. Nur eine Instanz schreibt in diesen Datenbestand. Umfangreiche Archive benötigen entsprechend mehr Speicher. Upstream empfiehlt 1 GiB `/dev/shm` für Chrome; das native Insula-Schema kann diesen Wert nicht direkt setzen. Browserlast auf der Zielappliance prüfen.

## MCP-Status

ArchiveBox bietet eine offizielle REST-API und eine API-Dokumentation unter `/api/v1/docs`. Ein authentifiziert erzeugtes API-Token ermöglicht einen separaten OpenAPI-/MCP-Adapter. In diesem Paket ist kein ungeprüfter Drittanbieter-MCP-Server voreingestellt. Hermes kann für direkte Website-Aufbereitung bereits das native MCP von Crawl4AI verwenden; ArchiveBox übernimmt dauerhafte Archivierung.

## Quellen und Prüfung

[Offizielle Compose-Datei](https://github.com/ArchiveBox/ArchiveBox/blob/v0.9.77/docker-compose.yml), [Sicherheitsmodi](https://github.com/ArchiveBox/ArchiveBox/blob/v0.9.77/docs/Security-Overview.md), [Konfigurationsschema](https://github.com/ArchiveBox/ArchiveBox/blob/v0.9.77/archivebox/config/common.py).

Tag und Digest geprüft am 04.12.2026; kein Docker-/Kubernetes-Laufzeittest verfügbar. Vor Betriebsfreigabe Start, Anmeldung, private Rechte, Webseitenaufnahme, API und Sicherung/Wiederherstellung prüfen.
