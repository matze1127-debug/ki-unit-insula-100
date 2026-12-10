# Gitea

Git-Repositories, Tickets, Dokumentation und Software-Zusammenarbeit.

## Bereitstellung

Dieses native Insula-Rezept enthält alle hier aufgeführten Komponenten. Es wurde statisch geprüft; eine Ausführung auf deinem Insula-Cluster steht noch aus.

- App-Lizenz: MIT.
- Empfohlener Startwert: 1 CPU, 2Gi RAM, 20Gi Speicher. Das ist eine Planungsvorgabe, kein Lasttest.
- Eine Installation je Kunde; Website/TLS im Tenant zuordnen.

## Ersteinrichtung

- Einrichtungsdialog der App beim ersten Öffnen abschließen.

## MCP

Offizieller Gitea MCP-Server mit persönlichem Access Token; Rechte je Repository begrenzen.

## Hinweise

- Dieses Profil bietet HTTPS-Git; kein zusätzlicher SSH-Port.
- Ersteinrichtung abschließen und danach öffentliche Registrierung deaktivieren.

## Quellen

- https://github.com/go-gitea/gitea
- https://docs.gitea.com/installation/install-with-docker-rootless
- https://gitea.com/gitea/gitea-mcp
