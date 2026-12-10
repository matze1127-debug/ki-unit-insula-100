#!/usr/bin/env python3
"""Build the source-attributed KI Unit admin catalog from actual native recipes.

Original build code: MIT. Imported metadata retains its documented source license.
No application is installed. The default published index contains prepared additions to the baseline catalogs.
"""
from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import hashlib
import io
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

MIN_INVENTORY = 350
CATALOG_ID = "ki-unit-insula-admin"
SOURCE_URLS = {
    "dokploy": "https://github.com/Dokploy/templates",
    "awesome": "https://github.com/awesome-selfhosted/awesome-selfhosted-data",
    "runtipi": "https://github.com/runtipi/runtipi-appstore",
}
DENIED = {
    "n8n", "dify", "directus", "nocodb", "invoiceninja", "invoice-ninja", "stirling-pdf", "stirlingpdf",
    "windmill", "appsmith", "fizzy", "budibase", "anytype", "affinepro", "affine-pro", "outline",
    "baserow-enterprise", "portainer-ee", "calcom-enterprise", "formbricks-enterprise", "akaunting",
    "rocketchat", "rocket-chat", "redisinsight", "mongodb", "mongo", "graylog", "elasticsearch",
    "alltube", "komga", "botpress", "emqx", "tube-archivist", "tubearchivist", "dumbbudget", "budgetboard", "budget-board",
    "coinio", "ihatemoney", "monica", "ghostfolio", "wise-mcp", "wisesheets", "openhabittracker", "life-console", "hortusfox",
    "joplin", "calcom", "cal-com", "baserow", "nocobase", "appflowy", "app-flowy", "firecrawl",
    "mikrotik", "mikrotik-chr-containerized", "carbone", "emby", "enterplace",
}
OSS = {
    "MIT", "Apache-2.0", "PostgreSQL", "AGPL-3.0", "AGPL-3.0-only", "AGPL-3.0-or-later", "GPL-3.0", "GPL-3.0-only", "GPL-3.0-or-later",
    "GPL-2.0", "GPL-2.0-only", "GPL-2.0-or-later", "LGPL-2.0", "LGPL-2.0-or-later", "LGPL-2.1", "LGPL-3.0",
    "MPL-2.0", "MPL-1.1", "BSD-2-Clause", "BSD-3-Clause", "BSD-4-Clause", "BSD-2-Clause-FreeBSD", "ISC", "Unlicense",
    "EUPL-1.2", "EPL-1.0", "EPL-2.0", "OSL-3.0", "Zlib", "ZPL-2.0", "CC0-1.0", "ECL-2.0", "CECILL-B", "IPL-1.0",
}
BAD_LICENSE = re.compile(r"business source license|server side public license|commons\s*clause|sustainable use license|functional source license|elastic license|non[- ]commercial license|fair source license", re.I)
BAD_TOPIC = re.compile(r"\b(anime|manga|bittorrent|torrent|usenet|jellyseerr|overseerr|radarr|sonarr|lidarr|readarr|prowlarr|sabnzbd|qbittorrent|deluge|jackett|bazarr|flaresolverr|metube|yt-dlp|youtube downloader|music streaming|audiobook|minecraft|palworld|valheim|enshrouded|terraria|factorio|steam games|game server|gaming server|game library|rom manager|retro gaming|dungeons|mangadex|plex server|jellyfin|navidrome|mealie|tandoor recipes|genealogy|baby tracking|pregnancy)\b", re.I)
INFRA_ONLY = {"postgres", "postgresql", "mysql", "mariadb", "redis", "valkey", "memcached", "rabbitmq", "nginx", "apache", "caddy", "bun", "deno", "php", "python", "node", "nodejs", "golang", "java", "fastapi", "django", "flask", "laravel"}
PRIORITY_NAMES = {
    "erpnext", "dolibarr", "odoo", "tryton", "erp5", "openproject", "redmine", "leantime", "taiga", "plane", "vikunja", "kanboard",
    "zammad", "glpi", "otrs", "osticket", "freescout", "chatwoot", "espocrm", "suitecrm", "civicrm", "twenty", "erxes",
    "invoiceplane", "crater", "fossbilling", "killbill", "frappebooks", "fireflyiii", "actualbudget", "kimai", "solidtime",
    "snipeit", "snipe-it", "inventree", "partkeepr", "openboxes", "openmaint", "maintenance", "traccar", "homebox", "shelf",
    "moodle", "classroomio", "chamilo", "canvas", "openedx", "ilias", "chamilo-lms", "koha", "dspace", "invenio",
    "nextcloud", "owncloud", "seafile", "pydio", "collabora", "onlyoffice", "bookstack", "docmost", "wikijs", "wiki-js", "dokuwiki", "mediawiki",
    "paperless", "paperless-ngx", "mayan-edms", "teedy", "papermerge", "docuseal", "documenso", "bentopdf", "pdfding",
    "formbricks", "limesurvey", "libreform", "formio", "ohmyform", "heyform", "surveyjs", "pretix", "attendize", "indico", "calcom", "easyappointments",
    "horilla", "orangehrm", "sentrifugo", "icehrm", "frappehr", "frappe-hrms", "gauzy", "erpnext-hrms",
    "activepieces", "node-red", "nodered", "huginn", "kestra", "temporal", "airflow", "nodered", "changedetection", "changedetection-io",
    "netbox", "nautobot", "zabbix", "prometheus", "grafana", "checkmk", "uptime-kuma", "gitea", "forgejo", "woodpecker", "jenkins", "gatus",
    "metabase", "superset", "redash", "umami", "matomo", "plausible", "countly", "goaccess", "nocobase", "grist", "baserow",
    "hermes", "ollama", "open-webui", "librechat", "anythingllm", "flowise", "langflow", "ragflow", "danswer", "onyx", "open-notebook",
    "searxng", "guacamole", "apache-guacamole", "openemr",
}
NATIVE_SOURCE = {
    "audacity": "https://github.com/audacity/audacity", "blender": "https://projects.blender.org/blender/blender",
    "darktable": "https://github.com/darktable-org/darktable", "freecad": "https://github.com/FreeCAD/FreeCAD",
    "gimp": "https://gitlab.gnome.org/GNOME/gimp", "inkscape": "https://gitlab.com/inkscape/inkscape",
    "kdenlive": "https://invent.kde.org/multimedia/kdenlive", "kicad": "https://gitlab.com/kicad/code/kicad",
    "krita": "https://invent.kde.org/graphics/krita", "libreoffice": "https://git.libreoffice.org/core",
    "node-red": "https://github.com/node-red/node-red", "kiwix": "https://github.com/kiwix/kiwix-tools",
    "open-webui": "https://github.com/open-webui/open-webui", "hermes": "https://github.com/NousResearch/hermes-agent",
}
NATIVE_CATEGORIES = {
    **dict.fromkeys(["adminer", "datasette", "sqlite-web", "jupyterlab", "rstudio", "shiny"], "Daten, Analysen & Formulare"),
    **dict.fromkeys(["rabbitmq", "nats", "artemis", "kafbat-ui", "trailbase"], "Infrastruktur & Entwicklerwerkzeuge"),
    **dict.fromkeys(["victoriametrics", "victorialogs", "prometheus", "alertmanager", "blackbox-exporter", "opentelemetry-collector", "jaeger", "zipkin"], "IT-Betrieb, Sicherheit & Monitoring"),
    **dict.fromkeys(["restic-rest-server", "rclone", "copyparty", "seaweedfs", "filebrowser", "opencloud"], "Dateien, Backup & Archiv"),
    "horilla": "Personal, Termine & Ressourcen", "kestra": "KI, Automatisierung & Integration",
    "languagetool": "Office & Zusammenarbeit", "unstructured": "Office, Wissen & Dokumente",
    "shlink": "Web, Portale & E-Commerce", "flaresolverr": "KI, Automatisierung & Integration",
    **dict.fromkeys(["freecad", "kicad", "blender"], "CAD, Konstruktion & 3D"),
    **dict.fromkeys(["gimp", "inkscape", "krita", "darktable", "kdenlive", "audacity", "penpot", "excalidraw", "drawio"], "Grafik, Medien & Gestaltung"),
    **dict.fromkeys(["libreoffice", "onlyoffice", "nextcloud"], "Office & Zusammenarbeit"),
    **dict.fromkeys(["erpnext", "dolibarr", "espocrm", "wallos"], "ERP, CRM & Finanzen"),
    **dict.fromkeys(["kimai", "kanboard", "vikunja", "tasks-md"], "Projekte, Aufgaben & Zeiterfassung"),
    **dict.fromkeys(["havewa", "homebox", "grocy", "spoolman"], "Handwerk, Service & Immobilien"),
    **dict.fromkeys(["hermes", "open-webui", "ollama-cpu", "qdrant", "libretranslate", "node-red", "crawl4ai", "grafana-mcp"], "KI, Automatisierung & Integration"),
    **dict.fromkeys(["archivebox", "freshrss", "pairdrop"], "Dateien, Backup & Archiv"),
    **dict.fromkeys(["keycloak", "vaultwarden", "uptime-kuma", "grafana", "librespeed", "privatebin"], "IT-Betrieb, Sicherheit & Monitoring"),
    **dict.fromkeys(["cura", "manyfold"], "CAD, Konstruktion & 3D"),
    **dict.fromkeys(["ardour", "digikam", "nomacs", "openshot", "rawtherapee", "shotcut", "vlc", "handbrake", "lychee", "piwigo", "jellyfin"], "Grafik, Medien & Gestaltung"),
    **dict.fromkeys(["calligra", "etherpad", "grist"], "Office & Zusammenarbeit"),
    **dict.fromkeys(["odoo", "ezbookkeeping", "actual", "fossbilling", "firefly-iii", "sure", "tryton", "invoiceplane", "invoiceshelf", "paymenter"], "ERP, CRM & Finanzen"),
    **dict.fromkeys(["openproject", "redmine", "taiga", "kaneo", "solidtime", "rallly"], "Projekte, Aufgaben & Zeiterfassung"),
    **dict.fromkeys(["inventree", "open-source-pos", "traccar", "lubelogger"], "Handwerk, Service & Immobilien"),
    **dict.fromkeys(["calibre", "calibre-web", "cops", "zotero", "raneto", "kavita", "booklore", "mediawiki", "otter-wiki", "mayan-edms", "pdfding"], "Office, Wissen & Dokumente"),
    **dict.fromkeys(["thunderbird", "ferdium", "pidgin", "thelounge", "apprise-api", "zammad", "freescout"], "Kommunikation & Kundenservice"),
    **dict.fromkeys(["filezilla", "doublecommander", "qdirstat", "syncthing", "xbackbone", "pwndrop", "seafile", "owncloud", "owncloud-infinite-scale", "linkwarden", "grimoire"], "Dateien, Backup & Archiv"),
    **dict.fromkeys(["sqlitebrowser", "mysql-workbench", "phpmyadmin", "cloudbeaver", "pgadmin", "pgweb", "pghero", "dbgate"], "Daten, Analysen & Formulare"),
    **dict.fromkeys(["github-desktop", "gitqlient", "vscodium", "firefox", "chromium", "librewolf"], "Infrastruktur & Entwicklerwerkzeuge"),
    **dict.fromkeys(["keepassxc", "wireshark", "remmina", "smokeping", "syslog-ng", "healthchecks", "glpi", "adguardhome-sync"], "IT-Betrieb, Sicherheit & Monitoring"),
}
URL_ALIASES = {
    "https://github.com/neosmemo/memos": "https://github.com/usememos/memos",
    "https://github.com/go-gitea/gitea": "https://github.com/go-gitea/gitea",
    "https://github.com/triliumnext/notes": "https://github.com/triliumnext/trilium",
    "https://github.com/zadam/trilium": "https://github.com/triliumnext/trilium",
    "https://github.com/blender/blender": "https://projects.blender.org/blender/blender",
}
MCP_LABELS = {
    "deployable-service": "MCP-Dienst im Katalog",
    "native": "Native MCP-Schnittstelle", "official-server": "Offizieller MCP-Server", "community-server": "Community-MCP",
    "api-adapter": "API-Adapter möglich", "file-workflow": "Datei-Workflow", "none": "Keine MCP-Anbindung belegt",
    "unreviewed": "MCP noch zu prüfen",
    "configuration-ready": "MCP vorbereitet · Konfiguration offen", "admin-setup": "MCP · Admin-Einrichtung nötig",
    "api-only": "API vorhanden · kein fertiger MCP", "client-only": "MCP-Client · kein eigener Server", "license-review": "MCP · Lizenzprüfung offen",
}
CATEGORY_RULES = [
    ("Handwerk, Service & Immobilien", r"field.service|maintenance|cmms|facility|property management|hausverwaltung|handwerk|real.estate|asset management|inventory|manufactur|fleet|erpnext|dolibarr|openmaint|inventree|snipe.it|shelf"),
    ("ERP, CRM & Finanzen", r"\berp\b|\bcrm\b|resource planning|accounting|invoice|billing|finance|budget|customer relationship|payment|bookkeeping|expense"),
    ("Personal, Termine & Ressourcen", r"human resources|\bhrm\b|\bhrms\b|payroll|employee|attendance|booking|scheduling|calendar|appointments|reservation|horilla|orangehrm"),
    ("Projekte, Aufgaben & Zeiterfassung", r"project.management|task.management|to.do|kanban|time.tracking|timetracking|issue.track|roadmap|agile|scrum|vikunja|kanboard|leantime"),
    ("Lernen & Veranstaltungen", r"learning|courses|e.learning|education|classroom|school|lms|conference|event.management|ticket.sales|pretix|attendize|indico"),
    ("Office, Wissen & Dokumente", r"document|wiki|knowledge|note.taking|office|pdf|signature|signing|ebook|library|books|bookstack|docmost|memos|trilium|kiwix"),
    ("Kommunikation & Kundenservice", r"communication|ticketing|helpdesk|support|chat|messaging|forum|social.network|video.conferenc|email|mailing|newsletter|matrix|jitsi|mattermost"),
    ("KI, Automatisierung & Integration", r"artificial intelligence|generative|\bai\b|\bllm\b|machine.learning|chatbot|agent|automation|workflow|integration|webhook|\bmcp\b|\brag\b|ollama|hermes|nodered"),
    ("Daten, Analysen & Formulare", r"analytics|analysis|business.intelligence|survey|polls|forms|data.visual|dashboard|spreadsheet|nocobase|grist|baserow|database.management"),
    ("Web, Portale & E-Commerce", r"e.commerce|storefront|shopping|cms|content.management|blog|website.builder|landing.page|web.publishing|headless.cms|wordpress|ghost|strapi|webshop"),
    ("Dateien, Backup & Archiv", r"file.transfer|file.sharing|file.manager|file.synchron|storage|backup|archive|archiving|digital.preservation|bookmark|link.sharing|feed.reader|rss|webdav|sftp"),
    ("Grafik, Medien & Gestaltung", r"design|\bcad\b|drawing|diagram|photo|image|video.edit|graphic|creative|digital.asset|presentation|blender|freecad|kicad|audacity|gimp|krita|inkscape|kdenlive|penpot|peertube|owncast"),
    ("IT-Betrieb, Sicherheit & Monitoring", r"monitor|security|password|authentication|identity|network|dns|proxy|firewall|remote.access|uptime|status.page|logging|observability|inventory|iot|surveillance|vpn|secret|certificate"),
]


def canonical(url):
    if not isinstance(url, str) or not url.startswith(("https://", "http://")):
        return ""
    p = urlsplit(url.strip()); host = p.netloc.lower().removeprefix("www.")
    parts = [x for x in p.path.split("/") if x]
    if host in {"github.com", "raw.githubusercontent.com"} and len(parts) >= 2:
        host, parts = "github.com", parts[:2]
    value = urlunsplit(("https", host, "/" + "/".join(parts), "", "")).rstrip("/").removesuffix(".git").lower()
    return URL_ALIASES.get(value, value)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def json_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def git_head(path):
    result = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=5)
    return result.stdout.strip() if result.returncode == 0 else None


def corrected_primary_license(record):
    """Use the first license heading; GPL v3 mentions AGPL later in section 13."""
    declared = str(record.get("license", "UNKNOWN")); text = record.get("licenseText", "")
    if re.search(r"CARBONE CODE LICENSE|explicitly not an open.source license", text[:5000], re.I): return "NON-OSS"
    if declared in {"NON-OSS", "UNVERIFIED", "UNKNOWN"} or BAD_LICENSE.search(text):
        return declared if declared in {"UNVERIFIED", "UNKNOWN"} else "NON-OSS"
    head = text[:5000]
    apache = re.search(r"Apache\s+License\s+Version\s+2\.0", head, re.I)
    mozilla = re.search(r"Mozilla Public License\s+Version\s+2\.0", head, re.I)
    match = re.search(r"GNU\s+(AFFERO\s+|LESSER\s+)?GENERAL PUBLIC LICENSE\s+(?:Version\s+)?([123](?:\.1)?)", head, re.I)
    if apache and (not match or apache.start() < match.start()): return "Apache-2.0"
    if mozilla and (not match or mozilla.start() < match.start()): return "MPL-2.0"
    if match:
        prefix = "AGPL" if "AFFERO" in (match[1] or "").upper() else "LGPL" if "LESSER" in (match[1] or "").upper() else "GPL"
        number = match[2] if "." in match[2] else match[2] + ".0"
        return prefix + "-" + number
    return declared


def category(name, tags, description):
    # Source categories and title take precedence over incidental prose such as
    # "enterprise" (which must never be treated as an ERP match).
    for text in (" ".join([name, *tags]).lower(), description.lower()):
        for label, pattern in CATEGORY_RULES:
            if re.search(pattern, text, re.I): return label
    return "Infrastruktur & Entwicklerwerkzeuge"


def name_key(name):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\s*\((?:unofficial|community|ce)\)|\s+community edition$", "", name.lower()))


def forbidden(slug, name, url, tags, description):
    compact = re.sub(r"[^a-z0-9]", "", slug.lower())
    if any(compact == re.sub(r"[^a-z0-9]", "", x) for x in DENIED | INFRA_ONLY):
        return True
    if any(part in canonical(url).split("/") for part in DENIED):
        return True
    text = " ".join([slug, name, *tags, description])
    if BAD_TOPIC.search(text) or any(t.startswith("Games") for t in tags):
        return True
    if re.search(r"\b(enterprise edition|pro edition|paid version|cracked|unlocked pro)\b", text, re.I):
        return True
    return False


def unsupported_compose_license(path):
    """Reject known non-OSS stack components; this is not a full image audit."""
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        match = re.match(r"\s*image:\s*['\"]?([^'\"\s#]+)", line)
        if not match: continue
        image = match[1].lower()
        if re.search(r"(?:^|/)redis:7(?:\.4[^@]*|(?:-alpine)?)(?:@|$)", image):
            return "Redis-7.4-/7-Referenz ohne nachgewiesene OSS-Lizenzoption"
        if re.search(r"(?:^|/)(?:mongo|mongodb)(?::|/)|redis/redis-stack|grafana/grafana-enterprise|(?:^|/)elasticsearch(?::|/)", image):
            return "Bekannte nicht rein OSS-belegte Datenbank-/Enterprise-Imagefamilie"
    return None


def score(record):
    points = 0
    if record.get("licenseEvidence") == "primary-license-file": points += 30
    if record.get("dokployBlueprint"): points += 25
    if record.get("runtipiId"): points += 7
    if record.get("awesomeSlug"): points += 10
    if record.get("archived"): points -= 100
    points += min(16, int(math.log10(max(1, record.get("stars", 0))) * 4))
    if record["slug"] in PRIORITY_NAMES or re.sub(r"[^a-z0-9]", "", record["name"].lower()) in {re.sub(r"[^a-z0-9]", "", x) for x in PRIORITY_NAMES}: points += 65
    if record["category"] in {"ERP, CRM & Finanzen", "Handwerk, Service & Immobilien", "Office, Wissen & Dokumente", "Lernen & Veranstaltungen", "Projekte, Aufgaben & Zeiterfassung", "Personal, Termine & Ressourcen"}: points += 18
    if record["category"] == "Infrastruktur & Entwicklerwerkzeuge": points -= 12
    if any(t in {"Recipe Management", "Health and Fitness", "Travel Organization", "Genealogy", "Media Streaming - Audio Streaming", "Media Management"} for t in record.get("tags", [])): points -= 70
    return points


def collect_candidates(source, root):
    cache = root / "third_party/awesome-selfhosted-data/catalog-candidate-data.json"
    if not (source / "dokploy-templates/blueprints").is_dir():
        if not cache.is_file(): raise SystemExit("No source checkouts or bundled candidate snapshot found; supply --sources.")
        saved = json.loads(cache.read_text(encoding="utf-8"))
        return saved["candidates"], saved["sourceCommits"], {}
    import yaml
    primary = {canonical(k): v for k, v in json.loads((source / "primary_licenses.json").read_text()).items()}
    awesome = {}
    for path in sorted((source / "awesome-selfhosted-data/software").glob("*.yml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        key = canonical(data.get("source_code_url"))
        if key: awesome[key] = (path.stem, data)
    dokploy = {}
    for path in sorted((source / "dokploy-templates/blueprints").glob("*/meta.json")):
        try: data = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError): continue
        links = data.get("links") or {}; key = canonical(links.get("github") or links.get("gitlab"))
        if key and (path.parent / "docker-compose.yml").is_file():
            previous = dokploy.get(key)
            if previous is None or len(path.parent.name) < len(previous[0]): dokploy[key] = (path.parent.name, data)
    runtipi = {}
    for path in sorted((source / "runtipi-appstore/apps").glob("*/config.json")):
        try: data = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError): continue
        key = canonical(data.get("source"))
        if key and data.get("available", True): runtipi[key] = (path.parent.name, data)
    candidates = []
    for url in sorted(set(awesome) | set(dokploy) | set(runtipi)):
        a_slug, a = awesome.get(url, (None, {})); d_slug, d = dokploy.get(url, (None, {})); t_slug, t = runtipi.get(url, (None, {}))
        p = primary.get(url); licenses = list(a.get("licenses") or [])
        if any(lic not in OSS for lic in licenses): continue
        if p:
            chosen = corrected_primary_license(p)
            if chosen not in OSS: continue
            licenses = [chosen]
        if not licenses or any(lic not in OSS for lic in licenses): continue
        name = a.get("name") or d.get("name") or t.get("name"); slug = a_slug or d_slug or t_slug
        description = a.get("description") or d.get("description") or t.get("short_desc") or t.get("description") or ""
        tags = list(dict.fromkeys([*(a.get("tags") or []), *(d.get("tags") or []), *(t.get("categories") or [])]))
        if not name or not slug or forbidden(slug, name, url, tags, description): continue
        if a.get("archived"): continue
        links = d.get("links") or {}
        excluded_compose = unsupported_compose_license(source / "dokploy-templates/blueprints" / d_slug / "docker-compose.yml") if d_slug else None
        record = {
            "slug": slug, "name": name, "sourceUrl": url, "websiteUrl": a.get("website_url") or links.get("website") or t.get("website") or url,
            "documentationUrl": links.get("docs") or a.get("website_url") or url, "description": description, "tags": tags,
            "licenses": licenses, "licenseEvidence": "primary-license-file" if p and p.get("licenseText") else "oss-catalog-metadata",
            "licenseUrl": p.get("licenseUrl") if p else url, "licenseTextSha256": hashlib.sha256(p["licenseText"].encode()).hexdigest() if p and p.get("licenseText") else None,
            "awesomeSlug": a_slug, "dokployBlueprint": None if excluded_compose else d_slug, "runtipiId": t_slug,
            "excludedComposeReason": excluded_compose,
            "platforms": a.get("platforms") or (["Docker"] if d_slug or t_slug else []),
            "stars": int(a.get("stargazers_count") or 0), "archived": False,
            "upstreamRelease": (a.get("current_release") or {}).get("tag") or d.get("version") or t.get("version"),
            "upstreamUpdatedAt": a.get("updated_at"), "metadataAttribution": "awesome-selfhosted contributors (CC-BY-SA-3.0)" if a_slug else "Dokploy contributors (MIT)" if d_slug else "Runtipi contributors (GPL-3.0 metadata source)",
        }
        record["category"] = category(name, tags, description); record["selectionScore"] = score(record)
        candidates.append(record)
    commits = {k: git_head(source / folder) for k, folder in [("dokploy", "dokploy-templates"), ("awesome", "awesome-selfhosted-data"), ("runtipi", "runtipi-appstore")]}
    cache.parent.mkdir(parents=True, exist_ok=True)
    json_write(cache, {"dataLicense": "CC-BY-SA-3.0 for the adapted metadata compilation; original source notices retained", "sourceCommits": commits, "candidates": candidates})
    return candidates, commits, primary


def native_validation(root):
    command = [sys.executable, str(root / "scripts/validate_catalog.py"), str(root), "--report", "-", "--native-renderer", "auto"]
    result = subprocess.run(command, capture_output=True, text=True, timeout=55)
    try: return json.loads(result.stdout)
    except ValueError: raise SystemExit("Native validator returned no JSON; cannot determine selection eligibility.")


def native_entries(root, candidates, validation):
    by_url = {c["sourceUrl"]: c for c in candidates}; by_slug = {c["slug"]: c for c in candidates}
    prior_path = root / "admin-registry.json"
    prior = {r["id"]: r for r in json.loads(prior_path.read_text(encoding="utf-8")).get("entries", [])} if prior_path.is_file() else {}
    schema_available = validation.get("schema", {}).get("status") in {"passed", "failed"}
    statuses = {row["code"]: row for row in validation.get("entries", [])}
    native_cases = collections.defaultdict(list)
    for row in validation.get("nativeRenderer", {}).get("cases", []): native_cases[row["entry"]].append(row["status"])
    records = []; native_urls = set(); native_names = set()
    for path in sorted(root.glob("kiunit-*/manifest.json")):
        manifest = json.loads(path.read_text(encoding="utf-8")); code = manifest["code"]; suffix = code.removeprefix("kiunit-")
        metadata_path = path.with_name("metadata.json"); metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.is_file() else {}
        urls = metadata.get("sourceUrls") or []; source_url = NATIVE_SOURCE.get(suffix) or metadata.get("applicationSource") or manifest.get("url")
        if not source_url:
            source_url = next((u for u in urls if urlsplit(u).netloc in {"github.com", "gitlab.com", "gitlab.gnome.org", "invent.kde.org"}), None)
        matching = by_url.get(canonical(source_url)) or by_slug.get(suffix) or by_slug.get({"paperless": "paperless-ngx", "ollama-cpu": "ollama", "wikijs": "wiki-js"}.get(suffix, ""))
        source_url = canonical(source_url or (matching or {}).get("sourceUrl") or manifest.get("url"))
        if not source_url: raise SystemExit(f"Native entry {code} has no traceable source URL")
        license_name = str(metadata.get("license") or "Lizenzprüfung offen")
        exception = suffix == "open-webui"
        license_hold = bool(metadata.get("licenseReviewRequired") or metadata.get("standardApprovalEligible") is False or suffix == "crawl4ai")
        has_oss_core = any(re.search(r"(?<![A-Za-z0-9])" + re.escape(token) + r"(?![A-Za-z0-9])", license_name) for token in OSS)
        if not exception and (not has_oss_core or BAD_LICENSE.search(license_name)): license_hold = True
        if suffix in DENIED: license_hold = True
        previously_validated = prior.get(code, {}).get("nativeStaticValidated") is True and prior.get(code, {}).get("manifestSha256") == sha(path) and metadata_path.is_file() and prior.get(code, {}).get("metadataSha256") == sha(metadata_path)
        static_passed = statuses.get(code, {}).get("staticStatus") == "passed" and (schema_available or previously_validated)
        cases = native_cases.get(code, []); renderer_passed = bool(cases) and all(v == "passed" for v in cases)
        eligible = static_passed and renderer_passed and not license_hold and bool(metadata)
        mcp = metadata.get("mcp") or {"status": "unreviewed"}
        mcp_status = mcp.get("status", "unreviewed")
        record = {
            "id": code, "nativeCode": code, "name": manifest["name"], "canonicalName": (matching or {}).get("name", manifest["name"]),
            "sourceUrl": source_url, "websiteUrl": manifest.get("url", source_url), "documentationUrl": manifest.get("documentation", source_url),
            "description": manifest["description"], "tags": manifest.get("tags", []),
            "category": NATIVE_CATEGORIES.get(suffix) or category(manifest["name"], [(matching or {}).get("category", ""), *manifest.get("tags", [])], manifest["description"] + " " + (matching or {}).get("description", "")),
            "license": license_name, "licenseKind": "approved-exception" if exception else "review-required" if license_hold else "open-source",
            "licenseEvidence": "native-project-review", "licenseUrl": (matching or {}).get("licenseUrl") or next((u for u in urls if "LICENSE" in u.upper()), source_url),
            "status": "native-license-review" if license_hold else "native-prepared" if static_passed else "native-incomplete",
            "approvalEligible": eligible, "runtimeValidation": "not-run", "runtimeTested": False,
            "manifestPath": f"{code}/manifest.json", "manifestSha256": sha(path), "readmePath": f"{code}/README.md",
            "metadataPath": f"{code}/metadata.json", "metadataSha256": sha(metadata_path) if metadata_path.exists() else None,
            "nativeStaticValidated": static_passed, "nativeRendererValidated": renderer_passed,
            "schemaValidationEvidence": "current-original-schema" if schema_available else "unchanged-previous-snapshot" if previously_validated else "unavailable",
            "mcp": {"status": mcp_status, "label": MCP_LABELS.get(mcp_status, mcp_status), "description": mcp.get("description", ""), "sourceUrls": mcp.get("sourceUrls", []), "runtimeVerified": False},
            "notes": metadata.get("notes", []), "setupSteps": metadata.get("setupSteps", []), "sourceUrls": urls,
            "images": [c["image"] for c in manifest["components"]], "resources": manifest.get("resources", {}),
            "templateVersion": manifest["version"], "componentCount": len(manifest["components"]),
            "entryKind": metadata.get("entryKind") or ("mcp-connector" if suffix.endswith("-mcp") or suffix in {"filesystem-mcp", "memory-mcp", "git-mcp", "contextforge"} else "infrastructure-module" if manifest.get("type") == "service" else "application"),
            "dokployBlueprint": (matching or {}).get("dokployBlueprint"), "awesomeSlug": (matching or {}).get("awesomeSlug"),
            "runtipiId": (matching or {}).get("runtipiId"), "composePath": None,
            "metadataAttribution": metadata.get("metadataAttribution") or "KI Unit native manifest metadata; linked upstream sources",
            "templateLicense": metadata.get("templateLicense","MIT – eigenständige Vorlage; Anwendungen separat lizenziert"),
        }
        records.append(record); native_urls.add(source_url); native_names.add(name_key(record["canonicalName"]))
    return records, native_urls, native_names


def review_entry(candidate):
    c = candidate
    notes = ["Reviewkandidat: kein natives Insula-Manifest, nicht im Freigabeexport auswählbar.", "Für den Betrieb: OSS-Edition, Lizenzumfang, Image, Geheimnisse, persistente Daten, Routing, Backup und erster Start projektspezifisch abnehmen."]
    if c.get("dokployBlueprint"): notes.append("Die beigelegte Compose-Vorlage stammt unverändert aus Dokploy. Dessen Variablen und Plattformkonfiguration sind keine Insula-Parameter.")
    if c["licenseEvidence"] != "primary-license-file": notes.append("OSS-Lizenz aus dem referenzierten Community-Datensatz; der konkrete Release und optionale Erweiterungen sind vor der Produktfreigabe anhand der Primärquelle zu prüfen.")
    if c.get("excludedComposeReason"): notes.append("Das gefundene Drittanbieter-Stackrezept wurde nicht beigelegt: " + c["excludedComposeReason"] + ". Für das freie Anwendungsprojekt ein gesondertes OSS-Deploymentprofil prüfen.")
    return {
        "id": "review-" + c["slug"], "nativeCode": None, "name": c["name"], "canonicalName": c["name"],
        "sourceUrl": c["sourceUrl"], "websiteUrl": c["websiteUrl"], "documentationUrl": c["documentationUrl"],
        "description": c["description"], "tags": c["tags"], "category": c["category"], "license": " / ".join(c["licenses"]),
        "licenseKind": "open-source", "licenseEvidence": c["licenseEvidence"], "licenseUrl": c["licenseUrl"],
        "status": "review-candidate", "approvalEligible": False, "runtimeValidation": "not-run", "runtimeTested": False,
        "manifestPath": None, "manifestSha256": None, "readmePath": None, "metadataPath": None, "metadataSha256": None,
        "nativeStaticValidated": False, "nativeRendererValidated": False,
        "mcp": {"status": "unreviewed", "label": MCP_LABELS["unreviewed"], "description": "Projekt-API und geeigneten MCP-Server oder Adapter gesondert prüfen; keine pauschale MCP-Zusage.", "sourceUrls": [], "runtimeVerified": False},
        "notes": notes, "setupSteps": [], "sourceUrls": [c["sourceUrl"]], "images": [], "resources": {},
        "templateVersion": c.get("upstreamRelease"), "componentCount": None,
        "dokployBlueprint": c.get("dokployBlueprint"), "awesomeSlug": c.get("awesomeSlug"), "runtipiId": c.get("runtipiId"),
        "composePath": None, "metadataAttribution": c["metadataAttribution"],
    }


def required_extras(root):
    specifications = [
        ("scribus", "Scribus", "https://github.com/scribusproject/scribus", "GPL-2.0-or-later", "Grafik, Medien & Gestaltung", "Freies Desktop-Publishing für Broschüren, Flyer, Geschäftsberichte und druckfähige PDFs.", "build-profile", "Eigenes Browserdesktop-Image und Workflow-Abnahme erforderlich; kein verifiziertes fertiges Insula-Image enthalten.", "file-workflow"),
        ("collabora-oss", "Collabora CODE – OSS-Build", "https://github.com/CollaboraOnline/online.mirror", "MPL-2.0", "Office & Zusammenarbeit", "Gemeinsame Online-Office-Bearbeitung über einen WOPI-Dateiserver; eigenes CODE-Image ohne proprietäres Branding-Paket.", "build-profile", "Das Extra baut mit nobrand=yes. Fertigen Image-Digest, SBOM, Pod-Rechte und WOPI-Integration vor Freigabe prüfen.", "api-adapter"),
        ("zimit", "Zimit", "https://github.com/openzim/zimit", "GPL-3.0", "Dateien, Backup & Archiv", "Websites mit Browsertrix erfassen und als Offline-ZIM für Kiwix bereitstellen.", "batch-job", "Administrativer Batchjob mit vorbereitetem Docker-Skript und Kubernetes-Jobprofil; kein dauerhaft laufender nativer Webapp-Eintrag.", "file-workflow"),
    ]
    rows = []
    for slug, name, url, license_name, cat, description, kind, note, mcp in specifications:
        profile = root / "extras" / slug / "README.md"
        if not profile.is_file(): raise SystemExit(f"Required extra profile missing: {profile}")
        candidate = {"slug": slug, "name": name, "sourceUrl": canonical(url), "websiteUrl": url, "documentationUrl": url, "description": description, "tags": [], "category": cat, "licenses": [license_name], "licenseEvidence": "official-extra-profile", "licenseUrl": url, "metadataAttribution": "Original KI Unit extra profile; linked upstream project", "upstreamRelease": None}
        row = review_entry(candidate); row["deploymentKind"] = kind; row["readmePath"] = f"extras/{slug}/README.md"; row["notes"] = [note, "Nicht für den nativen Freigabeexport auswählbar. Das Profil muss erst als eigener Build oder Job erprobt und gegebenenfalls in ein natives Manifest überführt werden."]
        row["mcp"] = {"status": mcp, "label": MCP_LABELS[mcp], "description": "Datei- oder API-Integration nach eigener Abnahme; kein getesteter eingebauter MCP-Dienst zugesagt.", "sourceUrls": [], "runtimeVerified": False}
        rows.append(row)
    return rows


def enrich_mcp(root, records):
    source = root / "integrations/mcp-catalog.json"
    if not source.is_file(): return None
    catalog = json.loads(source.read_text(encoding="utf-8"))
    connectors = catalog.get("connectors", [])
    for row in records:
        code = row.get("nativeCode")
        matching = [c for c in connectors if code and code in c.get("appCodes", [])]
        if not matching: continue
        # A client plus useful tools remains a client, never a server solely
        # because a generic filesystem/git connector can be attached to it.
        primary = next((c for c in matching if c.get("kind") == "native-client"), matching[0])
        status = primary["status"]
        row["mcp"] = {
            "status": status, "label": MCP_LABELS.get(status, status), "kind": primary.get("kind"),
            "description": primary.get("purpose", ""),
            "sourceUrls": list(dict.fromkeys(u for c in matching for u in c.get("sourceUrls", []))),
            "runtimeVerified": False,
            "connectors": [{k: c.get(k) for k in ("id", "name", "kind", "status", "purpose", "transport", "sourceUrls", "adminSetup", "limitations", "requiredEnvironment", "hermesFragments", "offline", "implementationPath", "runtimeTested")} for c in matching],
        }
    return {"path": "integrations/mcp-catalog.json", "sha256": sha(source), "connectorCount": len(connectors),
            "fragmentCount": len({fragment for c in connectors for fragment in c.get("hermesFragments", [])}),
            "scope": catalog.get("scope"), "runtimeVerified": False}


def apply_baseline(root, source, records):
    original = source / "insula_overlap.json"
    destination = root / "baseline-overlap.json"
    if original.is_file(): shutil.copyfile(original, destination)
    if not destination.is_file(): raise SystemExit("Missing baseline-overlap.json: cannot safely choose additional default imports.")
    report = json.loads(destination.read_text(encoding="utf-8"))
    comparisons = {r["oursCode"]: r for r in report.get("entries", [])}
    # Compare every new native identity to the actual indexed upstream apps.
    baseline_apps=[]
    for folder in ("insula-official-upstream", "insula-community-upstream"):
        base=source/folder
        if not (base/"catalog.json").is_file(): continue
        for code in json.loads((base/"catalog.json").read_text()).get("entries",[]):
            manifest_path=base/code/"manifest.json"
            if manifest_path.is_file():
                m=json.loads(manifest_path.read_text())
                baseline_apps.append((folder,code,m))
    for row in records:
        code=row.get("nativeCode")
        if not code or code in comparisons:continue
        match=next(((folder,upcode,m) for folder,upcode,m in baseline_apps if
                    canonical(m.get("url")) == row["sourceUrl"] or
                    name_key(m.get("name","")) == name_key(row["canonicalName"])),None)
        comparison={"oursCode":code,"classification":"same-application" if match else "new",
                    "upstreamCode":match[1] if match else None,
                    "upstreamName":match[2].get("name") if match else None,
                    "repo":"https://github.com/insulahq/application-catalog"+("-community" if match and match[0].endswith("community-upstream") else "") if match else None,
                    "rationale":"Gleiche Anwendungsidentität im indexierten Basiskatalog." if match else "Keine übereinstimmende Anwendungsidentität in den beiden indexierten Basiskatalogen.",
                    "differences":[],"mcpDeployedByThisManifest":row.get("entryKind")=="mcp-connector"}
        comparisons[code]=comparison
    report["entries"]=list(comparisons.values())
    report["summary"]={"compared":len(comparisons),"new":sum(c["classification"]=="new" for c in comparisons.values()),"existing":sum(bool(c.get("upstreamCode")) for c in comparisons.values())}
    json_write(destination,report)
    overlaps = []
    for row in records:
        code = row.get("nativeCode"); comparison = comparisons.get(code)
        existing = bool(comparison and comparison.get("upstreamCode"))
        row["baselineExisting"] = existing if code else None
        row["defaultIncluded"] = bool(row["approvalEligible"] and comparison and comparison.get("classification") == "new")
        row["baselineClassification"] = comparison.get("classification") if comparison else "not-compared"
        if existing:
            row["baselineMatch"] = {key: comparison.get(key) for key in ("upstreamCode", "upstreamName", "repo", "classification", "rationale", "differences", "mcpDeployedByThisManifest", "mcpNote")}
            row["notes"].insert(0, "Bereits im Insula-Community-Katalog vorhanden. Diese vorbereitete Variante ist optional und fehlt bewusst im Standardimport.")
            row["notes"].append(comparison["rationale"])
            overlaps.append(row)
    default_count=sum(bool(r.get("defaultIncluded")) for r in records)
    importable=sum(bool(r.get("approvalEligible")) for r in records)
    native_count=sum(bool(r.get("nativeCode")) for r in records)
    lines = ["# Abgleich mit den vorhandenen Insula-Katalogen", "",
             f"Der Standardindex ergänzt die beiden vorhandenen Kataloge. Er enthält **{default_count} zusätzliche Anwendungen und Module**. {len(overlaps)} vorbereitete Varianten bereits vorhandener Anwendungen bleiben optional. **{importable} Vorlagen sind technisch importierbar**, bei insgesamt {native_count} nativen Vorlagen einschließlich gesperrter Referenzen.", "",
             "Die acht Varianten werden weder automatisch erneut importiert noch als neue Produkte gezählt. Der Abgleich vergleicht Anwendungsidentitäten, nicht bloß unterschiedliche `kiunit-`-Codes. Datenbankversionen, Image-Digests und reine MCP-Anschlussdokumentation ergeben keine neue Anwendung.", "",
             "## Optionale Bestandsvarianten", "", "| Anwendung | Unsere vorbereitete Variante | Vorhandener Community-Code | Einordnung |", "|---|---|---|---|"]
    for row in sorted(overlaps, key=lambda x: x["name"].casefold()):
        match = row["baselineMatch"]
        classification = "Gleiche App; erweitertes Betriebs-/Bootstrap-Profil" if match["classification"] == "materially-extended" else "Gleiche App; andere Deploymentvorlage"
        lines.append(f"| {row['name']} | `{row['id']}` | `{match['upstreamCode']}` | {classification} |")
    lines += ["", "Vaultwarden und Paperless enthalten konkrete administrative beziehungsweise Bootstrap-Erweiterungen. Auch diese zwei Varianten bleiben dieselben Anwendungen. Keines der acht verglichenen App-Manifeste startet einen zusätzlichen MCP-Server; die MCP-Sammlung enthält dazu separate Anschlussanleitungen.", "",
              "## Geprüfte Quellenstände", ""]
    for snapshot in report.get("snapshots", []):
        lines.append(f"- [{snapshot['repo']}]({snapshot['repo']}/tree/{snapshot['commit']}): Commit `{snapshot['commit']}`, {snapshot['entryCount']} Indexeinträge.")
    lines += ["", "Der Official-Katalog besteht aus Runtimes, Datenbanken und Diensten. Ein intern verwendeter Datenbankcontainer ist keine weitere Anwendungsdubletten-Zählung. Der LibreOffice-Browserdesktop hat einen anderen Benutzungsmodus als LibreOffice headless im vorhandenen PHP-Office-Runtime.", "",
              "## Optionaler Import aller Varianten", "", f"Der direkt importierbare `catalog.json` ist bereits mit {default_count} zusätzlichen Einträgen befüllt. Im optionalen HTML-Katalog können die Bestandsvarianten zusätzlich ausgewählt werden. `python scripts/release_catalog.py --all-eligible` erzeugt einen Index mit allen {importable} geeigneten Vorlagen; `--default-only` erzeugt wieder den zusätzlichen Standardbestand. Dafür ist keine Abnahmebestätigung erforderlich.", "",
              "Der Vergleich ist statisch und behauptet keinen Container-Laufzeittest. Die ausführlichen Belege und Einzelbewertungen stehen in `baseline-overlap.json`.", ""]
    (root / "BASELINE_ABGLEICH.md").write_text("\n".join(lines), encoding="utf-8")
    return {"path": "baseline-overlap.json", "sha256": sha(destination), "summary": report.get("summary"), "snapshots": report.get("snapshots")}


def bundle_sources(root, source, records, commits, primary):
    target = root / "third_party"
    # This subtree is entirely generated by this script. Remove obsolete
    # selections so excluded products cannot survive a subsequent rebuild.
    blueprint_root = target / "dokploy/blueprints"
    keep_blueprints = {r["dokployBlueprint"] for r in records if r.get("dokployBlueprint")}
    if blueprint_root.is_dir():
        for directory in blueprint_root.iterdir():
            if directory.is_dir() and directory.name not in keep_blueprints: shutil.rmtree(directory)
    yaml_root = target / "awesome-selfhosted-data/software"
    keep_yaml = {r["awesomeSlug"] + ".yml" for r in records if r.get("awesomeSlug")}
    if yaml_root.is_dir():
        for file in yaml_root.glob("*.yml"):
            if file.name not in keep_yaml: file.unlink()
    licenses_root = target / "app-licenses"
    old_license_index = {r["id"]: r for r in json.loads((licenses_root / "index.json").read_text(encoding="utf-8"))} if (licenses_root / "index.json").is_file() else {}
    keep_licenses = {r["id"] + ".txt" for r in records}
    if licenses_root.is_dir():
        for file in licenses_root.glob("*.txt"):
            if file.name not in keep_licenses: file.unlink()
    for key, folder in [("dokploy", "dokploy-templates"), ("awesome-selfhosted-data", "awesome-selfhosted-data"), ("runtipi", "runtipi-appstore")]:
        (target / key).mkdir(parents=True, exist_ok=True)
        for name in ("LICENSE", "AUTHORS"):
            original = source / folder / name
            if original.is_file(): shutil.copyfile(original, target / key / name)
    notices = ["# Quellen und Lizenzen\n", "Die Anwendungssoftware selbst wird nicht mitgeliefert. Die Lizenz einer Vorlage ist nicht die Lizenz der darin gestarteten Anwendung.\n",
               f"## Dokploy-Vorlagen\n\nQuelle: {SOURCE_URLS['dokploy']}\nCommit: `{commits.get('dokploy')}`\nLizenz: MIT; Copyright (c) 2024 Dokploy and Carlos Ortiz.\nUnveränderte Textdateien ausgewählter Blueprints liegen unter `dokploy/blueprints/`. Logos wurden ausgelassen. Geeignete Rezepte wurden zusätzlich in native Insula-Manifeste übertragen. Variablen, interne Dienstadressen, Komponenten und Volumes wurden an den nativen Insula-Vertrag angepasst. Nicht unterstützte Plattformfunktionen werden nicht stillschweigend übernommen. Die Herkunft und der Quellcommit stehen in metadata.json; abgeleitete Vorlagen behalten MIT und den Copyright-Hinweis.\n",
               f"## Awesome Selfhosted\n\nQuelle: {SOURCE_URLS['awesome']}\nCommit: `{commits.get('awesome')}`\nAutoren: awesome-selfhosted contributors; Autorenverzeichnis beigefügt.\nLizenz: CC-BY-SA-3.0. Beschreibungen, Projektzuordnung und Metadaten wurden ausgewählt, kategorisiert und mit eigenen Prüfstatusangaben ergänzt. Die daraus abgeleiteten Katalogdaten in admin-registry.json, APP_KATALOG.csv, APP_KATALOG.md und den eingebetteten Daten des HTML-Katalogs stehen unter CC-BY-SA-3.0; eigenständiger Programmcode bleibt MIT.\n",
               f"## Runtipi-Vorlagen und Referenzen\n\nQuelle: {SOURCE_URLS['runtipi']}\nCommit: `{commits.get('runtipi')}`\nLizenz: GPL-3.0; vollständiger Text unter runtipi/LICENSE. Runtipi und die Mitwirkenden behalten ihre Urheberrechte an den Ausgangsrezepten. Geeignete Rezepte wurden in native Insula-Manifeste übertragen; diese abgeleiteten Vorlagen behalten GPL-3.0. templateLicense, recipeLicense, recipeAttribution und recipeCommit stehen in den jeweiligen App-Metadaten. Die allgemeine MIT-Lizenz eigener Originaldateien ersetzt diese Lizenz nicht. Der vollständige bearbeitbare Manifest-Quelltext ist im Paket enthalten.\n",
               "## Primär-Lizenznachweise\n\nSoweit zuvor erfasst, liegt die unveränderte Primär-Lizenzdatei unter `app-licenses/`. URL und Abrufstand sind in der Zuordnung dokumentiert. Ein solcher Nachweis prüft weder optionale Enterprise-Module noch Marken- oder OEM-Anforderungen.\n"]
    license_rows = []
    for r in records:
        slug = r.get("dokployBlueprint")
        if slug:
            src = source / "dokploy-templates/blueprints" / slug; dst = target / "dokploy/blueprints" / slug
            if src.is_dir():
                for p in sorted(src.rglob("*")):
                    if not p.is_file() or p.is_symlink() or p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg", ".ico"}: continue
                    if p.stat().st_size > 5 * 1024 * 1024: continue
                    out = dst / p.relative_to(src); out.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, out)
            compose = dst / "docker-compose.yml"
            if compose.is_file():
                r["composePath"] = compose.relative_to(root).as_posix(); r["composeSha256"] = sha(compose)
            r["composeSourceUrl"] = f"{SOURCE_URLS['dokploy']}/blob/{commits.get('dokploy')}/blueprints/{slug}/docker-compose.yml"
        if r.get("runtipiId"):
            r["runtipiSourceUrl"] = f"{SOURCE_URLS['runtipi']}/tree/{commits.get('runtipi')}/apps/{r['runtipiId']}"
        if r.get("awesomeSlug"):
            src = source / "awesome-selfhosted-data/software" / (r["awesomeSlug"] + ".yml")
            dst = target / "awesome-selfhosted-data/software" / src.name
            if src.is_file(): dst.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(src, dst)
            r["metadataSourceUrl"] = f"{SOURCE_URLS['awesome']}/blob/{commits.get('awesome')}/software/{src.name}"
        p = primary.get(r["sourceUrl"])
        if p and p.get("licenseText"):
            dst = target / "app-licenses" / (r["id"] + ".txt"); dst.parent.mkdir(parents=True, exist_ok=True); dst.write_text(p["licenseText"], encoding="utf-8")
            r["licenseEvidencePath"] = dst.relative_to(root).as_posix()
            license_rows.append({"id": r["id"], "sourceUrl": r["sourceUrl"], "licenseUrl": p.get("licenseUrl"), "license": corrected_primary_license(p), "sha256": sha(dst), "file": r["licenseEvidencePath"]})
        elif r["id"] in old_license_index:
            saved = old_license_index[r["id"]]; path = root / saved["file"]
            if saved.get("sourceUrl") == r["sourceUrl"] and path.is_file() and sha(path) == saved.get("sha256"):
                r["licenseEvidencePath"] = saved["file"]; license_rows.append(saved)
    (target / "QUELLEN_UND_LIZENZEN.md").write_text("\n".join(notices), encoding="utf-8")
    json_write(target / "app-licenses/index.json", license_rows)


def write_tables(root, registry):
    fields = ["ID", "Anwendung", "Kategorie", "Status", "Nativ importierbar", "Im Standardimport", "Bereits im Basiskatalog", "Lizenz", "Lizenznachweis", "MCP", "Quellcode", "Dokumentation", "Compose-Referenz", "Natives Manifest", "Beschreibung", "Metadaten-Attribution", "Metadaten-Quelle", "Katalogdaten-Lizenz"]
    output = io.StringIO(); writer = csv.writer(output, delimiter=";", lineterminator="\n"); writer.writerow(fields)
    def safe(value):
        text = str(value or ""); return "'" + text if text.startswith(("=", "+", "-", "@")) else text
    for r in registry["entries"]:
        writer.writerow([safe(x) for x in [r["id"], r["name"], r["category"], r["status"], "Ja; Laufzeitprüfung offen" if r["approvalEligible"] else "Nein", "Ja" if r["defaultIncluded"] else "Nein", "Ja; optionale Variante" if r["baselineExisting"] else "Nein" if r["nativeCode"] else "Nicht verglichen", r["license"], r["licenseEvidence"], r["mcp"]["label"], r["sourceUrl"], r["documentationUrl"], r.get("composePath") or r.get("runtipiSourceUrl"), r["manifestPath"], r["description"], r["metadataAttribution"], r.get("metadataSourceUrl") or r.get("composeSourceUrl") or r["sourceUrl"], "CC-BY-SA-3.0 für abgeleitete Katalogdaten; App-Lizenzen getrennt"]])
    (root / "APP_KATALOG.csv").write_text("\ufeff" + output.getvalue(), encoding="utf-8")
    c = registry["counts"]
    lines = ["# KI Unit – Admin-App-Katalog", "", f"**{c['total']} eindeutige Projekte und Module · {c['nativeTemplates']} native Vorlagen · {c['defaultImportCount']} zusätzliche Standardimporte · {c['importableTotal']} importierbar inklusive optionaler Bestandsvarianten · {c['reviewCandidates']} zusätzliche Reviewkandidaten.**", "",
             "Der Bestand enthält reale Projekte mit Quellenbezug. Reviewkandidaten sind keine importierbaren Insula-Apps. Native Vorlagen sind statisch geprüft; Anwendungsstart, Migration, Anmeldung, Backup und MCP wurden nicht im Zielcluster getestet. Der Offline-Katalog `ADMIN_KATALOG.html` erlaubt Suche und einen Freigabeexport nur für geeignete native Vorlagen.", "",
             "`catalog.json` ist bereits vollständig mit den zusätzlichen nativen Vorlagen befüllt und kann direkt als Katalogquelle importiert werden. Bestandsvarianten bleiben optional. Eine Auswahl, eine Abnahmebestätigung oder ein Export ist dafür nicht erforderlich. `catalog-available.json` ist nur der technische Vorlagenbestand einschließlich gesperrter Referenzen. Ein leerer Index widerruft bereits importierte Apps nicht: Dafür den Insula-Admin-Schalter `disabled` verwenden. Eine Tarif-Allowlist über `min_plan` wird nicht zugesagt.", "",
             "## Direkter Import und optionale Anpassung", "", "1. Die bereitgestellte Katalogquelle mit dem fertig befüllten catalog.json in Insula importieren. Ein eigener Generator- oder Exportlauf ist nicht erforderlich.", "2. Die Anwendungen erscheinen im Katalog. Für einzelne Deployments die dokumentierten Parameter und Speicherinhalte bereitstellen; ein Import startet nicht automatisch alle Anwendungen.", "3. Nur bei gewünschter Anpassung den Offline-Katalog nutzen oder `python scripts/release_catalog.py --all-eligible` ausführen. Dafür ist keine Abnahmebestätigung vorgeschrieben.", "4. Änderungen des eigenen Index erst nach eigener Entscheidung veröffentlichen beziehungsweise synchronisieren. Neu importierte Einträge sind bei Insula standardmäßig aktiviert.", "",
             "## Anwendungen", ""]
    for cat in sorted({r["category"] for r in registry["entries"]}):
        rows = [r for r in registry["entries"] if r["category"] == cat]
        lines += [f"### {cat} ({len(rows)})", "", "| Anwendung | Bereitstellung | Lizenz | MCP |", "|---|---|---|---|"]
        for r in rows:
            name = r["name"].replace("|", "\\|"); lic = r["license"].replace("|", "\\|")
            state = "Optionale Bestandsvariante; nicht im Standardimport" if r["baselineExisting"] else "Zusätzliche native Vorlage; Laufzeitprüfung offen" if r["approvalEligible"] else "Native Lizenzreferenz; gesperrt" if r["status"] == "native-license-review" else "Native Vorlage; Prüfung offen" if r["nativeCode"] else "Compose-Reviewkandidat" if r.get("composePath") else "Projekt-Reviewkandidat"
            lines.append(f"| [{name}]({r['sourceUrl']}) | {state} | {lic} | {r['mcp']['label']} |")
        lines.append("")
    lines += ["## Quellen und Nutzung", "", "Quellenstände und Lizenzen: [third_party/QUELLEN_UND_LIZENZEN.md](third_party/QUELLEN_UND_LIZENZEN.md). Die abgeleiteten Katalogdaten stehen unter CC-BY-SA-3.0. Programmcode, native Eigenvorlagen und fremde Anwendungen behalten ihre jeweils getrennten Lizenzen. Open WebUI ist die ausdrücklich genehmigte Lizenz-Ausnahme; Crawl4AI bleibt eine gesperrte Lizenzreferenz.", ""]
    (root / "APP_KATALOG.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1]); parser.add_argument("--sources", type=Path)
    parser.add_argument("--preserve-index", action="store_true", help="Keep an existing manually customized catalog.json; default builds the additional native import index")
    args = parser.parse_args(argv); root = args.root.resolve()
    source = args.sources or next((p / "tmp" for p in (root, *root.parents) if (p / "tmp/dokploy-templates").is_dir()), root / "unavailable-source-checkouts")
    candidates, commits, primary = collect_candidates(source, root)
    validation = native_validation(root)
    native, native_urls, native_names = native_entries(root, candidates, validation)
    scope_path=root/"catalog-scope.json"
    scope_urls={canonical(u) for u in json.loads(scope_path.read_text()).get("sourceUrls",[])} if scope_path.is_file() else set()
    selected = list(native); seen_urls = set(native_urls); seen_names = set(native_names); seen_ids = {r["id"] for r in selected}
    for extra in required_extras(root):
        if extra["sourceUrl"] not in seen_urls:
            selected.append(extra); seen_urls.add(extra["sourceUrl"]); seen_names.add(name_key(extra["name"])); seen_ids.add(extra["id"])
    for candidate in sorted(candidates, key=lambda x: (x["sourceUrl"] not in scope_urls, -x["selectionScore"], x["name"].casefold(), x["sourceUrl"])):
        if len(selected)>=MIN_INVENTORY and candidate["sourceUrl"] not in scope_urls:continue
        normalized_name = name_key(candidate["name"])
        if candidate["sourceUrl"] in seen_urls or normalized_name in seen_names: continue
        entry = review_entry(candidate)
        if candidate["slug"] == "activepieces" or candidate["sourceUrl"] == "https://github.com/activepieces/activepieces":
            entry["name"] = "Activepieces CE – Integrationskandidat"
            entry["licenseKind"] = "review-required"
            entry["license"] = "MIT-Community-Kern; Standardimage enthält gesondert lizenzierte EE-Bestandteile"
            entry["readmePath"] = "extras/activepieces/README.md"
            entry["deploymentKind"] = "build-profile"
            entry["dokployBlueprint"] = None
            entry["notes"].insert(0, "AP_EDITION=ce belegt kein rein quelloffenes Containerartefakt. Vor Aufnahme einen nachweislich OSS-only Build oder eine passende Distributionsfreigabe klären; kein fertiges natives Template enthalten.")
        if entry["id"] in seen_ids: entry["id"] += "-" + hashlib.sha256(entry["sourceUrl"].encode()).hexdigest()[:7]
        selected.append(entry); seen_urls.add(candidate["sourceUrl"]); seen_names.add(normalized_name); seen_ids.add(entry["id"])
    selected.sort(key=lambda r: (r["category"], r["name"].casefold()))
    mcp_catalog = enrich_mcp(root, selected)
    baseline = apply_baseline(root, source, selected)
    bundle_sources(root, source, selected, commits, primary)
    counts = {"total": len(selected), "nativeTemplates": len(native), "importableTotal": sum(r["approvalEligible"] for r in selected), "defaultImportCount": sum(r["defaultIncluded"] for r in selected), "optionalBaselineVariants": sum(bool(r["baselineExisting"]) for r in selected), "licenseReferences": sum(r["status"] == "native-license-review" for r in selected), "reviewCandidates": sum(r["status"] == "review-candidate" for r in selected), "bundledComposeReferences": sum(bool(r.get("composePath")) for r in selected), "defaultEntryKinds":dict(collections.Counter(r.get("entryKind","application") for r in selected if r.get("defaultIncluded")))}
    registry = {
        "schemaVersion": 1, "catalogId": CATALOG_ID, "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(), "dataLicense": "CC-BY-SA-3.0 (adapted source metadata); individual application licenses remain separate",
        "counts": counts, "sourceCommits": commits, "mcpCatalog": mcp_catalog, "baselineComparison": baseline,
        "policy": {"publishedIndex": "catalog.json", "availableIndex": "catalog-available.json", "nativeEntriesRequirePilotAcceptance": False, "runtimeTested": False, "emptyIndexRevokesExisting": False, "minPlanIsAnEnforcedAppAllowlist": False, "approvedLicenseExceptions": ["kiunit-open-webui"], "blockedLicenseReferences": ["kiunit-crawl4ai"]},
        "entries": selected,
    }
    json_write(root / "admin-registry.json", registry)
    registry_hash = sha(root / "admin-registry.json")
    json_write(root / "catalog-available.json", {"version": "1", "name": "KI Unit – nativer Vorlagenbestand", "description": "Bestandsindex einschließlich gesperrter Lizenzreferenzen. Für den Standardimport den fertig befüllten catalog.json verwenden.", "entries": sorted(r["nativeCode"] for r in native)})
    if not args.preserve_index or not (root / "catalog.json").exists():
        json_write(root / "catalog.json", {"version": "1", "name": "KI Unit – zusätzliche Anwendungen und Module", "description": "Fertiger nativer Ergänzungskatalog zu den vorhandenen Insula-Katalogen. Bestandsvarianten optional ausgelassen. Laufzeitprüfung offen. Register SHA-256: " + registry_hash, "entries": sorted(r["nativeCode"] for r in native if r["defaultIncluded"])})
    json_write(root / "FREIGABE.example.json", {"schemaVersion": 1, "catalogId": CATALOG_ID, "registrySha256": registry_hash, "entries": [], "manifestSha256": {}})
    write_tables(root, registry)
    (root / "ADMIN_KATALOG.html").write_text(render_html(registry, registry_hash), encoding="utf-8")
    print(json.dumps({"status": "built", **counts, "registrySha256": registry_hash, "sourceProjectsAvailable": len(candidates)}, ensure_ascii=False))
    return 0


def render_html(registry, registry_hash):
    data = json.dumps({"registry": registry, "registrySha256": registry_hash}, ensure_ascii=False).replace("<", "\\u003c").replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return HTML.replace("__CATALOG_DATA__", data)


HTML = r'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>KI Unit · Admin-App-Katalog</title>
<style>
:root{--ink:#183129;--muted:#607168;--line:#dce5df;--paper:#f4f7f3;--green:#146b4a;--pale:#e6f3eb;--amber:#8c5611;--amberbg:#fff2dc;--blue:#245ba6;--bluebg:#eaf1fd;--radius:14px}*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:15px/1.5 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}button,input,select{font:inherit}button,a,input,select{outline-offset:3px}a{color:var(--green)}button{cursor:pointer}button:disabled{cursor:not-allowed;opacity:.5}header{background:#102e24;color:#fff;padding:24px max(24px,calc((100vw - 1440px)/2));border-bottom:5px solid #78ba84}.top{display:flex;align-items:center;justify-content:space-between;gap:16px}.brand{font-weight:780;letter-spacing:.14em;font-size:15px}.eyebrow{color:#abd2b5;font-size:12px;letter-spacing:.12em;text-transform:uppercase}.offline{border:1px solid #416b55;border-radius:20px;padding:5px 12px;color:#d4eadb;font-size:12px}h1{font-size:clamp(29px,4vw,47px);letter-spacing:-.04em;line-height:1.13;margin:28px 0 12px;max-width:950px}header p{max-width:980px;color:#d1dfd7;margin:0 0 14px;font-size:16px}.wrapper{max-width:1488px;padding:24px;margin:auto}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:20px}.stat{background:white;border:1px solid var(--line);border-radius:var(--radius);padding:17px 20px}.stat strong{font-size:30px;display:block;letter-spacing:-.04em}.stat span{color:var(--muted);font-size:13px}.notice{border-left:4px solid #c28a31;background:var(--amberbg);border-radius:6px;padding:14px 18px;font-size:13px;margin:12px 0 22px}.layout{display:grid;grid-template-columns:250px minmax(0,1fr);gap:20px}.panel{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:20px}.filters{position:sticky;top:16px;align-self:start}.filters h2{font-size:16px;margin:0 0 18px}.field{display:block;font-size:12px;font-weight:650;margin-bottom:16px}.field input,.field select{display:block;width:100%;margin-top:7px;border:1px solid #cbd9cf;border-radius:8px;padding:10px 11px;background:white;color:var(--ink);font-size:13px}.field input:focus,.field select:focus{border-color:var(--green)}.filter-tip{font-size:12px;color:var(--muted);margin:18px 0 0}.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;border:1px solid #c8d8ce;border-radius:8px;padding:9px 13px;background:#fff;color:var(--ink);font-size:13px;font-weight:650;text-decoration:none}.btn:hover:not(:disabled){background:#f0f7f2}.btn.primary{background:var(--green);color:white;border-color:var(--green)}.btn.primary:hover:not(:disabled){background:#105538}.btn.small{padding:6px 10px;font-size:12px}.btn.block{display:flex;width:100%}.results-bar{display:flex;gap:12px;justify-content:space-between;align-items:center;margin-bottom:13px;flex-wrap:wrap}.results-title{font-size:14px;color:var(--muted)}.results-title strong{color:var(--ink)}.toolbar{display:flex;gap:8px;flex-wrap:wrap}.table-box{background:white;border:1px solid var(--line);border-radius:var(--radius);overflow:auto}table{width:100%;border-collapse:collapse;min-width:800px}th{text-align:left;font-size:11px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);background:#f7faf6;padding:14px 12px;border-bottom:1px solid var(--line)}td{padding:16px 12px;border-bottom:1px solid #e8eee8;vertical-align:top}tr:last-child td{border-bottom:0}tr:hover td{background:#fbfdfb}tr.selected td{background:#f0f9f2}td:first-child,th:first-child{width:38px;padding-right:2px}input[type=checkbox]{width:17px;height:17px;accent-color:var(--green)}.app-name{font-weight:700;font-size:15px;display:block;margin-bottom:5px}.desc{font-size:12px;color:var(--muted);max-width:390px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.app-id{font-size:10px;color:#7c8b83;margin-top:6px;word-break:break-all}.badge{display:inline-block;font-size:10px;line-height:1.3;font-weight:650;border-radius:5px;padding:5px 7px;background:#f0f2ef;color:#536058;max-width:170px}.badge.green{background:var(--pale);color:var(--green)}.badge.amber{background:var(--amberbg);color:var(--amber)}.badge.blue{background:var(--bluebg);color:var(--blue)}.subline{font-size:11px;color:var(--muted);margin-top:6px}.category{font-size:12px;max-width:155px}.license{font-size:11px;max-width:165px}.small-link{font-size:11px;display:inline-block;margin-top:6px}.empty{padding:48px;text-align:center;color:var(--muted)}.selection{position:sticky;bottom:12px;z-index:3;box-shadow:0 8px 32px #102e2418;margin-top:18px;border:1px solid #b8d5c0;background:#fff;border-radius:var(--radius);padding:17px 20px}.selection-top{display:flex;gap:16px;justify-content:space-between;align-items:center;flex-wrap:wrap}.selection h3{margin:0;font-size:17px}.selection p{margin:5px 0 0;font-size:12px;color:var(--muted)}.accept{display:flex;gap:10px;align-items:flex-start;font-size:12px;margin:14px 0}.accept input{flex-shrink:0;margin-top:2px}.export-buttons{display:flex;gap:10px;flex-wrap:wrap}.hint{font-size:11px;color:var(--muted);margin-top:11px}.toast{margin-top:12px;border-radius:6px;background:var(--pale);padding:9px 12px;font-size:12px}.steps{margin-top:22px;padding:22px;background:#fff;border:1px solid var(--line);border-radius:var(--radius)}.steps h2{margin:0 0 13px;font-size:18px}.steps ol{margin:0;padding-left:22px;font-size:13px}.steps li{padding:5px 0}.code{background:#eef3ed;border-radius:5px;padding:3px 6px;font-size:12px;overflow-wrap:anywhere}footer{color:var(--muted);font-size:11px;margin:26px 0 14px;max-width:1100px}footer p{margin:8px 0}dialog{border:1px solid var(--line);border-radius:18px;width:min(760px,calc(100vw - 30px));max-height:90vh;padding:0;box-shadow:0 20px 70px #102e2438;color:var(--ink)}dialog::backdrop{background:#102e2470}.dialog-head{display:flex;justify-content:space-between;gap:15px;position:sticky;top:0;background:white;border-bottom:1px solid var(--line);padding:20px 24px}.dialog-head h2{margin:0;font-size:24px}.dialog-body{padding:22px 24px}.dialog-body h3{font-size:14px;margin:24px 0 8px}.dialog-body p,.dialog-body li{font-size:13px}.dialog-body ul,.dialog-body ol{padding-left:22px}.detail-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:20px 0}.detail-grid div{background:#f5f8f3;padding:10px 12px;border-radius:8px;font-size:12px}.detail-grid strong{display:block;font-size:10px;text-transform:uppercase;color:var(--muted);margin-bottom:5px}.detail-links{display:flex;gap:8px;flex-wrap:wrap}.mono{font:11px/1.5 ui-monospace,SFMono-Regular,Consolas,monospace;overflow-wrap:anywhere}.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}@media(max-width:1050px){.layout{grid-template-columns:210px minmax(0,1fr)}.wrapper{padding:18px}.stats{gap:9px}.stat{padding:13px}}@media(max-width:760px){header{padding:20px}h1{font-size:32px}.layout{display:block}.filters{position:static;margin-bottom:18px;display:grid;grid-template-columns:1fr 1fr;gap:8px 14px}.filters h2,.filter-tip{grid-column:1/-1}.field{margin-bottom:8px}.stats{grid-template-columns:1fr 1fr}.selection{position:static}.detail-grid{grid-template-columns:1fr}.offline{display:none}}@media print{.filters,.selection,.toolbar,dialog,.btn{display:none!important}.layout{display:block}.wrapper{max-width:none;padding:0}header{padding:15px;color:black;background:white}header p,.eyebrow{color:#333}h1{font-size:26px}.table-box{overflow:visible}table{min-width:0}td,th{font-size:10px;padding:8px}tr{break-inside:avoid}.stats{margin:12px 0}.notice{font-size:11px}}
</style></head><body>
<header><div class="top"><div class="brand">KI UNIT <span class="eyebrow">/ ADMIN CATALOG</span></div><div class="offline">Lokal nutzbar · keine externen Skripte</div></div><h1>Einen Katalog importieren.<br>Vorbereitete Apps bereitstellen.</h1><p>Open-Source-Anwendungen und Module für Unternehmen, Teams und Fachbereiche. Vorbereitete Insula-Vorlagen und zusätzliche Ausbaukandidaten mit nachvollziehbaren Quellen.</p><span class="eyebrow" id="build-date"></span></header>
<main class="wrapper"><section class="stats" aria-label="Katalogübersicht"><div class="stat"><strong id="stat-total">—</strong><span>Projekte und Module im Verzeichnis</span></div><div class="stat"><strong id="stat-native">—</strong><span>technische Vorlagen im Paket</span></div><div class="stat"><strong id="stat-eligible">—</strong><span>zusätzliche Standardimporte</span></div><div class="stat"><strong id="stat-review">—</strong><span>zusätzliche Reviewkandidaten</span></div></section>
<div class="notice"><strong>Fertiger Importindex enthalten.</strong> Der mitgelieferte catalog.json enthält bereits die zusätzlichen nativen Vorlagen; acht Varianten vorhandener Community-Apps bleiben optional; keine Auswahl und kein Export sind für den Import erforderlich. Die Vorlagen sind statisch geprüft, jedoch nicht im Zielcluster gestartet. Compose- und Projektkandidaten sind noch keine importierbaren Insula-Apps. MCP-Angaben bezeichnen vorhandene Schnittstellen oder mögliche Integrationswege; sie sind keine bestätigten Laufzeittests.</div>
<div class="layout"><aside class="panel filters"><h2>Bestand durchsuchen</h2><label class="field">Suche<input id="search" type="search" placeholder="Name, Zweck, Quelle …" autocomplete="off"></label><label class="field">Kategorie<select id="category"><option value="">Alle Kategorien</option></select></label><label class="field">Bereitstellung<select id="status"><option value="">Alle Status</option><option value="default">Zusätzlicher Standardimport</option><option value="eligible">Alle importierbaren Vorlagen</option><option value="baseline">Optionale Bestandsvarianten</option><option value="native">Alle nativen Vorlagen</option><option value="review-candidate">Reviewkandidaten</option><option value="native-license-review">Lizenzreferenz · gesperrt</option><option value="selected">Meine Auswahl</option></select></label><label class="field">MCP / Integrationsweg<select id="mcp"><option value="">Alle Integrationswege</option></select></label><button type="button" class="btn block" id="reset">Filter zurücksetzen</button><p class="filter-tip">Quellen, Lizenzhinweise, Installationsumfang und Erststart-Schritte öffnen Sie über „Details“.</p></aside>
<section aria-label="Anwendungen"><div class="results-bar"><div class="results-title" id="result-count" aria-live="polite"></div><div class="toolbar"><button class="btn small" id="select-visible">Auswählbare Treffer markieren</button><button class="btn small" id="clear-selection">Auswahl leeren</button><button class="btn small" id="export-csv">Treffer als CSV</button></div></div><div class="table-box"><table><thead><tr><th><span class="sr-only">Auswahl</span></th><th>Anwendung</th><th>Kategorie</th><th>Bereitstellung</th><th>MCP / Lizenz</th><th><span class="sr-only">Details</span></th></tr></thead><tbody id="rows"></tbody></table><div class="empty" id="empty" hidden>Keine passenden Anwendungen. Ändern Sie die Suche oder die Filter.</div></div>
<section class="selection" aria-label="Freigabeauswahl"><div class="selection-top"><div><h3 id="selection-count">Optionale Anpassung des Importindex</h3><p>Optionale Anpassung: Der fertige Standardindex enthält die zusätzlichen Vorlagen; Bestandsvarianten sind optional. Ein Export ändert noch keine laufende Installation.</p></div><span class="badge green">Ausschließlich native Vorlagen</span></div><div class="export-buttons"><button type="button" class="btn primary" id="export-catalog" disabled>catalog.json herunterladen</button><button type="button" class="btn" id="export-selection" disabled>freigabe.json herunterladen</button></div><div class="hint">Der fertige <strong>catalog.json</strong> im Paket kann direkt importiert werden. Diese Auswahl ist nur für eigene Anpassungen gedacht. Optionaler Hashcheck: <span class="code">python scripts/release_catalog.py --selection freigabe.json</span>. Bei Manifeständerungen den Admin-Katalog neu bauen.</div><div class="toast" id="toast" role="status" hidden></div></section>
<section class="steps"><h2>Fertigen Katalog verwenden</h2><ol><li><strong>Katalogquelle importieren.</strong> Der mitgelieferte catalog.json enthält die zusätzlichen nativen Vorlagen ohne die acht vorhandenen App-Identitäten und benötigt keinen vorherigen Auswahl- oder Exportlauf.</li><li><strong>Anwendungen im Insula-Katalog nutzen.</strong> Neu importierte Einträge sind standardmäßig sichtbar. Beim einzelnen Deployment die jeweiligen URL-, Zugangsdaten-, Modell- oder Speicherparameter angeben.</li><li><strong>Optional anpassen.</strong> Diese Übersicht kann einen kleineren Index erzeugen; das ist keine Voraussetzung für den Standardimport.</li><li><strong>Bei späterem Widerruf in Insula deaktivieren.</strong> Ein leerer Index sperrt bereits importierte Apps nicht zuverlässig. Den Admin-Schalter „Disable — hide from tenants“ verwenden; bestehende Deployments bleiben erhalten.</li></ol></section>
</section></div><footer><p><strong>Getrennte Ebenen:</strong> Dieser Offline-Katalog ist ein Prüf- und Auswahlbestand. Nicht importierte Kandidaten erscheinen dadurch noch nicht im Insula-Admin-Panel. <span class="code">catalog-available.json</span> dient nur als Vorlageninventar, nicht als pauschaler Freigabeindex. Eine App-Freigabe pro Tarif über <span class="code">min_plan</span> wird nicht zugesagt.</p><p><strong>Lizenzen:</strong> Open WebUI ist die ausdrücklich genehmigte Lizenz-Ausnahme. Crawl4AI ist eine gesperrte Lizenzreferenz. Optionale kommerzielle Module sind nicht pauschal eingeschlossen. Abgeleitete Katalogdaten: CC-BY-SA-3.0; eigenständiger Programmcode: MIT. <a href="third_party/QUELLEN_UND_LIZENZEN.md">Quellen und Attribution</a> · <a href="VALIDIERUNG.md">Prüfumfang</a> · <a href="BASELINE_ABGLEICH.md">Abgleich mit vorhandenen Katalogen</a> · <a href="APP_KATALOG.csv">Gesamter CSV-Katalog</a> · <a href="admin-registry.json">Maschinenlesbarer Bestand</a></p><p id="fingerprint" class="mono"></p></footer></main>
<dialog id="detail"><div class="dialog-head"><h2 id="detail-title"></h2><button class="btn small" id="close-detail" aria-label="Details schließen">Schließen</button></div><div class="dialog-body" id="detail-body"></div></dialog>
<script type="application/json" id="catalog-data">__CATALOG_DATA__</script>
<script>
"use strict";
const payload=JSON.parse(document.getElementById('catalog-data').textContent), registry=payload.registry, apps=registry.entries;
const byId=new Map(apps.map(a=>[a.id,a])), selected=new Set(apps.filter(a=>a.defaultIncluded).map(a=>a.id)), storageKey='ki-unit-selection-'+payload.registrySha256;
const $=id=>document.getElementById(id);let visible=[];
function node(tag,text,cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;}
function link(text,url,cls='btn small'){const n=node('a',text,cls);if(typeof url==='string'&&(/^(https?:\/\/)/.test(url)||/^(kiunit-[a-z0-9-]+\/|third_party\/|extras\/|integrations\/)/.test(url))){n.href=url;if(/^https?:/.test(url)){n.target='_blank';n.rel='noopener noreferrer';}}return n;}
function tell(message){$('toast').hidden=false;$('toast').textContent=message;}
function save(){try{localStorage.setItem(storageKey,JSON.stringify([...selected]));}catch(_){}}
try{const saved=localStorage.getItem(storageKey);if(saved!==null){selected.clear();for(const id of JSON.parse(saved))if(byId.get(id)?.approvalEligible)selected.add(id);}}catch(_){}
const cats=[...new Set(apps.map(a=>a.category))].sort((a,b)=>a.localeCompare(b,'de'));
for(const c of cats){const opt=node('option',c);opt.value=c;$('category').append(opt);}
for(const [status,label] of [...new Map(apps.map(a=>[a.mcp.status,a.mcp.label]))].sort((a,b)=>a[1].localeCompare(b[1],'de'))){const opt=node('option',label);opt.value=status;$('mcp').append(opt);}
$('stat-total').textContent=registry.counts.total;$('stat-native').textContent=registry.counts.nativeTemplates;$('stat-eligible').textContent=registry.counts.defaultImportCount;$('stat-review').textContent=registry.counts.reviewCandidates;
$('build-date').textContent='Bestandsstand '+new Date(registry.generatedAt).toLocaleString('de-DE',{timeZone:'Europe/Berlin',dateStyle:'long',timeStyle:'short'});
$('fingerprint').textContent='Register SHA-256: '+payload.registrySha256;
function statusLabel(a){if(a.baselineExisting)return ['Optionale Bestandsvariante','blue'];if(a.deploymentKind==='build-profile')return ['Buildprofil · Integration offen','blue'];if(a.deploymentKind==='batch-job')return ['Batchjob · Abnahme offen','blue'];if(a.status==='native-license-review')return ['Lizenzreferenz · gesperrt','amber'];if(a.status==='native-incomplete')return ['Vorlage · Prüfung offen','amber'];if(a.approvalEligible)return ['Native Vorlage · Laufzeit offen','green'];return [a.composePath?'Compose-Reviewkandidat':'Projekt-Reviewkandidat','blue'];}
function updateSelection(){const count=selected.size;$('selection-count').textContent=count+' Anwendung'+(count===1?'':'en')+' ausgewählt';const ready=count>0;$('export-catalog').disabled=!ready;$('export-selection').disabled=!ready;save();}
function render(){const q=$('search').value.toLocaleLowerCase('de-DE').trim(),cat=$('category').value,status=$('status').value,mcp=$('mcp').value;
visible=apps.filter(a=>(!q||[a.name,a.canonicalName,a.description,a.id,a.sourceUrl,a.category,...a.tags].join(' ').toLocaleLowerCase('de-DE').includes(q))&&(!cat||a.category===cat)&&(!mcp||a.mcp.status===mcp)&&(!status||(status==='default'?a.defaultIncluded:status==='baseline'?a.baselineExisting:status==='eligible'?a.approvalEligible:status==='native'?!!a.nativeCode:status==='selected'?selected.has(a.id):a.status===status)));
$('result-count').replaceChildren(node('strong',visible.length+' Treffer'),document.createTextNode(' von '+apps.length+' Anwendungen'));
const fragment=document.createDocumentFragment();for(const a of visible){const tr=node('tr');if(selected.has(a.id))tr.className='selected';const checkbox=node('input');checkbox.type='checkbox';checkbox.disabled=!a.approvalEligible;checkbox.checked=selected.has(a.id);checkbox.setAttribute('aria-label',a.name+' auswählen');checkbox.title=a.approvalEligible?'Optionalen Importindex anpassen':'Kein freigabefähiges natives Template';checkbox.addEventListener('change',()=>{checkbox.checked?selected.add(a.id):selected.delete(a.id);render();});const selectCell=node('td');selectCell.append(checkbox);tr.append(selectCell);
const nameCell=node('td');nameCell.append(node('span',a.name,'app-name'),node('div',a.description,'desc'),node('div',a.id,'app-id'));tr.append(nameCell);const catCell=node('td');catCell.append(node('div',a.category,'category'));tr.append(catCell);
const stateCell=node('td'),[text,color]=statusLabel(a);stateCell.append(node('span',text,'badge '+color),node('div',a.baselineExisting?'Bereits im Community-Katalog':a.approvalEligible?'Laufzeitprüfung offen':a.nativeCode?'Nicht auswählbar':'Nicht direkt importierbar','subline'));tr.append(stateCell);
const mc=node('td');mc.append(node('span',a.mcp.label,'badge'),node('div',a.license,'license'));if(a.licenseKind==='approved-exception')mc.append(node('div','Genehmigte Ausnahme','subline'));tr.append(mc);const dc=node('td'),button=node('button','Details','btn small');button.type='button';button.addEventListener('click',()=>showDetail(a));dc.append(button);tr.append(dc);fragment.append(tr);}
$('rows').replaceChildren(fragment);$('empty').hidden=visible.length>0;$('select-visible').disabled=!visible.some(a=>a.approvalEligible&&!selected.has(a.id));updateSelection();}
function section(body,title,items,ordered=false){if(!items?.length)return;body.append(node('h3',title));const list=node(ordered?'ol':'ul');for(const text of items)list.append(node('li',text));body.append(list);}
function showDetail(a){$('detail-title').textContent=a.name;const body=$('detail-body');body.replaceChildren(node('p',a.description));const grid=node('div',undefined,'detail-grid');for(const [key,value] of [['Bereitstellung',statusLabel(a)[0]],['Lizenz',a.license],['Laufzeitstatus','Kein Containerlauf bestätigt'],['MCP',a.mcp.label],['Quellnachweis',a.licenseEvidence==='primary-license-file'?'Erfasste Primär-Lizenzdatei':a.licenseEvidence==='native-project-review'?'Native Projektprüfung':'OSS-Quellkatalog; Releaseprüfung offen'],['Version / Stand',a.templateVersion||'Projektquelle prüfen']]){const n=node('div');n.append(node('strong',key),document.createTextNode(value));grid.append(n);}body.append(grid);
const links=node('div',undefined,'detail-links');links.append(link('Projekt / Quellcode',a.sourceUrl),link('Dokumentation',a.documentationUrl),link('Lizenzquelle',a.licenseUrl));if(a.manifestPath)links.append(link('Natives Manifest',a.manifestPath));if(a.readmePath)links.append(link('Einrichtung',a.readmePath));if(a.composePath)links.append(link('Compose-Referenz',a.composePath));if(a.licenseEvidencePath)links.append(link('Lizenznachweis lokal',a.licenseEvidencePath));if(a.runtipiSourceUrl)links.append(link('Runtipi-Referenz',a.runtipiSourceUrl));body.append(links);
if(a.mcp.description){body.append(node('h3','MCP und Integration'),node('p',a.mcp.description));const ml=node('div',undefined,'detail-links');for(const [i,url]of (a.mcp.sourceUrls||[]).entries())ml.append(link('MCP-Quelle '+(i+1),url));body.append(ml);}if(a.mcp.connectors?.length){for(const c of a.mcp.connectors){body.append(node('h3',c.name),node('p',(c.transport||'')+' · '+(c.offline||'')));section(body,'Erforderliche Einrichtung',c.adminSetup,true);section(body,'Grenzen',c.limitations);const fragments=node('div',undefined,'detail-links');for(const file of c.hermesFragments||[])fragments.append(link(file.split('/').pop(),file));body.append(fragments);}}section(body,'Einrichtung nach dem Deployment',a.setupSteps,true);section(body,'Betrieb und Grenzen',a.notes);section(body,'Enthaltene Images',a.images);if(a.manifestSha256){body.append(node('h3','Manifest-Prüfsumme'),node('p',a.manifestSha256,'mono'));}body.append(node('h3','Attribution'),node('p',a.metadataAttribution));$('detail').showModal();}
function download(filename,content,type){const blob=new Blob([content],{type}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=filename;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);tell(filename+' wurde zum Download erstellt. Noch keine Änderung am Insula-Server.');}
function selection(){const entries=[...selected].filter(id=>byId.get(id)?.approvalEligible).sort();if(!entries.length)throw new Error('Für einen angepassten Index mindestens eine native Vorlage auswählen. Der mitgelieferte Standardindex ist bereits vollständig.');return entries;}
$('export-selection').addEventListener('click',()=>{try{const entries=selection();download('freigabe.json',JSON.stringify({schemaVersion:1,catalogId:registry.catalogId,registrySha256:payload.registrySha256,entries,manifestSha256:Object.fromEntries(entries.map(id=>[id,byId.get(id).manifestSha256]))},null,2)+'\n','application/json');}catch(e){tell(e.message);}});
$('export-catalog').addEventListener('click',()=>{try{const entries=selection();download('catalog.json',JSON.stringify({version:'1',name:'KI Unit – freigegebene Anwendungen',description:'Vorbereitete native Vorlagen; Laufzeitprüfung offen. Register SHA-256: '+payload.registrySha256,entries},null,2)+'\n','application/json');}catch(e){tell(e.message);}});
$('export-csv').addEventListener('click',()=>{const fields=['ID','Anwendung','Kategorie','Status','Lizenz','MCP','Quelle','Beschreibung'];const quote=v=>'"'+String(v??'').replace(/^[=+@-]/,"'$&").replaceAll('"','""')+'"';const rows=[fields,...visible.map(a=>[a.id,a.name,a.category,a.status,a.license,a.mcp.label,a.sourceUrl,a.description])];download('KI_Unit_Katalog_Treffer.csv','\ufeff'+rows.map(r=>r.map(quote).join(';')).join('\r\n')+'\r\n','text/csv;charset=utf-8');});
$('select-visible').addEventListener('click',()=>{for(const a of visible)if(a.approvalEligible)selected.add(a.id);render();});$('clear-selection').addEventListener('click',()=>{selected.clear();render();});
for(const id of ['search','category','status','mcp'])$(id).addEventListener(id==='search'?'input':'change',render);$('reset').addEventListener('click',()=>{for(const id of ['search','category','status','mcp'])$(id).value='';render();});$('close-detail').addEventListener('click',()=>$('detail').close());$('detail').addEventListener('click',e=>{if(e.target===$('detail')){const r=$('detail').getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)$('detail').close();}});render();
</script></body></html>'''


if __name__ == "__main__":
    raise SystemExit(main())
