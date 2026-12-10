# PairDrop

Dateien direkt zwischen Geräten im Browser übertragen.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: AGPL-3.0.
- Empfohlener Startwert: 1 CPU, 1Gi RAM, 5Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.

## Ersteinrichtung

- Website auf beiden Geräten öffnen und die Übertragung bestätigen.

## MCP

Kein geprüfter MCP-Server in diesem Paket.

## Hinweise

- WebRTC-Verbindungen hängen von Netzwerk und Firewall ab. Ein eigener TURN-Dienst ist nicht enthalten.

## Quellen

- https://github.com/schlagmichdoch/PairDrop
- https://docs.linuxserver.io/images/docker-pairdrop/
