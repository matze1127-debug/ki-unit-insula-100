#!/usr/bin/env python3
"""Create Insula's published catalog.json from an explicit administrator selection.

Original code: MIT. This writes a local index only; it performs no server calls.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile


def read_json(path):
    if path.is_symlink(): raise ValueError(f"Refusing symbolic link: {path.name}")
    def unique(pairs):
        value = {}
        for key, item in pairs:
            if key in value: raise ValueError("Duplicate JSON key")
            value[key] = item
        return value
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def atomic_write(path, data):
    if path.is_symlink(): raise ValueError("Refusing a symbolic-link output")
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix=".catalog-release-", suffix=".json", dir=path.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2); file.write("\n")
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary): os.unlink(temporary)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--selection", type=Path, help="freigabe.json exported by ADMIN_KATALOG.html")
    choice.add_argument("--all-eligible", action="store_true", help="Select every technically prepared, license-eligible native template")
    choice.add_argument("--default-only", action="store_true", help="Select additional default templates only; omit existing baseline-app variants")
    parser.add_argument("--pilot", action="store_true", help="Create catalog-pilot.json for a separate test installation; does not assert completed pilot acceptance")
    parser.add_argument("--output", type=Path, help="Default: catalog.json under the package root")
    parser.add_argument("--dry-run", action="store_true", help="Print proposed index without changing files")
    args = parser.parse_args(argv); root = args.root.resolve()
    try:
        registry_path = root / "admin-registry.json"; registry = read_json(registry_path)
        if registry.get("catalogId") != "ki-unit-insula-admin" or registry.get("schemaVersion") != 1:
            raise ValueError("Unsupported admin-registry.json; rebuild the admin artifacts")
        entries = registry.get("entries")
        if not isinstance(entries, list): raise ValueError("Registry entries are invalid")
        by_id = {entry["id"]: entry for entry in entries}
        if len(by_id) != len(entries): raise ValueError("Registry contains duplicate IDs")
        registry_hash = digest(registry_path)
        if args.all_eligible or args.default_only:
            selection = {"schemaVersion": 1, "catalogId": registry["catalogId"], "registrySha256": registry_hash,
                         "entries": [r["id"] for r in entries if r.get("approvalEligible") is True and (args.all_eligible or r.get("defaultIncluded") is True)]}
        else:
            selection = read_json(args.selection)
        if not isinstance(selection, dict) or selection.get("schemaVersion") != 1 or selection.get("catalogId") != registry["catalogId"]:
            raise ValueError("Selection must use schemaVersion 1 and this catalogId")
        if selection.get("registrySha256") != registry_hash:
            raise ValueError("The selection was exported from a different registry snapshot; review and export again")
        chosen = selection.get("entries")
        if not isinstance(chosen, list) or not all(isinstance(code, str) for code in chosen): raise ValueError("Selection entries must be an array of native IDs")
        if len(set(chosen)) != len(chosen): raise ValueError("Selection contains duplicate IDs")
        available = read_json(root / "catalog-available.json")
        available_ids = set(available.get("entries", []))
        selected_hashes = selection.get("manifestSha256") or {}
        if not isinstance(selected_hashes, dict): raise ValueError("manifestSha256 must be an object")
        for code in chosen:
            if not re.fullmatch(r"kiunit-[a-z0-9-]+", code): raise ValueError(f"Invalid native ID: {code}")
            row = by_id.get(code)
            if not row or row.get("nativeCode") != code or row.get("approvalEligible") is not True or row.get("nativeStaticValidated") is not True:
                raise ValueError(f"Not an eligible prepared native template: {code}")
            if code not in available_ids: raise ValueError(f"Native template missing from catalog-available.json: {code}")
            if code == "kiunit-crawl4ai" or row.get("licenseKind") == "review-required": raise ValueError(f"License-review reference cannot be released: {code}")
            manifest_path = root / code / "manifest.json"; metadata_path = root / code / "metadata.json"
            if not manifest_path.is_file() or manifest_path.is_symlink() or not metadata_path.is_file() or metadata_path.is_symlink():
                raise ValueError(f"Missing or linked native source files: {code}")
            if digest(manifest_path) != row.get("manifestSha256") or digest(metadata_path) != row.get("metadataSha256"):
                raise ValueError(f"Native files changed since registry build: {code}; rebuild and review before export")
            if code in selected_hashes and selected_hashes[code] != row["manifestSha256"]:
                raise ValueError(f"Selection manifest checksum mismatch: {code}")
            manifest = read_json(manifest_path); metadata = read_json(metadata_path)
            if manifest.get("code") != code or metadata.get("licenseReviewRequired") or metadata.get("standardApprovalEligible") is False:
                raise ValueError(f"Native code or current approval eligibility failed: {code}")
        output = args.output.resolve() if args.output else root / ("catalog-pilot.json" if args.pilot else "catalog.json")
        previous = read_json(output).get("entries", []) if output.is_file() else []
        removed = sorted(set(previous) - set(chosen))
        index = {"version": "1", "name": "KI Unit – Pilotvorlagen für separate Testinstallation" if args.pilot else "KI Unit – freigegebene Anwendungen",
                 "description": ("Optionaler Testindex. Import macht Apps in der Testinstallation sichtbar; kein Laufzeittest behauptet. Register SHA-256: " if args.pilot else "Vorbereitete native Anwendungsvorlagen. Technisch statisch geprüft; Laufzeitprüfung offen. Register SHA-256: ") + registry_hash,
                 "entries": sorted(chosen)}
        if args.dry_run:
            print(json.dumps(index, ensure_ascii=False, indent=2))
        else:
            atomic_write(output, index)
            print(f"Created {output.name}: {len(chosen)} explicitly selected native entries.")
        if removed:
            print("Local index removes: " + ", ".join(removed), file=sys.stderr)
            print("This is not a server-side revocation. Disable those entries in Insula to revoke new deployments reliably.", file=sys.stderr)
        if not chosen:
            print("Empty index: no first-time imports. Insula does NOT withdraw previously imported entries when the index becomes empty.", file=sys.stderr)
        if args.pilot:
            print("PILOT ONLY: use a separate test Insula installation. Import enables the selected entries there; no completed pilot acceptance is asserted.", file=sys.stderr)
        print("No application was deployed and no Insula server was contacted. Existing deployments are unaffected.", file=sys.stderr)
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("Release refused: " + str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
