# Readeck

Webartikel und Lesezeichen als lesbares, lokal gespeichertes Wissensarchiv sammeln.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** AGPL-3.0.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `codeberg.org/readeck/readeck:0.23.6@sha256:1bc8b0ad2c43fff8bababce4b586e5eaa1a0ad835abdbfadeeaef3330956d90d` | 8000 |

## Zugang und Ersteinrichtung

- Mit dem generierten Portalzugang öffnen und den Ersteinrichtungsdialog für das App-Konto abschließen.
- Pro Installation erzeugt Insula: `KIUNIT_WEB_PASSWORD`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Der vorgeschaltete Webzugang verlangt `KIUNIT_WEB_USER` und das generierte `KIUNIT_WEB_PASSWORD`, auch während der Ersteinrichtung. Nur den app-Service veröffentlichen. Ein internes Backend nicht direkt über eine zweite Route freigeben.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/readeck` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Kein nativer MCP-Server für diese Anwendung behauptet.

## Betrieb

- Vorhandene Artikel sind lokal lesbar; das erstmalige Abrufen externer Websites benötigt Internet.

Planungswert: 1 CPU, 1Gi RAM, 15Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://readeck.org/
- https://codeberg.org/readeck/readeck
- https://readeck.org/en/docs/installation
