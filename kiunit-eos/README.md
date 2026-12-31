# Akkudoktor EOS – CasOS-One-Click-Integration

**Katalogstatus: statisch geprüft; Deployment und Laufzeitverhalten müssen im CasOS-Cluster noch bestätigt werden.**

Akkudoktor EOS ist das originale deutsche Open-Source-Energieoptimierungssystem. Es berechnet optimierte Energie- und Betriebspläne für Photovoltaik, Batteriespeicher, Wärmepumpen, Elektrofahrzeuge und Haushaltsverbrauch. Die tatsächliche Gerätesteuerung bleibt in Home Assistant oder Node-RED.

- Upstream: https://github.com/Akkudoktor-EOS/EOS
- Offizielle Installationsanleitung: https://akkudoktor-eos.readthedocs.io/en/stable/develop/install.html
- Lizenz: Apache-2.0
- Container: `akkudoktor/eos:0.4.2`
- EOS REST API: TCP 8503, nur intern
- EOSdash: TCP 8504, über CasOS HTTPS-Ingress
- Persistente Daten: `/data`, PVC 20 GiB
- Architektur: amd64/arm64 laut Upstream-Container-Metadaten

## One-Click-Installation in CasOS

1. Im CasOS-App-Katalog **Akkudoktor EOS – Energy Optimization System** auswählen.
2. Installation starten. CasOS erzeugt App-Namen, Hostnamen und einen individuellen EOSdash-Session-Key automatisch.
3. Nach dem Deployment die von CasOS angezeigte HTTPS-Adresse öffnen.
4. In EOSdash unter **Config** die EOS-Ersteinrichtung abschließen und die benötigten Energie-, Wetter-, PV-, Batterie- und Verbrauchsdaten konfigurieren.

Die Standardzeitzone ist `Europe/Berlin`. Der Speicher bleibt über Neustarts und Container-Neuerstellungen am PVC erhalten. Für das Herunterfahren erhält der Pod 60 Sekunden, damit laufende Optimierungen kontrolliert beendet und Daten gespeichert werden können.

## Netzwerk und interne API

- CasOS veröffentlicht ausschließlich EOSdash über HTTPS auf Container-Port 8504.
- Die EOS REST API auf Port 8503 wird nur als Kubernetes-ClusterIP-Service bereitgestellt; es gibt dafür keinen öffentlichen Ingress und keine Host-Port-Freigabe.
- Der Service heißt `<CASOS-APP-NAME>-eos`.

Im selben Kubernetes-Namespace:
```
http://<CASOS-APP-NAME>-eos:8503
```

Aus einem anderen Namespace:
```
http://<CASOS-APP-NAME>-eos.<EOS-NAMESPACE>.svc.cluster.local:8503
```

Die API-Dokumentation ist intern unter `http://<SERVICE-DNS>:8503/docs` erreichbar. Den konkreten App-Namen und Namespace nach der CasOS-Installation aus den App-/Workload-Details übernehmen. Es wird keine externe Docker-Adresse, mDNS-Auflösung oder zusätzliche Portweiterleitung benötigt.

## Home Assistant und Node-RED

Beide Dienste laufen ebenfalls in CasOS und sprechen EOS direkt über die interne Service-Adresse auf Port 8503 an. In Home Assistant wird diese URL in der verwendeten EOS-Integration bzw. REST-Konfiguration als EOS-Basisadresse eingetragen. In Node-RED wird dieselbe URL als Basisadresse für HTTP-Requests verwendet.

Die konkrete Integration/Flow-Konfiguration richtet sich nach den tatsächlich verwendeten HA-Integrationen und Node-RED-Flows. EOS ist Planungsdienst, nicht Anlagen-Sicherheitssteuerung: Schaltfreigaben, Grenzwerte, Fallbacks und die reale Aktorsteuerung bleiben in Home Assistant/Node-RED.

## Technische Umsetzung

- Offizielles Upstream-Image, auf Release `0.4.2` festgesetzt.
- EOS API auf `0.0.0.0:8503`; EOSdash auf `0.0.0.0:8504`.
- `EOS_SERVER__EOSDASH_PUBLIC_URL` wird auf die automatisch erzeugte CasOS-HTTPS-Adresse gesetzt, damit Redirects hinter dem Reverse Proxy korrekt funktionieren.
- Pro Installation wird `EOS_SERVER__EOSDASH_SESSKEY` als eigener Kubernetes-Secret-Wert generiert.
- OpenBLAS/OMP/MKL-Threading wird auf jeweils einen Thread begrenzt.
- Pod-Seccomp folgt der offiziellen Upstream-Docker-Empfehlung `seccomp=unconfined`.
- Der Pod erhält 60 Sekunden Grace Period beim Beenden.

## Noch erforderliche Laufzeitabnahme

Der Katalog-Build prüft Manifest-Konvertierung und Ressourcenstruktur, ersetzt aber keinen echten Cluster-Test. Vor Freigabe als produktiv validiert müssen einmalig geprüft werden:

1. CasOS-Installation und Image-Pull.
2. EOSdash-HTTPS, Login/Session und Reverse-Proxy-Redirects.
3. API intern auf Port 8503; von außen darf Port 8503 nicht erreichbar sein.
4. Schreibzugriff auf `/data`, Neustart und Erhalt der Konfiguration.
5. API-Aufruf aus Home Assistant und Node-RED.
6. Stop/Restart während bzw. nach einem Optimierungslauf.
7. Upstream-Ulimits (`nproc` und `nofile`): Kubernetes-Konvertierung bildet diese Docker-Ulimits derzeit nicht direkt ab; Ressourcen- und Laufzeitverhalten daher im Cluster prüfen.

**Wichtig:** Der Eintrag ist für den CasOS-One-Click-Katalog vorbereitet und statisch validiert. Ein tatsächliches Deployment auf deinem CasOS-Cluster wurde durch den Katalog-Build nicht ausgeführt.
