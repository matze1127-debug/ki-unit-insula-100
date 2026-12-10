#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

def main() -> int:
    ap=argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--release", action="store_true")
    ns=ap.parse_args()
    root=Path(ns.root).resolve()
    cat=json.loads((root/"catalog.json").read_text(encoding="utf-8"))
    entries=cat.get("entries")
    errors=[]; warnings=[]
    if not isinstance(entries,list) or len(entries)!=100:
        errors.append(f"catalog entries must be exactly 100, got {len(entries) if isinstance(entries,list) else 'invalid'}")
        entries=[]
    if len(set(entries))!=len(entries):
        errors.append("duplicate catalog entries")
    for slug in entries:
        p=root/slug/"manifest.json"
        if not p.is_file():
            errors.append(f"missing manifest: {slug}")
            continue
        try:
            m=json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"invalid json {slug}: {e}")
            continue
        if m.get("code")!=slug:
            errors.append(f"code mismatch: {slug}")
        if not m.get("components"):
            errors.append(f"no components: {slug}")
        for c in m.get("components",[]):
            img=c.get("image","")
            if not isinstance(img,str) or not img:
                errors.append(f"missing image: {slug}/{c.get('name')}")
            if ns.release and ("BUILD_REQUIRED" in img or "REPLACE_OWNER" in img):
                errors.append(f"unresolved custom image: {slug}/{c.get('name')}")
    if ns.release:
        placeholders=[]
        for p in root.glob("kiunit-*/manifest.json"):
            txt=p.read_text(encoding="utf-8")
            if "BUILD_REQUIRED" in txt or "REPLACE_OWNER" in txt:
                placeholders.append(str(p.relative_to(root)))
        if placeholders:
            errors.append("placeholders remain: "+", ".join(placeholders))

    report={"mode":"release" if ns.release else "source","entries":len(entries),"errors":errors,"warnings":warnings}
    print(json.dumps(report,indent=2))
    return 1 if errors else 0
if __name__=="__main__":
    raise SystemExit(main())
