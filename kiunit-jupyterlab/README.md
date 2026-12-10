# JupyterLab

Privater Python-/Data-Science-Arbeitsplatz mit JupyterLab, wissenschaftlichen Bibliotheken und Terminal.

**Status:** vollständige native Insula-Staging-Vorlage. Laufzeitabnahme noch offen.

## Dienste und Images

| Dienst | OCI-Image | Port / Ingress |
|---|---|---|
| app | `quay.io/jupyter/scipy-notebook:latest@sha256:335e171343034e5fcd477e03dde03aad5a56d3b1c84f49d457332a605bce29c9` | 8888 · Ingress |

## Erststart und Freigabe

1. Admin legt die Instanz mit den erforderlichen Parametern an und ordnet die gleiche HTTPS-Domain in Insula zu.
2. Im Loginformular JUPYTER_TOKEN eingeben. Danach Notebooks anlegen bzw. über den Dateibrowser hochladen und Python-Code ausführen.
3. Projektabhängigkeiten in einer reproduzierbaren Umgebung dokumentieren. Im persistenten Home installierte Benutzerpakete bleiben erhalten; Änderungen am Image-Dateisystem gehören in ein eigenes kontrolliertes Image.
4. Vor der Benutzerfreigabe Anmeldung, Speichern, Neustart und eine Wiederherstellung mit Testdaten abnehmen.

Automatisch generierte Zugangswerte und Schlüssel: `JUPYTER_TOKEN`. Sie werden als Instanzwerte erzeugt, nicht als gemeinsame Standardpasswörter mitgeliefert.

## Persistente Daten

| Volumenschlüssel | Mountpfad | Inhalt |
|---|---|---|
| `home` | `/home/jovyan` | Notebooks, Projektdateien, Benutzerkonfiguration und im Home installierte Pakete |

## MCP / KI-Anbindung

Kein MCP-Server in diesem Manifest installiert. Eine App-API allein ist keine MCP-Integration.

## Betrieb und Lizenz

**Anwendungslizenz:** BSD-3-Clause.

- Eigenständiges Infrastruktur-/Datenmodul: als solches im Katalog zählen, nicht als zusätzliche ERP-/Office-Suite. Der Betreiber entscheidet, welche Module eine Kunden-Appliance benötigt.
- Ein einziges JupyterLab-Profil wird gezählt: das offizielle SciPy-Notebook mit Python-Datenwerkzeugen. Es wird nicht künstlich in mehrere Bibliotheksvarianten aufgeteilt.
- Der Benutzer jovyan läuft als UID 1000 und erhält kein sudo. Das Paket besitzt weder Host-Mounts noch Docker-Socket. Notebooks führen bewusst Code innerhalb dieser Kundeninstanz aus.
- Die vorbereiteten Bibliotheken benötigen beim normalen Start keinen Paketdownload. Zusätzliche pip-/conda-Pakete benötigen einen freigegebenen lokalen Paketspiegel oder Netzwerkzugang.
- Staging-Vorlage: OCI-Images und Konfiguration sind statisch geprüft. Kein Containerstart, kein erfolgreicher Insula-Lauf und kein Wiederherstellungstest werden behauptet.
- Eine Instanz je Kunde, jeweils ein Replikat je Dienst. Datenbank und alle aufgeführten Dateivolumes konsistent gemeinsam sichern; generierte Schlüssel bei Wiederherstellung beibehalten.
- Der aktuelle native Insula-Renderer gibt die top-level ENV an alle Rollen weiter. Rollenabweichungen werden in vollständigen command-Arrays gesetzt; component.env_vars wird nicht vorausgesetzt.
- TLS und Domainzuordnung erfolgen durch Insula. Interne Datenbank-/Cache-Dienste erhalten keinen öffentlichen Ingress. Kein Docker-Socket, Host-Netzwerk oder privileged-Modus wird eingerichtet.
- Die Lizenzangabe bezieht sich auf die konkrete freie Anwendungsedition. Optionale kommerzielle Plugins, Cloud-Abonnements und Enterprise-Upgrades sind nicht Bestandteil dieser Vorlage; eine transitive SBOM-Prüfung aller Image-Pakete ist nicht erfolgt.

## Quellen

- [https://github.com/jupyterlab/jupyterlab](https://github.com/jupyterlab/jupyterlab)
- [https://jupyter-docker-stacks.readthedocs.io/en/latest/using/common.html](https://jupyter-docker-stacks.readthedocs.io/en/latest/using/common.html)
- [https://github.com/jupyter/docker-stacks/blob/main/images/scipy-notebook/Dockerfile](https://github.com/jupyter/docker-stacks/blob/main/images/scipy-notebook/Dockerfile)
- [https://github.com/jupyterlab/jupyterlab/blob/main/LICENSE](https://github.com/jupyterlab/jupyterlab/blob/main/LICENSE)
