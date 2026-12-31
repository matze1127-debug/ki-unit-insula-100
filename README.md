# KI Unit 100 - Insula App Catalog

> **TEST / NOCH NICHT PRODUKTIV GETESTET**
>
> Dieses Repository ist ein technischer Teststand fuer den KI-Unit-100-Insula-Katalog.
> Die Anwendungen, Container-Images, One-Click-Installationen und die Integration in Insula sind noch nicht vollstaendig produktiv validiert.
> Das Repository darf derzeit nicht als freigegebener Produktivkatalog verstanden werden.

## Aktueller Status

- Zielumfang: 100 Anwendungen
- Status: Test / Release Candidate
- Produktivfreigabe: Nein
- Insula-One-Click-Livetest: noch nicht abgeschlossen
- Sieben Custom-Images: Build-/Publish-Prozess vorbereitet, aber noch nicht als vollstaendig produktiv getestet freigegeben
- Die bisherige 304er-ChatGPT-Site bleibt bis zur erfolgreichen Endpruefung unveraendert

## Release process

Der Release-Workflow soll die vorbereiteten Inhalte pruefen, die sieben Custom-OCI-Images bauen und veroeffentlichen, alle BUILD_REQUIRED- / REPLACE_OWNER-Platzhalter durch immutable sha256-Referenzen ersetzen und exakt 100 Manifeste validieren.

Erst nach erfolgreicher Pruefung von 100/100 Manifesten und 0 offenen Platzhaltern darf eine produktive Freigabe erfolgen.

Release-Candidate-Archiv SHA-256:
`941639438fb1e1f1f7b338e3c6f32338dd96da3671f53ad2c84e056425112a6f`


## CasOS-Ollama-Integration (31.12.2026)

Die ausgewählten KI-Anwendungen erhalten beim One-Click-Start den internen CasOS-Ollama-Endpunkt `http://ai-hxclg2-ollama.default.svc.cluster.local:11434`. Chatmodell: `qwen3:4b`; Embedding-Modell, wo passend: `nomic-embed-text:latest`.

- Automatisch vorbelegt: Open WebUI, AnythingLLM (Chat + Embeddings), Paperless-AI (Chat + RAG-Embeddings), Paperless-ngx AI, Agent Zero (Chatmodell), Vane (Ollama-API-Adresse), Khoj (OpenAI-kompatible API-Adresse), Langflow Assistant (Ollama-Basisadresse), AutoGen Studio (OpenAI-kompatible Standard-API) und Node-RED (OLLAMA_BASE_URL für Flows).
- App-interne Einrichtung bleibt erforderlich: Vane-Modellwahl, Khoj-Modellzuordnung, Langflow-Komponenten je Flow, n8n-Credentials/Nodes, Node-RED-Flows, AutoGen-Studio-Model-Client.
- Hermes bleibt bewusst ohne automatische Modellkonfiguration, bis der Ollama-Server nachweislich mindestens 64k Kontext bereitstellt. Ein Context-Pin in Hermes allein vergrößert den Ollama-Kontext nicht.
- Der Ollama-Dienst wird nicht öffentlich exponiert.

Diese Einträge sind statische One-Click-Konfigurationen. Die tatsächliche Erreichbarkeit, Modellverfügbarkeit und Laufzeitfunktion müssen im CasOS-Cluster separat getestet werden.
## Hinweis

Dieses GitHub-Repository ist derzeit ausdruecklich als **TEST** gekennzeichnet. Ein vorhandener GitHub-Link oder ein spaeterer GitHub-Pages-Link ist kein Nachweis fuer eine erfolgreich getestete Insula-Installation.

## Startzugänge für alle 100 Anwendungen (TEST)

[Startzugänge 100 Apps - Bestandsaufnahme](STARTZUGAENGE_100_TEST.md) dokumentiert pro Anwendung den aktuellen Administrator-/Login-Typ und ob ein Passwort automatisch erzeugt, erst bei der Einrichtung angelegt oder gar nicht benötigt wird. Es wurden **keine gemeinsamen `admin/admin`-Passwörter aktiviert**; die veröffentlichten Manifeste enthalten bewusst keine allgemein bekannten Zugangsdaten. Die Ersteinrichtung insbesondere von Hermes muss im Insula-Testcluster geprüft werden.

## One-Click-Standardisierung (16.12.2026)

[Installationsstandard und Tenant-Profil](docs/ONE_CLICK_STANDARD.md): 100/100 Vorlagen statisch abgeglichen, 37 Manifeste angepasst. Standard-Webbenutzer soweit unterstuetzt `admin`; Secret-Werte pro Deployment automatisch. Historischer Stand vor Folgeprüfung: 55 Vorlagen ohne nicht vorbelegte Pflichtfelder, 45 mit echten Pflichtangaben. Diese Zahlen sind keine Live-Testergebnisse. Historische SHA256SUMS und alte QA-Berichte gelten nur fuer das alte Release-Archiv. Alte Restore-Workflow-Ausfuehrung kann die neuen Manifeste ueberschreiben.

## Vollständige Folgeprüfung: keine Doppelkonfiguration

[Prüfbericht aller 100 Anwendungen](docs/NO_DOUBLE_CONFIGURATION_AUDIT.md): 100/100 einzeln statisch geprüft; 10 Vorlagen überarbeitet, 16 fachliche Installationsparameter entfernt, 6 vorhandene Standardwerte aus den Pflichtfeldern verschoben. 57 ohne unbelegte Pflichtfelder, 35 ausschließlich Tenant-/Routing-Daten, 8 mit echten technischen Abhängigkeiten. Hermes 1.0.4 und weitere KI-Apps konfigurieren Modelle und fachliche Verbindungen in ihrer eigenen Oberfläche. Sieben Images fehlen weiterhin. Keine Live-Freigabe. Die native Insula-Übernahme der 51 Tenant-/Routing-Felder bleibt eine Plattformaufgabe.
