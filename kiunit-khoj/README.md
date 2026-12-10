# Khoj

Persönlicher KI-Wissensassistent mit lokaler Dokumentenbasis, eigener Suche und isoliertem Python-Sandboxdienst.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** AGPL-3.0; Terrarium MIT; PostgreSQL/pgvector PostgreSQL-Lizenz; SearXNG AGPL-3.0.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `ghcr.io/khoj-ai/khoj:latest@sha256:41aa881c957a035207c11da239dc436d0f8a0c6a72b372651c5a48e08127043a` | 42110 |
| database | `pgvector/pgvector:pg15@sha256:e0b617fffc06dd37323ee99873c7a8683f19f1dce34633670262b0113ce32638` | 5432 |
| sandbox | `ghcr.io/khoj-ai/terrarium:latest@sha256:caf9356305daf9f7f4e4a63ef1ce3a72dc2c0190cb8fdfa4e0e837d2298f19ce` | 8080 |
| search | `searxng/searxng:latest@sha256:a20a461d9fc6b6ac3715291d8aa2b180ba0ce479a0663cbe068a5ee95e77f7b9` | 8080 |

## Zugang und Ersteinrichtung

- Lokalen Modellendpunkt, Modell-ID, öffentlichen Hostnamen und Administrator-E-Mail beim Bereitstellen setzen.
- Mit dem generierten Portalzugang öffnen und Dokumente in den gemeinsamen Arbeitsbereich importieren.
- Die interne Khoj-Administration verwendet KHOJ_ADMIN_EMAIL und das generierte KHOJ_ADMIN_PASSWORD.
- Pro Installation erzeugt Insula: `KIUNIT_WEB_PASSWORD`, `POSTGRES_PASSWORD`, `KHOJ_ADMIN_PASSWORD`, `KHOJ_DJANGO_SECRET_KEY`, `SEARXNG_SECRET`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Der vorgeschaltete Webzugang verlangt `KIUNIT_WEB_USER` und das generierte `KIUNIT_WEB_PASSWORD`, auch während der Ersteinrichtung. Nur den app-Service veröffentlichen. Ein internes Backend nicht direkt über eine zweite Route freigeben.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `config` | `/root/.khoj` |
| `torch` | `/root/.cache/torch/sentence_transformers` |
| `huggingface` | `/root/.cache/huggingface` |
| `database` | `/var/lib/postgresql/data` |
| `search-config` | `/etc/searxng` |
| `search-cache` | `/var/cache/searxng` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Khoj bietet eine eigene App-/Chat-API. Eine zusätzliche universelle MCP-Fassade wird nicht behauptet.

## Betrieb

- Der offizielle Anonymous-Modus wird ausschließlich hinter dem generierten Portalzugang verwendet: ein gemeinsamer Wissensarbeitsbereich je Deployment, keine behauptete Trennung einzelner Portalbenutzer.
- PostgreSQL mit pgvector, interne SearXNG-Suche und Terrarium sind vollständig enthalten. Desktop-Computersteuerung und Docker-Socket bleiben ausgeschaltet.
- Erste Embedding-/Modell-Downloads benötigen Netzwerk oder vorbereitete Caches. Externe Websuche benötigt Internet; vorhandene Dokumente können lokal verarbeitet werden.

Planungswert: 4 CPU, 8Gi RAM, 40Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/khoj-ai/khoj
- https://github.com/khoj-ai/khoj/blob/master/docker-compose.yml
- https://github.com/khoj-ai/terrarium
- https://docs.ollama.com/api/openai-compatibility
