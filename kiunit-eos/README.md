# Akkudoktor EOS – CasOS-Entwurf

**Status: Entwurf – Laufzeit- und Integrationsprüfung offen.**

Akkudoktor EOS ist ein Open-Source-Energieoptimierungssystem für Photovoltaik, Batteriespeicher, Wärmepumpen, Elektrofahrzeuge und weitere Haushaltsverbraucher.

- Upstream: https://github.com/Akkudoktor-EOS/EOS
- Dokumentation: https://akkudoktor-eos.readthedocs.io/
- Lizenz: Apache-2.0
- Upstream-Container: `akkudoktor/eos`
- EOS REST API: TCP 8503
- EOSdash: TCP 8504
- Persistente Daten: `/data`

## CasOS-Integration

- Ein EOS-Deployment pro Kunde.
- EOSdash wird über den CasOS-TLS-Ingress bereitgestellt.
- Die EOS-API bleibt zunächst intern und soll von Home Assistant oder Node-RED im Cluster-Netz angesprochen werden.
- EOSdash-Sitzungsschlüssel wird als Secret verwaltet.
- Persistente Daten werden im Volume `eos_data` gespeichert.

## Wichtige Abgrenzung

EOS erstellt optimierte Energie- und Ladepläne. Es schaltet Wechselrichter, Wallboxen, Batteriespeicher oder Wärmepumpen nicht selbst. Die eigentliche Gerätesteuerung muss über Home Assistant, Node-RED oder eine andere angebundene Automatisierung erfolgen.

## Freigabekriterien

Vor einer Freigabe müssen Image-Tag und Architektur geprüft, das Manifest in Insula gestartet, Login und EOSdash getestet, Datenspeicherung/Backup geprüft und die interne API-Anbindung an Home Assistant bzw. Node-RED validiert werden. Der Katalogeintrag ist deshalb zunächst nicht produktiv freigegeben.
