# Freigabe zur Ersetzung der bisherigen 304er-ChatGPT-Site

Der Nutzer hat am 10.12.2026 ausdrücklich freigegeben, die bisherige 304er-Site
`https://insula-unternehmens-katalog.augustinuswe-0114.chatgpt.site/`
vollständig durch den 100er-Katalog zu ersetzen und den alten Inhalt zu löschen.

## Sicherheitsreihenfolge für die Ersetzung

1. Sieben Custom-Images bauen und in einer OCI-Registry veröffentlichen.
2. Die sieben Manifest-Platzhalter automatisch auf immutable `@sha256:`-Referenzen patchen.
3. Release-Validierung muss **100/100 Manifeste** und **0 Platzhalter** melden.
4. Ersatz-Site zuerst als Vorschau ausliefern und `catalog.json` sowie alle 100
   `/kiunit-*/manifest.json` direkt per HTTPS prüfen.
5. Erst danach denselben Inhalt auf die bestehende ChatGPT-Site veröffentlichen.
6. Nach Veröffentlichung dieselben 101 JSON-Endpunkte erneut per HTTPS prüfen.
7. Erst bei erfolgreicher Prüfung gilt der alte 304er-Inhalt als ersetzt.

Diese Datei ist eine dokumentierte Freigabe, **kein Nachweis**, dass die ChatGPT-Site bereits geändert wurde.
