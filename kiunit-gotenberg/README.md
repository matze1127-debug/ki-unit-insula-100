# Gotenberg PDF-API

HTML, Office-Dokumente und weitere Dateien lokal in PDF umwandeln.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** API-/Infrastrukturdienst. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `gotenberg/gotenberg:latest@sha256:656d0a5d892ae228756cbbcddb7d17065ced9d2de7d030c91f72bcb77bb73fcf` | 3000 |

## Zugang und Ersteinrichtung

- HTTP Basic Auth mit dem konfigurierten Benutzer und generierten Passwort verwenden.
- Dateien per Multipart an die passende Konvertierungsroute senden.
- Pro Installation erzeugt Insula: `GOTENBERG_API_BASIC_AUTH_PASSWORD`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.

## Persistenz

Dieser Dienst verarbeitet Daten ohne dauerhaften eigenen Datenbestand. Ergebnisse werden an den aufrufenden Client zurückgegeben.

## MCP / API

Geschützte PDF-Konvertierungs-API; kein nativer MCP-Server behauptet.

## Betrieb

- Stateless API; erzeugte PDFs speichert der Client. Kein interaktiver Office-Editor.

Planungswert: 2 CPU, 2Gi RAM, 5Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://gotenberg.dev/
- https://gotenberg.dev/docs/configuration
- https://github.com/gotenberg/gotenberg
