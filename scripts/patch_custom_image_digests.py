#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, re
from pathlib import Path

PLACEHOLDERS = ("BUILD_REQUIRED", "REPLACE_OWNER")

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--lock", required=True, help="JSON written by build_custom_images.sh")
    ns = ap.parse_args()
    root = Path(ns.root).resolve()
    lock = json.loads(Path(ns.lock).read_text(encoding="utf-8"))
    items = lock.get("images", [])
    if len(items) != 7:
        raise SystemExit(f"expected 7 image lock entries, got {len(items)}")

    for item in items:
        slug = item["slug"]
        ref = item["immutable_ref"]
        if not re.fullmatch(r"[a-z0-9._/-]+@sha256:[0-9a-f]{64}", ref):
            raise SystemExit(f"invalid immutable image reference for {slug}: {ref}")
        manifest_path = root / slug / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        replaced = 0
        for component in manifest.get("components", []):
            image = component.get("image")
            if isinstance(image, str) and any(p in image for p in PLACEHOLDERS):
                component["image"] = ref
                replaced += 1
        if replaced != 1:
            raise SystemExit(f"{slug}: expected exactly one custom image placeholder, replaced {replaced}")
        tags = [t for t in manifest.get("tags", []) if t not in {"image-build-required"}]
        if "image-built-by-release-workflow" not in tags:
            tags.append("image-built-by-release-workflow")
        manifest["tags"] = tags
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Catalog becomes publishable only after all seven immutable refs exist.
    catalog_path = root / "catalog.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    catalog["name"] = "KI Unit - 100 Insula-Vorlagen"
    catalog["description"] = (
        "Eigenstaendiger Katalog mit 100 Insula-Manifests. "
        "Sieben KI-Unit-Fachimages wurden im Release-Workflow gebaut und auf immutable SHA-256-Digests gepinnt. "
        "Live-Installationen auf Insula sind weiterhin separat abzunehmen."
    )
    catalog_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    leftovers = []
    for p in root.glob("kiunit-*/manifest.json"):
        s = p.read_text(encoding="utf-8")
        if any(x in s for x in PLACEHOLDERS):
            leftovers.append(str(p.relative_to(root)))
    if leftovers:
        raise SystemExit("unpatched image placeholders: " + ", ".join(leftovers))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
