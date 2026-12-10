# Uptime Kuma

Verfügbarkeitsmonitoring, Benachrichtigungen und Statusseiten.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MIT.
- Empfohlener Startwert: 1 CPU, 1Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.

## Ersteinrichtung

- Einrichtungsdialog der App beim ersten Öffnen abschließen.

## MCP

Kein geprüfter MCP-Server in diesem Paket.

## Hinweise

- Bei der Erstöffnung das lokale Administratorkonto anlegen.
- HTTP- und TCP-Monitore brauchen keine Hostprivilegien.

## Quellen

- https://github.com/louislam/uptime-kuma
- https://github.com/louislam/uptime-kuma/wiki
