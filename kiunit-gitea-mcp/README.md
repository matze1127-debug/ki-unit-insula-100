# Gitea MCP

Eigenständiger HTTP-MCP-Konnektor für lesenden Zugriff auf eine vorhandene Gitea-Instanz.

**Bereitstellung:** nativer Insula-Stack. Images sind per Registry-Digest festgelegt. Schema und Konfiguration sind statisch geprüft; kein Laufzeittest auf deiner Installation.

**Art:** Eigenständiges MCP-Integrationsmodul. **Lizenz:** MIT.

## Enthaltene Komponenten

| Komponente | Image | Interner Port |
|---|---|---|
| app | `caddy:2-alpine@sha256:003a97808e781aa9f7e75cc2f43d34d461099031faf5e20faefb9f61126836f0` | 8080 |
| backend | `docker.gitea.com/gitea-mcp-server:latest@sha256:2daf12dfa853bfc21f6f4754bca2612957c2acbc4288b03ddcce81e37f18ea18` | 8000 |

## Zugang und Ersteinrichtung

- Eine vorhandene Gitea-Instanz und einen auf die vorgesehenen Repositories beschränkten Lesetoken hinterlegen.
- Hermes mit dem HTTPS-Endpunkt /mcp und dem getrennt generierten MCP_ACCESS_TOKEN verbinden.
- Pro Installation erzeugt Insula: `MCP_ACCESS_TOKEN`. Die gespeicherten Werte für Anmeldung beziehungsweise API-Verbindungen auslesen; keine Beispielpasswörter verwenden.
- Clients senden `Authorization: Bearer <MCP_ACCESS_TOKEN>` an den app-Service. Nur dieser authentifizierte Zugang wird veröffentlicht; ob der Dienst REST oder MCP anbietet, steht im Abschnitt MCP / API.

## Persistenz

Dieser Dienst verarbeitet Daten ohne dauerhaften eigenen Datenbestand. Ergebnisse werden an den aufrufenden Client zurückgegeben.

## MCP / API

Offizieller Gitea-MCP-Server, Streamable HTTP unter /mcp. Das bereitgestellte Werkzeugset ist auf lesende Aktionen begrenzt.

Hermes-Konfiguration nach dem Bereitstellen (URL und Secret als Umgebungswerte hinterlegen):

```yaml
mcp_servers:
  gitea_mcp:
    url: ${KIUNIT_MCP_URL}
    headers:
      Authorization: Bearer ${KIUNIT_MCP_TOKEN}
    connect_timeout: 60
```

`KIUNIT_MCP_URL` ist `https://<App-Hostname>/mcp`; `KIUNIT_MCP_TOKEN` ist der generierte `MCP_ACCESS_TOKEN`. Der Client spricht mit dem fertigen HTTP-Dienst und benötigt keinen Docker-Socket.

## Betrieb

- Der Proxy prüft den MCP-Token und setzt gegenüber Gitea-MCP den dafür hinterlegten Gitea-Token. Die beiden Credentials sind bewusst verschieden.
- Read-only-Modus ist fest eingestellt; keine zweite Gitea-Installation und keine SaaS-Abhängigkeit.

Planungswert: 1 CPU, 512Mi RAM, 2Gi Speicher. Tatsächlicher Bedarf hängt von Daten, Modell und Parallelität ab.

## Quellen

- https://gitea.com/gitea/gitea-mcp
- https://gitea.com/gitea/gitea-mcp/src/tag/v1.13.0/README.md
