#!/usr/bin/env python3
"""Build non-secret parameter values from a verified tenant/domain/model profile.
Does not deploy, call Insula, create accounts, print secrets or read portal passwords.
Run from the repository checkout. Only explicitly mapped fields are populated.
"""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app", help="Catalog entry code, e.g. kiunit-hermes")
    parser.add_argument("--tenant-email")
    parser.add_argument("--hostname", help="Verified hostname assigned to this app, without scheme or path")
    parser.add_argument("--ollama-url", help="Approved internal Ollama base URL, without /v1")
    parser.add_argument("--openai-compatible-url", help="Approved internal OpenAI-compatible URL including /v1")
    parser.add_argument("--model")
    args = parser.parse_args()
    codes = json.loads((ROOT / "catalog.json").read_text())["entries"]
    if args.app not in codes:
        parser.error("Unknown catalog entry")
    hostname = args.hostname
    if hostname and (len(hostname) > 253 or not re.fullmatch(r"[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)+", hostname)):
        parser.error("Use an actual verified DNS hostname, without scheme, port or path")
    if args.tenant_email and not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", args.tenant_email):
        parser.error("Invalid tenant email")
    for value, option in [(args.ollama_url, "--ollama-url"), (args.openai_compatible_url, "--openai-compatible-url")]:
        if value:
            u = urlsplit(value)
            if u.scheme not in ("http", "https") or not u.hostname or u.username or u.password or u.query or u.fragment:
                parser.error(option + " must be an HTTP(S) URL without embedded credentials or query/fragment")
    if args.ollama_url and args.ollama_url.rstrip("/").endswith("/v1"):
        parser.error("--ollama-url must not include /v1")
    if args.openai_compatible_url and not args.openai_compatible_url.rstrip("/").endswith("/v1"):
        parser.error("--openai-compatible-url must include /v1")
    sources = {"tenant_email": args.tenant_email, "selected_hostname": hostname,
               "selected_https_url": ("https://" + hostname if hostname else None),
               "ollama_url": args.ollama_url, "openai_compatible_url": args.openai_compatible_url,
               "model_id": args.model}
    mapping = json.loads((ROOT / "docs" / "one-click-profile-map.json").read_text())["mapping"].get(args.app, {})
    manifest = json.loads((ROOT / args.app / "manifest.json").read_text())
    parameters = manifest.get("parameters", [])
    generated = set(manifest.get("env_vars", {}).get("generated", []))
    configurable = set(manifest.get("env_vars", {}).get("configurable", []))
    configuration = {}
    missing = []
    for p in parameters:
        key = p["key"]
        if key in generated or p.get("type") == "secret":
            if p.get("required") and key not in generated:
                missing.append(key)
            continue
        if key not in configurable:
            if p.get("required") and key not in generated:
                missing.append(key)
            continue
        value = sources.get(mapping.get(key)) if key in mapping else p.get("default")
        if value is not None and value != "":
            configuration[key] = value
        elif p.get("required"):
            missing.append(key)
    login_map = json.loads((ROOT / "docs" / "first-login-map.json").read_text())["entries"]
    login = login_map.get(args.app, {"mode": "review_required", "release_ready": False})
    for key in login.get("login_secret_refs", []) + login.get("service_access_secret_refs", []):
        if key not in generated:
            parser.error("Stale first-login mapping: " + key)
    print(json.dumps({"entry": args.app, "configuration": configuration,
                      "first_login": {k: v for k, v in login.items() if k not in ("other_generated_secret_refs", "review_secret_refs")},
                      "remaining_required_inputs": missing,
                      "generated_by_insula": sorted(generated),
                      "status": "NEEDS_INPUT" if missing else "PARAMETERS_PREPARED_NOT_DEPLOYED"},
                     ensure_ascii=False, indent=2))
if __name__ == "__main__":
    main()
