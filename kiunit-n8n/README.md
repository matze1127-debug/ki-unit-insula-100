# n8n (Fair-Code) – Insula-Entwurf

**Lizenzfreigabe erforderlich.** n8n Sustainable Use License ist **keine OSI-Open-Source-Lizenz**. Die Vermietung einer Instanz, in der Kunden selbst Workflows editieren, bedarf nach n8n-Lizenz-FAQ einer kommerziellen Lizenz. Nicht ohne passende Rechte im Kundenkatalog freigeben. Offizielle Quellen:

- https://support.n8n.io/article/can-i-use-your-license-for-my-use-case
- https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker.md

## Installation

- Ein Insula-Deployment pro Kunde, ein n8n-Pod mit persistenter SQLite-Datei in `/home/node/.n8n`.
- Im Formular `N8N_PUBLIC_DOMAIN` passend zur DNS- und TLS-Zuordnung eintragen.
- Die vom Katalog generierte `N8N_ENCRYPTION_KEY` muss bei Upgrades erhalten bleiben.
- Der erste Login erfolgt ueber den normalen n8n-Einrichtungsdialog.
- Bei hoeheren Lasten PostgreSQL, separate Queue-Worker und Backups planen.

## Teststand

Manifest-Struktur lokal pruefbar; Image-Pull, Kubernetes-Start, Login und Kundenlizenz **nicht** getestet. Image-Tag festgelegt, Image-Digest noch nicht per Registry verifiziert.
