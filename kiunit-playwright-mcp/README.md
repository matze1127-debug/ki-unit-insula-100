# Playwright Browser MCP

Authentifizierte Browserwerkzeuge für Hermes mit dem zum Server passenden vorinstallierten Headless-Chromium.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Eigenständiges MCP-Integrationsmodul. **Lizenz:** Apache-2.0.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `mcr.microsoft.com/playwright/mcp:latest@sha256:2dfc17e08e8db54678ec965ce9ffb4100be0aa68135774d761bac9035ceb6668` | 8931 |

## Zugang und Ersteinrichtung

- Hermes mit dem geschützten /mcp-Endpunkt verbinden.
- Webseiten im isolierten Browserkontext bedienen; erzeugte Ausgabedateien liegen im persistenten Ausgabevolume.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

| Volume | Containerpfad |
|---|---|
| `output` | `/data/output` |

Daten und generierte Zugangswerte gemeinsam sichern; bei Updates bestehende Secrets erhalten.

## MCP / API

Offizieller Playwright-MCP-Server über HTTP /mcp, geschützt durch den generierten Bearer-Token.

Hermes-Konfiguration nach dem Bereitstellen (URL und Secret als Umgebungswerte hinterlegen):

```yaml
mcp_servers:
  playwright_mcp:
    url: ${KIUNIT_MCP_URL}
    headers:
      Authorization: Bearer ${KIUNIT_MCP_TOKEN}
    connect_timeout: 60
```

`KIUNIT_MCP_URL` ist `https://<App-Hostname>/mcp`; `KIUNIT_MCP_TOKEN` ist der generierte `MCP_ACCESS_TOKEN`. Der Client spricht mit dem fertigen HTTP-Dienst und benötigt keinen Docker-Socket.

## Betrieb

- Server und Chromium stammen aus demselben offiziellen Image; es werden keine inkompatiblen Browser-/npm-Versionen kombiniert.
- Browserprofile sind isoliert und nicht dauerhaft gespeichert. Die Docker-Variante des Herstellers verwendet Headless Chromium ohne dessen interne Sandbox; die Containergrenze bleibt bestehen.
- Kein Docker-Socket, kein Hostbrowser und keine übernommenen Benutzer-Cookies.

Planungswert: 2 CPU, 3Gi RAM, 10Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://github.com/microsoft/playwright-mcp
- https://github.com/microsoft/playwright-mcp/blob/main/README.md
