# Vane (Perplexica)

KI-gestützte Recherche mit integrierter SearXNG-Suche und lokal konfigurierbaren Modellen.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `itzcrazykns1337/vane:latest@sha256:a8555014a50eb23712ff3e49653872deb7517b44a72801440f136481eb436951` | 3000 |

## Zugang und Ersteinrichtung

- Geschützten Portalzugang verwenden und im Setup den lokalen Ollama-/OpenAI-kompatiblen Modellanbieter auswählen.
- Pro Installation erzeugt Insula: `KIUNIT_WEB_PASSWORD`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Der vorgeschaltete Webzugang verlangt `KIUNIT_WEB_USER` und das generierte `KIUNIT_WEB_PASSWORD`, auch während der Ersteinrichtung. Nur den app-Service veröffentlichen. Ein internes Backend nicht direkt über eine zweite Route freigeben.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/home/vane/data` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Kein nativer MCP-Server für diese Anwendung behauptet.

## Betrieb

- Das offizielle Standardimage enthält die Suchkomponente. Es wird kein zweiter Perplexica-Duplikateintrag erzeugt.
- Aktuelle Webrecherche benötigt Internet; Modellaufrufe können lokal bleiben. Die zusätzlich enthaltene SearXNG-Komponente steht unter AGPL-3.0.

Planungswert: 2 CPU, 4Gi RAM, 10Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/ItzCrazyKns/Vane
- https://github.com/ItzCrazyKns/Vane/blob/master/README.md
- https://github.com/ItzCrazyKns/Vane/blob/master/Dockerfile
