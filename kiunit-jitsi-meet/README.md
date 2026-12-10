# Jitsi Meet Videokonferenzen

Upstream: https://jitsi.github.io/handbook/docs/devops-guide/devops-guide-docker/

**Basis-Images aus offiziellen Quellen eingetragen; Live-Test ausstehend.**

Installationshinweis: Kritisch: UDP 10000 zur Video-Bridge muss mit LB/NodePort/Firewall nachweislich funktionieren. HTTP-Ingress allein reicht NICHT.

Abnahme: Image Pull, Insula JSON Schema, Renderer/K8s-Deployment, First-run, Login, Rechte, Persistenz, Neustart, HTTPS/WS, Backup/Restore.
