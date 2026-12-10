# Falls keine neue URL möglich ist: sichere Aktualisierung der bestehenden ChatGPT-Site

Die bisherige 304er-Site lautet:
https://insula-unternehmens-katalog.augustinuswe-0114.chatgpt.site/

**Bis zur ausdrücklich gewollten und erfolgreich geprüften Umstellung unverändert lassen.**

1. Im ursprünglichen ChatGPT-Sites-Projekt zunächst eine Sicherung der vorhandenen 304er-Fassung bzw. der ursprünglichen Quellversion erzeugen. Das ursprüngliche vollständige ZIP stammt aus `KI_Unit_Insula_Erweiterungskatalog.zip`.
2. Die 100er-Website aus `KI_Unit_100_Netlify_Drop.zip` als **separate Vorschau/Staging-Site** bereitstellen (nicht die alte Site überschreiben). Alle Dateien müssen im Site-Root liegen: `index.html`, `catalog.json`, `apps.json`, `assets/` sowie 100 `kiunit-*/manifest.json`.
3. Unabhängig testen: `catalog.json` enthält genau 100 eindeutige `entries`, jeder Pfad `/<slug>/manifest.json` antwortet mit HTTP 200 und einer gültigen JSON-Datei mit `code == slug`. `tools/check_public_url.py <Staging-URL>` führt diese Prüfung automatisch aus.
4. Insula-Test: In einer nichtproduktiven Instanz Repository hinzufügen und synchronisieren; Eintragzahlen und Fehlermeldungen prüfen. Achtung: sieben Container-Images fehlen noch und 100 erfolgreiche One-Click-Installationen liegen NICHT vor.
5. Erst nach Staging-Prüfung mit vorhandenem Sites-Editor bzw. berechtigtem Veröffentlichungszugriff die Quelle der bestehenden Site durch den 100er-Stand ersetzen und veröffentlichen. Die alte URL muss gleich bleiben.
6. Nach der Umstellung erneut den kompletten HTTP-Test gegen die ursprüngliche öffentliche URL ausführen und einen Import-Sync in einer Test-Insula durchführen. Bei Abweichungen sofort die gesicherte 304er-Version erneut veröffentlichen.

**Keine Änderungen auf der bestehenden ChatGPT-Site wurden in dieser Bearbeitung durchgeführt.**
