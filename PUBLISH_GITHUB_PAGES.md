# Veröffentlichen als separates Insula-Repository

1. Ein neues **oeffentliches** GitHub-Repository anlegen, z.B. `kiunit-100-insula`. Alle Dateien im Hauptverzeichnis ablegen (nicht nur das ZIP).
2. GitHub Pages auf `Deploy from a branch`, `main`, `/(root)` setzen (oder enthaltenen GitHub-Actions Pages-Workflow nutzen).
3. URL `https://<konto>.github.io/kiunit-100-insula/` erst nach erfolgreichem HTTP-Test im Insula-Dialog **Applications -> Repositories** hinterlegen. Nicht `catalog.json` an die Basis-URL anhaengen.
4. Insula Sync, dann Tests der Manifeste und Installer. Nur Apps mit erfolgreichen Tests freigeben.

Wenn die vorherige ChatGPT-Site den 304er-Katalog ersetzen soll, braucht es Zugang zum urspruenglichen Site-Projekt. **Nicht loeschen**, bis Ersatzversion auf derselben URL erfolgreich als `catalog.json` und mindestens ein Manifest erreichbar ist.

Warnung: Sieben `BUILD_REQUIRED`-Containerreferenzen sind absichtlich ungueltig; diese im Katalog vor einem echten produktiven Import durch gebaute und signierte Images ersetzen. Das statische JSON allein ist keine One-Click-Garantie.
