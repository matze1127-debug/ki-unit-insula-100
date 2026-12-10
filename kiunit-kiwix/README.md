# Kiwix Offline-Bibliothek

Dieses Modul startet Kiwix mit einer leeren, gültigen XML-Bibliothek. Es lädt keine fremden Archive ungefragt herunter. ZIM-Dateien sind separat zu beschaffen beziehungsweise mit Zimit zu erstellen und nach `/data` zu kopieren.

## Inhalte hinzufügen

Im Kiwix-Container ausführen, nachdem die Datei auf dem PVC liegt:

```sh
kiwix-manage /data/library.xml add /data/mein-handbuch.zim
```

`--monitorLibrary` liest die veränderte Bibliothek automatisch neu ein. Neue Dateien allein genügen nicht: Der Eintrag in `library.xml` gehört dazu. Datenbestand einschließlich XML-Datei gemeinsam sichern. Der Speicherbedarf hängt fast vollständig von den gewählten Archiven ab; das Manifest empfiehlt 100 GiB, dies ist eine Planungsgröße.

## Zugang

Kiwix hat keine eigene Benutzeranmeldung. Dieses Manifest stellt die Bibliothek über die Insula-HTTPS-Route bereit. Der Betreiber muss diese Route im privaten Appliance-/VPN-Netz oder hinter dem vorhandenen authentifizierten Reverse-Proxy veröffentlichen. TLS allein ist keine Zugriffskontrolle. Die native Manifestdatei kann keine private Ingress-Adressbindung oder zentrale Authentifizierung ausdrücken; diese Regel ist einmalig auf Plattformebene vor der Nutzerfreigabe zu setzen. Für die administrative Abnahme ist auch Kubernetes-Port-Forwarding möglich.

Der Container verwendet UID/GID 1001. Insulas native PVC-Initialisierung muss den gewählten Subpfad beschreibbar anlegen. Ein zusätzliches fsGroup-Feld ist im Manifestformat nicht vorhanden.

## Website-Archive und MCP

Das separate [Zimit-Extra](../extras/zimit/README.md) erzeugt aus Websites ZIM-Dateien. Es ist ein abgeschlossener Job und deshalb kein künstlicher Dauer-Webdienst. Für Hermes liegt eine eigene MIT-MCP-Bridge bei: [Kiwix-MCP-Integration](../integrations/kiwix-mcp/README.md). Im Hermes-Formular `KIWIX_BASE_URL` auf den internen Kiwix-Service setzen. Der Hermes-Startcode richtet die Bridge ohne zusätzliche Paketinstallation ein; sie bietet Buchliste, Suche und lesenden Artikelzugriff. Für Volltextsuche muss das jeweilige ZIM einen Suchindex enthalten. Crawl4AI ergänzt dies mit der Aufbereitung aktueller Websites.

## Quellen und Prüfung

[Server-Image](https://github.com/kiwix/kiwix-tools/blob/3.8.2/docker/server/README.md), [Servercode mit leerer Bibliothek und automatischem Reload](https://github.com/kiwix/kiwix-tools/blob/3.8.2/src/server/kiwix-serve.cpp), [Bibliotheksverwaltung](https://github.com/kiwix/kiwix-tools/blob/3.8.2/src/manager/kiwix-manage.cpp).

Tag und Digest wurden am 04.12.2026 geprüft. Der Quellcode meldet bei leerer Bibliothek eine Warnung und startet den Server weiter. Ein Container-/Kubernetes-Laufzeittest war nicht möglich. Vor Übergabe mindestens ein lizenziertes Testarchiv laden und Start, Suche, Inhaltsabruf und automatischen Reload prüfen.
