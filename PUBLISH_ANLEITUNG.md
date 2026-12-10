# KI Unit Top 100 – separater Website-Deploy

## Schnell: Netlify Drop ohne GitHub

1. ZIP `KI_Unit_100_Netlify_Drop.zip` herunterladen. Inhalt bei Bedarf entpacken; der oberste Ordner enthaelt `index.html`, `catalog.json`, `apps.json`, `assets/` und alle 100 `kiunit-*/manifest.json`.
2. https://app.netlify.com/drop oeffnen und den entpackten Ordner in die Drop-Zone ziehen. Nach Netlify-Dokumentation ist ein Erstdeploy auch ohne Konto moeglich; fuer dauerhafte Pflege sollte die Seite dem eigenen Konto zugeordnet werden.
3. Erst **nach erfolgreicher Netlify-Veröffentlichung** die individuell ausgegebene `https://...netlify.app/`-Basis-URL kopieren.
4. Direkt pruefen: `<basis>/catalog.json`, `<basis>/kiunit-hermes/manifest.json`, `<basis>/kiunit-jitsi-meet/manifest.json`, `<basis>/kiunit-moodle/manifest.json`.
5. In Insula `Applications -> Repositories -> Add Repository`, Basis-URL eintragen, synchronisieren. Ein Importtest ist ohne Insula-Testcluster NICHT nachgewiesen.

## Alternativ: GitHub Pages

- Neues oeffentliches Repository anlegen, alle Dateien aus `KI_Unit_100_GitHub_Pages_Repo.zip` ins Repository-Root hochladen, Branch `main`.
- `Settings -> Pages -> Source: GitHub Actions` aktivieren. Vorhandener Workflow `.github/workflows/pages.yml` validiert Daten und deployt.
- URL wird von GitHub erstellt, normalerweise `https://<account>.github.io/<repository>/`. Keine URL ohne echte Veroeffentlichung als verifiziert ausgeben.
- Bei Verwendung von GitHub Pages sollte der Repository-Root die `index.html` enthalten; `.nojekyll` ist vorhanden.

## WICHTIG

- Diese Fassung ist ein **technischer Entwurf**: 100 JSON-Manifeste, davon sieben mit nicht existierenden Platzhalter-Images; keine 100 erfolgreichen Live-Starts. Bei einem Katalogimport koennen die sieben Apps angezeigt werden, sind aber **nicht installierbar**, bevor diese Images gebaut und gepusht sind.
- n8n ist Fair-Code unter Sustainable Use License und **nicht** OSI-Open-Source. Kommerzieller SaaS- / White-Label-Einsatz bedarf Lizenzprüfung.
- Vor Produktivbetrieb alle 100 Anwendungen auf echter Insula-Instanz auf Installation, Login, Neustart, Persistenz, Isolation und Restore testen.
- Das bisherige 304er-Repository wird durch diese statische neue Website nicht geaendert.
