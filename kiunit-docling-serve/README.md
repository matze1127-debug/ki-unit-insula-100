# Docling Serve

Lokale Dokumentkonvertierung, strukturierte Extraktion und OCR mit Weboberfläche und geschützter API.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `quay.io/docling-project/docling-serve-cpu:latest@sha256:8efb8120334648cf6afbfe56dd0eba8b766326237be437ca125cf09c44d7828c` | 5001 |

## Zugang und Ersteinrichtung

- /ui öffnen und den generierten DOCLING_SERVE_API_KEY in der Oberfläche beziehungsweise als X-Api-Key für API-Aufrufe setzen.
- Eine Testdatei konvertieren und das gewünschte Exportformat herunterladen.
- Pro Installation erzeugt Insula: `DOCLING_SERVE_API_KEY`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/data` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Authentifizierte OpenAPI-/REST-Schnittstelle für Konvertierungsjobs.

## Betrieb

- CPU-Image; kein GPU-Zugriff erforderlich. Erste Modellinitialisierung kann länger dauern.
- API-Anfragen benötigen den Schlüssel. Dokumente werden nicht automatisch an eine externe KI gesendet; optionale externe Viewer werden nicht automatisch geöffnet.

Planungswert: 4 CPU, 8Gi RAM, 20Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/docling-project/docling-serve
- https://github.com/docling-project/docling-serve/blob/main/docs/configuration.md
