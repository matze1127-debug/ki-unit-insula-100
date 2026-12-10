# Keycloak

Single Sign-on, Benutzer, Gruppen, Rollen und OIDC/SAML für die Unternehmensanwendungen.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: Apache-2.0.
- Empfohlener Startwert: 2 CPU, 3Gi RAM, 10Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.
- Insula erzeugt und speichert diese Zugangswerte pro Installation: `POSTGRES_PASSWORD`, `KC_BOOTSTRAP_ADMIN_PASSWORD`.

## Ersteinrichtung

- Bootstrap-Administrator verwenden und ein dauerhaftes Administratorkonto anlegen.
- Je Kunde einen Realm und je Anwendung einen eigenen Client konfigurieren.

## MCP

Admin REST-API technisch anbindbar; Benutzerverwaltung ist eine gesondert berechtigte Administrationsfunktion.

## Quellen

- https://github.com/keycloak/keycloak
- https://www.keycloak.org/server/containers
- https://www.keycloak.org/docs-api/latest/rest-api/index.html
