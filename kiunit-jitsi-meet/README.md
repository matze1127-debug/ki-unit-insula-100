# Jitsi Meet Videokonferenzen

Upstream: https://jitsi.github.io/handbook/docs/devops-guide/devops-guide-docker/

**Betriebsziel (Stand 31.12.2026): zunächst nur interne Konferenzen.** Der Zugriff soll über eine eigene DynDNS-Adresse und Portfreigaben an der FRITZ!Box erfolgen. Es ist vorerst kein allgemein öffentlicher Konferenzdienst vorgesehen.

## Geplante Erreichbarkeit

- DynDNS-Hostname zeigt auf die jeweils aktuelle öffentliche WAN-IP des Internetanschlusses.
- TCP 443 (HTTPS) wird an den Ingress/Web-Endpunkt des CasOS-Clusters weitergeleitet.
- TCP 80 wird nur benötigt, wenn es für HTTP-zu-HTTPS-Weiterleitung bzw. Zertifikatsausstellung verwendet wird.
- UDP 10000 wird für die Jitsi Videobridge (JVB) bis zum tatsächlichen JVB-Endpunkt durchgereicht. Die JVB muss diese öffentliche Adresse über `JVB_ADVERTISE_IPS` bekanntgeben.
- TCP 4443 ist ein optionaler TCP-Fallback für Medienverbindungen, falls er im gewählten Jitsi-Betrieb aktiviert und benötigt wird. Nicht pauschal freigeben.

Die endgültigen internen Zieladressen und Portzuordnungen werden erst nach Festlegung des JVB-Netzwerkmodus (z. B. NodePort/HostPort oder dedizierter UDP-LoadBalancer) eingetragen. Ein Kubernetes-Service vom Typ `ClusterIP` allein ist von der FRITZ!Box nicht direkt erreichbar und reicht für UDP 10000 nicht aus.

## Einschränkung auf interne Konferenzen / Sicherheit

DynDNS plus Portfreigabe macht den Dienst grundsätzlich aus dem Internet erreichbar. „Nur intern“ ist deshalb zusätzlich technisch durchzusetzen: vorzugsweise Zugriff über VPN oder eine geeignete IP-Zugriffsbeschränkung am vorgeschalteten Zugang. Vor Freigabe ist außerdem die Jitsi-Raum-/Gast-Authentifizierung zu konfigurieren und zu testen. Die derzeitige Template-Einstellung `ENABLE_AUTH=0` ist für einen offen aus dem Internet erreichbaren Dienst nicht als Schutz geeignet.

Für den internen Zugriff über denselben DynDNS-Namen muss geprüft werden, ob die FRITZ!Box NAT-Loopback unterstützt. Falls nicht, wird internes DNS (Split DNS) benötigt, das den DynDNS-Namen im LAN auf die interne Ingress-Adresse auflöst.

## Status und Abnahme

**Basis-Images aus offiziellen Quellen eingetragen; Live-Test ausstehend.** Jitsi bleibt im CasOS-Katalog zunächst Draft, bis die UDP-Anbindung und der vollständige Betrieb nachgewiesen sind.

Abnahme:
- DynDNS aktualisiert die öffentliche IP zuverlässig.
- TCP 443 (und bei Bedarf TCP 80) erreicht den Web-/Ingress-Endpunkt.
- UDP 10000 erreicht die JVB; Medienübertragung funktioniert in einem echten Testanruf.
- `JVB_ADVERTISE_IPS` enthält die korrekte öffentliche IP bzw. den geeigneten erreichbaren Endpunkt.
- Interner Zugriff funktioniert; Zugriff von nicht autorisierten externen Clients ist wie vorgesehen gesperrt.
- Image Pull, CasOS-Schema/Renderer, Kubernetes-Deployment, HTTPS/WebSocket, Authentifizierung, Persistenz, Neustart und Backup/Restore sind geprüft.
