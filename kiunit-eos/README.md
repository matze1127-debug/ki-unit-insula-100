# Akkudoktor EOS – CasOS-Integration

**Status: Template vorbereitet – Deployment- und Funktionstest noch offen.**

Akkudoktor EOS ist das originale deutsche Open-Source-Energieoptimierungssystem des Akkudoktor-Projekts. Es plant Energieflüsse und Betriebszeiten für Photovoltaik, Batteriespeicher, Wärmepumpen, Elektrofahrzeuge und Haushaltsverbrauch. Es schaltet die Geräte nicht selbst.

- Upstream: https://github.com/Akkudoktor-EOS/EOS
- Offizielle Installationsanleitung: https://akkudoktor-eos.readthedocs.io/en/stable/develop/install.html
- Lizenz: Apache-2.0
- Image: `akkudoktor/eos:0.4.2` (offizieller Release-Tag)
- REST API: TCP 8503
- EOSdash: TCP 8504
- Persistente Daten: `/data`
- Architektur: amd64 und arm64 laut offiziellem Docker-Image

## CasOS-Bereitstellung

- Pro Kunde eine isolierte EOS-Instanz (Single Tenant).
- EOSdash wird über den automatisch erzeugten CasOS-Hostnamen und TLS-Ingress auf Port 8504 veröffentlicht.
- `EOS_SERVER__EOSDASH_PUBLIC_URL` wird auf genau diese externe HTTPS-Adresse gesetzt, damit Redirects hinter dem Reverse Proxy funktionieren.
- Die EOS REST API auf Port 8503 erhält nur einen internen ClusterIP-Service und keinen öffentlichen Ingress.
- Für jede Installation wird ein eigener zufälliger Kubernetes-Secret-Wert für `EOS_SERVER__EOSDASH_SESSKEY` erzeugt.
- Ein persistentes 20-GiB-Volume wird nach `/data` gemountet. Dort liegen Konfiguration, Messwerte, Prognosen und weitere Laufzeitdaten.
- Zeitzone ist standardmäßig `Europe/Berlin` und kann beim Anlegen angepasst werden.
- Die Pod-Seccomp-Einstellung folgt der offiziellen Docker-Empfehlung `seccomp=unconfined`.

## Interne Anbindung

Der interne Kubernetes-Service heißt nach dem CasOS-App-Namen `<app-name>-eos`. Home Assistant und Node-RED im selben Namespace können EOS unter folgender Adresse erreichen:

```
http://<app-name>-eos:8503
```

Aus einem anderen Namespace ist der vollständige Service-DNS-Namen zu verwenden:

```
http://<app-name>-eos.<eos-namespace>.svc.cluster.local:8503
```

Kein mDNS und kein Host-Networking sind für den Clusterbetrieb erforderlich. Home Assistant/Node-RED müssen Netzwerkzugriff auf den internen Service erhalten.

## Gerätesteuerung und Verantwortlichkeit

EOS berechnet Optimierungspläne und stellt sie über REST API und EOSdash bereit. Die tatsächliche Steuerung von Wechselrichter, Wallbox, Batterie, Wärmepumpe oder anderen Geräten bleibt in Home Assistant, Node-RED oder einer anderen dafür vorgesehenen Automatisierung. EOS allein ist keine Sicherheits- oder Anlagensteuerung.

## Vor Produktivfreigabe zu testen

1. CasOS-Preview und Deployment mit dem offiziellen Image-Tag 0.4.2.
2. EOSdash über die automatisch erzeugte HTTPS-Domain einschließlich Redirect und Session-Key.
3. API-Erreichbarkeit intern auf Port 8503; kein öffentlicher API-Ingress.
4. Neustart und Update mit unverändertem `/data`-Volume; Konfiguration und Messdaten müssen erhalten bleiben.
5. Anbindung aus Home Assistant und Node-RED.
6. CPU-/RAM-Verbrauch und Verhalten bei Optimierungsläufen.
7. Upstream-Docker-Ulimits: Die aktuelle Kubernetes-Konvertierung kann diese nicht direkt abbilden; Laufzeitverhalten prüfen.

Bis diese Punkte erfolgreich getestet sind, bleibt EOS im Katalog als nicht produktiv validierte Vorlage gekennzeichnet.
