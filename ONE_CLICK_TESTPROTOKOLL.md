# Verbindliches Abnahmeprotokoll je App

1. Manifest gegen exakt eingesetzte Insula-Version validieren.
2. OCI-Image aus einer Registry pullen und Digest gegen freigegebenen SHA-256 abgleichen.
3. Mit 1x Insula-Installaktion Domain, Storage, DB, Secrets erzeugen. Keine manuellen Nachkommandos.
4. Insula Ressourcen werden Ready (Pod, Deployment/Job, Ingress, Service, PVC, Secrets).
5. Browser-Login mit initialem Administrator und Passwortwechsel funktioniert.
6. Erster Nutzungsfall mit Daten speichern/lesen/Exportieren.
7. Dienst und VM/Node neu starten, Persistenz nachweisen.
8. Backup/Restore und Upgradepfad testen, keine ungewollte Datenloeschung.
9. TLS, WebSockets, Session, Security Headers und API-MCP pruefen.
10. Kritische Sondertests: Jitsi UDP10000 (Video zwischen getrennten Netzen), OpenEMS Hardware/Modbus, OpenECraft Browser + Projektserver, ERPNext Buchhaltung/HR.

**Noch kein einziger Laufzeit-Schritt wurde hier auf Insula durchgefuehrt.**
