# ERP-Handwerk

Upstream: https://github.com/Winfo2024Kuhn/ERP-System-fuer-Handwerksbetriebe

**BLOCKER: selbstgebautes OCI-Image fehlt. Das derzeitige Manifest ist nicht produktiv installierbar.**

Installationshinweis: Anwendung muss aus Upstream-Dockerfile gebaut werden; Laufzeit-ENV und echte Web-Pfade mit Upstream-Compose abgleichen.

Abnahme: Image Pull, Insula JSON Schema, Renderer/K8s-Deployment, First-run, Login, Rechte, Persistenz, Neustart, HTTPS/WS, Backup/Restore.
