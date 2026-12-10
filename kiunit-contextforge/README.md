# IBM ContextForge

Eigener MCP-Gateway mit Verwaltung, Benutzern, verschlüsselten Verbindungsdaten und freigebbaren virtuellen MCP-Servern.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Anwendung. **Lizenz:** Apache-2.0.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `ghcr.io/ibm/mcp-context-forge:latest@sha256:63eaf2348f4008ba5427dd2e52da7321dcfb4f89b97ddbfef111deb8f6e41ef2` | 4444 |

## Zugang und Ersteinrichtung

- Öffentliche HTTPS-Basisadresse und Administrator-E-Mail beim Bereitstellen setzen.
- /admin öffnen und mit PLATFORM_ADMIN_EMAIL sowie dem generierten PLATFORM_ADMIN_PASSWORD anmelden. Die App kann anschließend einen individuellen Passwortwechsel verlangen.
- Gewünschte interne MCP-Dienste mit ihren Tokens registrieren, virtuelle Server erstellen und die von ContextForge ausgegebenen Endpunkte/Tokens an berechtigte Clients verteilen.
- Pro Installation erzeugt Insula: `JWT_SECRET_KEY`, `AUTH_ENCRYPTION_SECRET`, `PLATFORM_ADMIN_PASSWORD`, `DEFAULT_USER_PASSWORD`, `CSRF_SECRET_KEY`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `data` | `/data` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Native MCP-Verwaltung und Proxyfunktion. Nach Registrierung und Freigabe lautet der virtuelle Client-Endpunkt /servers/<Server-ID>/mcp; ein individueller Gateway-Token ist erforderlich.

## Betrieb

- SQLite und Memory-Cache sind für genau diese einzelne Gateway-Instanz vorgesehen. Kein nicht mitgelieferter Redis- oder PostgreSQL-Dienst wird vorausgesetzt.
- Private Netzwerkziele sind für die ausdrücklich registrierten Appliance-Dienste erlaubt; Loopback bleibt gesperrt. Gateway-Verwaltung nur berechtigten Administratoren geben.
- Verschlüsselungs- und JWT-Schlüssel mit der Datenbank sichern und bei Updates erhalten.
- Die native Benutzerverwaltung schützt die App; keine öffentliche Registrierung. Kundenspezifische virtuelle Server entstehen erst durch die Administratorfreigabe.

Planungswert: 2 CPU, 3Gi RAM, 15Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/IBM/mcp-context-forge
- https://github.com/IBM/mcp-context-forge/blob/main/.env.example
- https://github.com/IBM/mcp-context-forge/blob/main/README.md
