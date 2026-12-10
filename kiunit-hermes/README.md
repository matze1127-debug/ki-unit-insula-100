# Hermes Agent mit offizieller Webapp

Dieses Insula-Modul startet das offizielle Image 0.23.6 mit seiner vorgebauten Webapp auf Port 9120. Die Anmeldung ist bereits vor dem ersten Seitenaufruf aktiviert. Der installierte Agent nutzt einen separat bereitgestellten lokalen, OpenAI-kompatiblen Modellserver.

## Beim Bereitstellen

1. Den von Insula vergebenen beziehungsweise administrativ gesetzten Ingress-Hostnamen und `HERMES_WEBAPP_PUBLIC_URL` konsistent ausfüllen. Die URL wird von Insula nicht aus dem Hostnamen abgeleitet.
2. `HERMES_MODEL_BASE_URL` einschließlich `/v1` und eine tatsächlich auf dem Modellserver installierte `HERMES_MODEL`-ID setzen. `HERMES_MODEL_API_KEY` bleibt bei lokalem Ollama ohne Authentifizierung leer. Für einen geschützten Modellserver dessen tatsächlichen Schlüssel setzen; Hermes unterstützt den schlüssellosen Custom-Endpunkt nativ.
3. Die konkrete Quell-IP oder das dedizierte Netz des Ingress-Proxys in `HERMES_TRUSTED_PROXIES` eintragen. Dadurch kann Hermes HTTPS-Forwarding erkennen und sichere Anmeldecookies setzen.
4. Mit dem Benutzernamen `operator` beziehungsweise dem gewählten Namen und dem von Insula generierten `HERMES_DASHBOARD_BASIC_AUTH_PASSWORD` anmelden. Es gibt kein mitgeliefertes Passwort.

Die gebündelte Passwortanmeldung ist laut Hermes für LAN/VPN vorgesehen. Für eine öffentlich erreichbare Appliance die vorhandene OIDC-Konfiguration mit eigenem Identity Provider verwenden; Redirect-URI: `https://<hermes-host>/auth/callback`. Der OIDC-Client muss als öffentlicher Authorization-Code-Client mit PKCE (S256) angelegt sein; ein Client-Secret wird upstream nicht unterstützt. OIDC-Details und optionale weitere Einstellungen stehen in der [offiziellen Auth-Dokumentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/web-dashboard#authentication-gated-mode).

## Persistenz und Updates

`/opt/data` enthält Konfiguration, Profile, Erinnerungen, Skills, Sessions und Arbeitsdateien. Ein Gateway pro PVC. Profilnamen trennen Arbeitskontexte, sie ersetzen keine getrennten Kundendeployments. Das offizielle Image benötigt seinen root-Bootstrap und wechselt danach zu Benutzer `hermes` (UID 10000); der originale Entrypoint bleibt erhalten.

Der Startcode aktualisiert nur Webapp-Adresse, Proxy-Liste und eine ausdrücklich konfigurierte Crawl4AI-Verbindung. Eine vorhandene Modellkonfiguration bleibt erhalten. Ein tatsächlicher Modell-API-Schlüssel wird über `model.key_env` referenziert und nicht in die YAML kopiert. Die Login-Secrets und den Datenbestand gemeinsam sichern; keine neuen Secrets bei einem normalen Update generieren.

## MCP und Website-Import

`CRAWL4AI_MCP_URL` auf den tatsächlich erreichbaren SSE-Endpunkt `/mcp/sse` setzen und das Crawl4AI-Token als Secret übernehmen. Die beiden Apps besitzen unabhängige Secrets; es erfolgt kein automatischer Zugriff auf andere Namespaces. Konkrete Konfiguration und ein Arbeitsablauf stehen in [integrations/hermes](../integrations/hermes/README.md).

Mit `KIWIX_BASE_URL` aktiviert der Startcode zusätzlich die mitgelieferte eigene MIT-Bridge für die lokale Kiwix-Bibliothek. Sie wird direkt aus dem Manifest in den persistenten Datenbestand kopiert und nutzt den bereits im Hermes-Image enthaltenen MCP-SDK 2.3.0. Es ist kein Paketdownload, Containerbau oder Docker-Socket erforderlich. Die drei Werkzeuge listen Bücher, durchsuchen ein gewähltes Buch und lesen einen Artikel. Quelle und Tests: [integrations/kiwix-mcp](../integrations/kiwix-mcp/README.md).

Hermes führt lokale Agentenwerkzeuge innerhalb seines eigenen Containers aus. Es werden kein Host-Docker-Socket und keine Host-Verzeichnisse eingebunden. Für unterschiedliche Kunden jeweils ein eigenes Insula-Deployment verwenden.

## Prüfstand

Tag, Multiarch-Manifest-Digest, Entrypoint und Konfigurationsschlüssel wurden am 04.12.2026 gegen Primärquellen geprüft. `manifest.json` wird gegen das Insula-Schema validiert. Ein Docker-/Kubernetes-Laufzeittest war in dieser Umgebung nicht verfügbar. Betriebsfreigabe erfordert einen Start-, Login-, Modell- und MCP-Test auf der Zielappliance.

Quellen: [Docker und Webapp](https://hermes-agent.nousresearch.com/docs/user-guide/docker), [MCP-Konfiguration](https://hermes-agent.nousresearch.com/docs/reference/mcp-config-reference), [MIT-Lizenz](https://github.com/NousResearch/hermes-agent/blob/v0.23.6/LICENSE).
