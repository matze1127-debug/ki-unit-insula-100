# Paperless-AI

Lokale KI-Ergänzung für Paperless-ngx: Dokumentenanalyse, Klassifikation und Suche mit einem eigenen Modellserver.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `clusterzx/paperless-ai:latest@sha256:465869dd1a2803cbae9da8f383d903c2a4f30fcebffc470abbfdd612ecae9359` | 3000 |

## Zugang und Ersteinrichtung

- Eine vorhandene Paperless-ngx-Instanz samt berechtigtem API-Token und den lokalen Ollama-Endpunkt im Angebot hinterlegen.
- Portalzugang öffnen und den geschützten Einrichtungsdialog abschließen; Verarbeitungsregeln vor dem ersten automatischen Lauf prüfen.
- Pro Installation erzeugt Insula: `KIUNIT_WEB_PASSWORD`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Der vorgeschaltete Webzugang verlangt `KIUNIT_WEB_USER` und das generierte `KIUNIT_WEB_PASSWORD`, auch während der Ersteinrichtung. Nur den app-Service veröffentlichen. Ein internes Backend nicht direkt über eine zweite Route freigeben.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/app/data` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Verwendet die Paperless-ngx-API. Der vorhandene Paperless-MCP-/OpenAPI-Adapter kann die Dokumentenbasis separat für Hermes erschließen.

## Betrieb

- Dies ist ein eigenständiges KI-Zusatzmodul; Paperless-ngx und Ollama werden nicht als versteckte Duplikate mitgezählt.
- Gesetzte Modell-/Paperless-Umgebungswerte überschreiben die gespeicherten App-Einstellungen.

Planungswert: 2 CPU, 3Gi RAM, 15Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/clusterzx/paperless-ai
- https://github.com/clusterzx/paperless-ai/blob/main/.env.example
- https://github.com/clusterzx/paperless-ai/blob/main/docker-compose.yml
