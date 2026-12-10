# Sieben Custom-OCI-Images – überarbeiteter Release-Prozess

Die sieben Images werden nicht mehr per Hand in die Manifeste geschrieben. Der Release-Workflow
baut sie aus den verifizierten Upstream-Quellen, pusht sie nach GHCR, liest den Registry-Digest
aus und ersetzt erst danach die `BUILD_REQUIRED`-Referenzen.

| App | Buildbasis | Releaseprüfung |
|---|---|---|
| Bonsai BIM | gepinntes LinuxServer-Blender 5.3.0-ls250; Bonsai 0.9.0-post1 wird über Blenders Extension-CLI in das persistente Profil installiert | Browser-Port 3000 + Extension-Liste |
| OpenHeatLoss | offizielles Root-Dockerfile aus `OpenHeatLoss/OpenHeatLoss` | PostgreSQL, Migration, HTTP 3000 |
| ERP-Handwerk | Root-Dockerfile aus `Winfo2024Kuhn/ERP-System-fuer-Handwerksbetriebe` | MariaDB + Runtime-ENV auf Insula |
| OpenGewerk | Root-Dockerfile aus `opengewerk/opengewerk`, inklusive Submodule | PostgreSQL, Migration, `/health`/Port 23700 |
| Carstio | Upstream-Quellcode + KI-Unit-Image mit PHP-FPM, Caddy, Composer und automatischer Migration | MariaDB + HTTP 8080, **keine Demo-Fixtures** |
| Openfront Dealership | Upstream-Quellcode + Node-22-Produktionsimage | PostgreSQL, Migration, HTTP 3000; S3-Werte erforderlich |
| ARK Core | offizielles Root-Dockerfile aus `EdwardSoaresJr/ark-core` | MySQL + Redis + `/setup` auf 8088 |

## Wichtig

In dieser ChatGPT-Laufzeit stehen weder Docker-Daemon noch ein beschreibbares OCI-Registry-Konto
oder ein Insula-Testcluster zur Verfügung. Deshalb wurden die sieben Images hier **nicht tatsächlich
gebaut oder gepusht**. Die Build-Rezepte und der CI-Workflow wurden statisch geprüft. Der Workflow
verweigert die Veröffentlichung der Site, solange auch nur ein `BUILD_REQUIRED`- oder
`REPLACE_OWNER`-Verweis in einem Manifest vorhanden ist.
