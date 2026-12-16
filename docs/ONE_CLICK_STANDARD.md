# KIUnit 100 – standardisierte One-Click-Ersteinrichtung (TEST)

Stand: 16.12.2026. **Keine produktive Freigabe und kein Live-Installationsnachweis.**

## Ergebnis
- Historischer erster Prüfstand: 100/100 Manifeste gelesen, 37 Manifeste angepasst; 18 bisherige operator-Startbenutzer auf admin gesetzt; 60 optionale Parameter in Advanced settings verschoben.
- Nach der erneuten Prüfung: 57 Vorlagen ohne nicht vorbelegte Pflichtfelder, 35 mit ausschließlich Tenant-/Routing-Daten und 8 mit zusätzlichen technischen Abhängigkeiten. Siehe [vollständige Prüfung aller 100 Apps](NO_DOUBLE_CONFIGURATION_AUDIT.md). Das ist keine Aussage darüber, ob die App nach dem Start noch eine eigene Ersteinrichtung verlangt.
- 82 Vorlagen deklarieren mindestens ein automatisch erzeugtes Secret. Das kann ein Login-Passwort, Datenbankpasswort, API-Token oder Verschlüsselungsschlüssel sein.
- Bestehende Images, Dienste, Ports, Volumes, Authentifizierung und Secret-Generatoren wurden beibehalten. Keine gemeinsamen Standardpasswörter, keine Umgehung der Anmeldung.
- Die sieben Audit-Dateien in `docs/one-click-audit/` dokumentieren den historischen Stand; der neue Bericht [NO_DOUBLE_CONFIGURATION_AUDIT.md](NO_DOUBLE_CONFIGURATION_AUDIT.md) enthält den aktualisierten Pflichtfeldstand aller 100 Einträge.

## Installation und Startzugang
1. Insula Admin: Applications → Repositories → Repository synchronisieren.
2. Tenant: Applications → Catalog → Anwendung auswählen, Name und ggf. Pflichtfelder/Domain angeben, Standard-Speicherpfad und Ressourcen verwenden.
3. Start abwarten, zugeordnete Domain öffnen. Details → Configuration → Auge am jeweiligen Secret verwenden. Login nur über HTTPS. Bei Hermes: Benutzer **admin**, Passwort aus **HERMES_DASHBOARD_BASIC_AUTH_PASSWORD**. Nicht HERMES_DASHBOARD_BASIC_AUTH_SECRET verwenden.
4. App-spezifische Ersteinrichtung durchführen, wenn erforderlich; Änderungen an einem bestehenden Passwort grundsätzlich in der App, nicht durch blindes Ändern der Container-Variable. Bestehende Installationen nicht automatisch umstellen.

## Tenant-Daten statt wiederholter Eingaben
Upstream-Insula setzt die im Manifest deklarierten `parameters[].default` im Deploy-Dialog ein und unterstützt `advanced`; `env_vars.generated` erzeugt individuelle Secrets. Der geprüfte Deployer unterstützt `{{SERVICE:...}}`, `{{ENV:...}}`, `{{ENV_URLSAFE:...}}`, aber keine generischen Tenant-Mail-/Domain-Templatevariablen. Das Portalpasswort wird gehasht gespeichert und ist nicht im Klartext abrufbar. Ein Login-Passwort darf nicht an fremde App-Container weitergereicht werden.
   
Die Datei `docs/one-click-profile-map.json` enthält für 37 Apps 51 Zuordnungen ausschließlich zu Tenant-E-Mail und gewählter Domain. Modellserver, Modelle und fachliche Verbindungen werden in den Anwendungen selbst eingerichtet. Der Helfer `scripts/prepare_one_click.py` liest die Zuordnungen und erstellt die nicht-geheimen Konfigurationswerte, z. B.:

```bash
python3 scripts/prepare_one_click.py kiunit-hermes --hostname hermes.example.invalid
```

Die Beispielwerte sind zu ersetzen. Der Helfer ist **keine native Insula-Erweiterung**, liest keine Tenant-Konten, ruft keine API auf und startet keine Anwendung. Benötigte Zugangstoken bleiben Eingaben und werden nicht aus GitHub bezogen. Für echtes automatisches Vorbelegen im Installationsdialog muss Insula selbst die authentifizierte Tenant-E-Mail, die gewählte Route vor dem Deploy-Aufruf anhand der Mapping-Datei anwenden. Keine erfundenen Platzhalter in die Manifeste schreiben. SSO über OIDC ist die passende spätere Ergänzung, soweit die jeweilige App es unterstützt.

## Quellen
- https://insulahq.github.io/tenant/deployments-and-applications/
- https://insulahq.github.io/getting-started/first-tenant/
- https://github.com/insulahq/insula/blob/main/frontend/tenant-panel/src/components/DeployWorkloadModal.tsx
- https://github.com/insulahq/insula/blob/main/frontend/tenant-panel/src/components/ParameterForm.tsx
- https://github.com/insulahq/insula/blob/main/backend/src/modules/deployments/service.ts
- https://github.com/insulahq/insula/blob/main/backend/src/modules/deployments/k8s-deployer.ts

## Freigabesperre
Alle 100 Apps auf einem isolierten Insula-Testcluster frisch installieren, erste Anmeldung/Ersteinrichtung, Datenhaltung, Netzwerk, DNS/TLS und echte Secret-Anzeige prüfen. Vorhandene historische QA-Berichte und SHA256SUMS gehören zum früheren Release-Archiv und gelten **nicht** als Nachweis für diesen Commit. Den alten Restore-Workflow nicht manuell ausführen, da er die Änderungen wieder überschreiben würde. Ungeprüfte Images und Lizenzfragen bleiben offen.
