# Apache Tika

Dateiformate erkennen und Text/Metadaten inklusive vorhandener OCR-Komponenten per API extrahieren.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** API-/Infrastrukturdienst. **Lizenz:** Apache-2.0.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `apache/tika:latest-full@sha256:12a6b0332f1c047dc80489f336ca39fb2332e1810e75cc84e7b07a9b502c1cb0` | 9998 |

## Zugang und Ersteinrichtung

- Dokumente an die Tika-HTTP-API des app-Service senden; Bearer-Token aus MCP_ACCESS_TOKEN verwenden.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

Dieser Dienst verarbeitet Daten ohne dauerhaften eigenen Datenbestand. Ergebnisse werden an den aufrufenden Client zurückgegeben.

## MCP / API

Tika REST-API für Inhalt und Metadaten; eigener MCP-Adapter ist nicht behauptet.

## Betrieb

- Stateless Dokumentendienst; Ergebnisse speichert der aufrufende Client. Der generierte Token schützt eine REST-API, keinen MCP-Endpunkt.

Planungswert: 2 CPU, 3Gi RAM, 5Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://tika.apache.org/
- https://github.com/apache/tika-docker
- https://cwiki.apache.org/confluence/display/TIKA/TikaServer
