# SearXNG

Private Metasuche mit Weboberfläche und JSON-Suchergebnissen für eigene Anwendungen.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** AGPL-3.0.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `searxng/searxng:latest@sha256:a20a461d9fc6b6ac3715291d8aa2b180ba0ce479a0663cbe068a5ee95e77f7b9` | 8080 |

## Zugang und Ersteinrichtung

- Mit dem generierten Portalzugang anmelden und Suchbegriff eingeben.
- Die App ist privat geschützt; JSON-Ausgabe ist für Integrationen aktiviert.
- Pro Installation erzeugt Insula: `KIUNIT_WEB_PASSWORD`, `SEARXNG_SECRET`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Der vorgeschaltete Webzugang verlangt `KIUNIT_WEB_USER` und das generierte `KIUNIT_WEB_PASSWORD`, auch während der Ersteinrichtung. Nur den app-Service veröffentlichen. Ein internes Backend nicht direkt über eine zweite Route freigeben.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `config` | `/etc/searxng` |
| `cache` | `/var/cache/searxng` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

JSON-Such-API. Das separate SearXNG-MCP-Modul kann eine berechtigte SearXNG-Verbindung nutzen.

## Betrieb

- Öffentliche Suchmaschinen benötigen Netzwerkzugriff und können Anfragen begrenzen. Lokaler Betrieb allein erzeugt keinen Offline-Webindex.
- Der interne SearXNG-Port hat keine eigene Anmeldung; ausschließlich den authentifizierten app-Service veröffentlichen.

Planungswert: 1 CPU, 1Gi RAM, 5Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/searxng/searxng
- https://docs.searxng.org/admin/installation-docker.html
- https://github.com/searxng/searxng/blob/master/container/entrypoint.sh
