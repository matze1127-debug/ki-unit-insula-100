#!/usr/bin/env python3
"""Validate the KI Unit catalog against Insula's native manifest contract.

No images, application commands, networks or Kubernetes APIs are executed.
The upstream JSON Schema and optional renderer are read from external checkouts;
neither is bundled. JSON reports deliberately omit environment-variable values.
"""

from __future__ import annotations

import argparse
import copy
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from typing import Any
from urllib.parse import quote


REFERENCE_PLATFORM_COMMIT = "66f7b20224e30354e89a50aacb0e191942dfbfef"
REFERENCE_CATALOG_COMMIT = "e935e740aa11d77c991cd069e0962319aa2701df"
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*[a-z0-9]$")
DNS_LABEL = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
VOLUME_KEY = re.compile(r"^(?:\.|[a-z][a-z0-9_-]{0,63})$")
ENV_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
TOKEN = re.compile(r"\{\{(SERVICE|ENV_URLSAFE|ENV):([^{}]+)\}\}")
SECRET_NAME = re.compile(r"(?:^|_)(?:PASSWORD|PASSWD|SECRET|API_KEY|TOKEN|ENCRYPTION_KEY|APP_KEY)(?:$|_)", re.I)
BOOLEAN_SECRET_POLICY_KEYS = {"PASSWORD_REQUIRE_UPPERCASE", "PASSWORD_REQUIRE_LOWERCASE", "PASSWORD_REQUIRE_SPECIAL", "OPENPROJECT_SEED__ADMIN__USER__PASSWORD__RESET", "PGADMIN_CONFIG_MASTER_PASSWORD_REQUIRED"}
FLOATING_TAGS = {"latest", "release", "stable", "edge", "nightly", "dev", "canary", "beta", "alpha", "rc", "apache", "fpm", "alpine", "rootless"}
PUBLIC_URL_KEYS = {"APP_URL", "PUBLIC_URL", "SITE_URL", "ROOT_URL", "FRONTEND_URL", "WEB_URL", "PAPERLESS_URL", "NEXT_PUBLIC_APP_URL", "VIKUNJA_SERVICE_PUBLICURL"}
MAX_JSON_BYTES = 2 * 1024 * 1024
NOT_CHECKED = [
    "Container image existence, signatures, vulnerabilities and CPU architecture",
    "Application startup, migrations, first login, upgrade and backup/restore",
    "Live Insula import, Kubernetes admission, DNS, TLS and network reachability",
    "Application licenses, commercial/OEM rights and metadata claims",
    "MCP implementation, authentication, tool behavior and metadata MCP status",
    "GPU support or effectiveness of Helm-only configuration",
]


def issue(issues: list[dict], severity: str, code: str, message: str, entry: str | None = None, path: str = "") -> None:
    issues.append({"severity": severity, "code": code, "entry": entry, "path": path, "message": message})


def unique_object(pairs: list[tuple[str, Any]]) -> dict:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def read_json(path: Path) -> Any:
    if path.is_symlink():
        raise ValueError("symbolic links are not valid catalog archive members")
    if path.stat().st_size > MAX_JSON_BYTES:
        raise ValueError("JSON file exceeds Insula's 2 MiB limit")
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_commit(path: Path) -> str | None:
    try:
        result = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=5)
        value = result.stdout.strip()
        return value if result.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", value) else None
    except (OSError, subprocess.SubprocessError):
        return None


def discover_checkout(root: Path, name: str) -> Path | None:
    for parent in (root, *root.parents):
        candidate = parent / "tmp" / name
        if candidate.is_dir():
            return candidate
    return None


def string_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def quantity(value: Any, cpu: bool = False) -> float:
    if not isinstance(value, str):
        raise ValueError("resource quantity must be a string")
    if cpu:
        if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?m", value):
            return float(value[:-1])
        if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
            return float(value) * 1000
    else:
        match = re.fullmatch(r"([0-9]+)(Mi|Gi)", value)
        if match:
            return float(match[1]) * (1024 if match[2] == "Gi" else 1)
    raise ValueError("invalid resource quantity")


def js_string(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def placeholder(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    normalized = value.strip().lower()
    return normalized in {"changeme", "change-me", "change_me", "replace-me", "your-password", "your-api-key"} or bool(re.fullmatch(r"<[^>]+>", normalized))


def public_sdk_placeholder(key: str, value: Any) -> bool:
    # Explicitly documented non-secret for SDKs talking to a local no-auth model.
    # This is not a credential and does not prove that the target is authenticated.
    return key.endswith("_API_KEY") and value == "local-no-auth"


def pinned_image(image: Any) -> bool:
    if not isinstance(image, str) or not image or any(char.isspace() for char in image):
        return False
    if "@" in image:
        return re.search(r"@sha256:[0-9a-f]{64}$", image) is not None
    final = image.rsplit("/", 1)[-1]
    tag = final.rsplit(":", 1)[1] if ":" in final else ""
    if not tag:
        return False
    # Immutable Jitsi release designators (stable-11146) are not floating stable tags.
    if re.fullmatch(r"stable-[0-9]{4,}(?:-[0-9]+)?", tag.lower()):
        return True
    # Variant tags such as stable-apache/latest-rootless are still floating.
    return tag.lower() not in FLOATING_TAGS and re.split(r"[-_.]", tag.lower())[0] not in FLOATING_TAGS


def synthetic_value(parameter: dict) -> Any:
    kind, key = parameter.get("type"), parameter.get("key", "").upper()
    if kind == "boolean":
        return True
    if kind == "integer":
        return 1
    if kind == "string[]":
        return ["validation"]
    if kind == "secret":
        return "ValidationOnly_NotASecret_1234567"
    if "URL" in key or "URI" in key:
        return "https://catalog-validation.invalid"
    if "EMAIL" in key or key.endswith("_MAIL"):
        return "validation@example.invalid"
    if "DOMAIN" in key or key.endswith("HOST"):
        return "catalog-validation.invalid"
    return "validation"


def generated_value(key: str) -> str:
    # Deterministic fixtures; never operational secrets or random credentials.
    length = 64 if key.upper().endswith("KEY_BASE") else 32
    return ("ValidationOnly_0123456789abcdefXYZ" * 3)[:length]


def validate_resources(manifest: dict, entry: str, issues: list[dict]) -> None:
    resources = manifest.get("resources", {})
    if not isinstance(resources, dict):
        return
    for profile in ("minimum", "recommended"):
        values = resources.get(profile)
        if not isinstance(values, dict):
            issue(issues, "error", "RESOURCE_PROFILE", "A minimum and recommended resource profile are required.", entry, f"resources.{profile}")
            continue
        for key in ("cpu", "memory"):
            try:
                if quantity(values.get(key), cpu=key == "cpu") <= 0:
                    raise ValueError()
                if key == "cpu" and values[key].endswith("m"):
                    raise ValueError()
            except ValueError:
                issue(issues, "error", "RESOURCE_QUANTITY", "Use positive decimal CPU cores and integer Mi/Gi memory in manifest profiles.", entry, f"resources.{profile}.{key}")
    components = [c for c in manifest.get("components", []) if isinstance(c, dict)]
    budget = [c for c in components if c.get("type") != "job" and not (c.get("resources", {}).get("cpu") or c.get("resources", {}).get("memory"))]
    declared = [c for c in budget if "resourceShare" in c]
    if declared and len(declared) != len(budget):
        issue(issues, "error", "PARTIAL_RESOURCE_SHARE", "All budget-bearing components must declare resourceShare, or none may do so.", entry)
    for component in declared:
        share = component.get("resourceShare")
        if not isinstance(share, dict):
            issue(issues, "error", "RESOURCE_SHARE", "resourceShare must be an object.", entry)
            continue
        weight = share.get("weight")
        if not isinstance(weight, int) or isinstance(weight, bool) or not 1 <= weight <= 1000:
            issue(issues, "error", "RESOURCE_WEIGHT", "resourceShare.weight must be an integer from 1 through 1000.", entry, component.get("name", ""))
    if declared and len(declared) == len(budget):
        try:
            # Exact sync-time defaults, which differ from allocator CPU defaults.
            floor_cpu = sum(quantity(c["resourceShare"].get("minCpu", "50m"), True) for c in budget)
            floor_mem = sum(quantity(c["resourceShare"].get("minMemory", "64Mi")) for c in budget)
            recommended = resources.get("recommended", {})
            if floor_cpu > quantity(recommended.get("cpu"), True) or floor_mem > quantity(recommended.get("memory")):
                issue(issues, "error", "RESOURCE_MINIMA_EXCEED_BUDGET", "Sum of component minima exceeds the recommended budget.", entry)
        except (ValueError, KeyError, TypeError):
            issue(issues, "error", "RESOURCE_SHARE_QUANTITY", "Cannot evaluate component resource minima.", entry)


def validate_manifest(manifest: Any, directory: Path, issues: list[dict], schema_validator: Any) -> bool:
    entry = directory.name
    if not isinstance(manifest, dict):
        issue(issues, "error", "MANIFEST_OBJECT", "manifest.json must contain an object.", entry)
        return False
    if schema_validator is not None:
        for error in sorted(schema_validator.iter_errors(manifest), key=lambda e: str(list(e.absolute_path))):
            # jsonschema's full message can contain the instance, including secrets.
            path = "/" + "/".join(str(p) for p in error.absolute_path)
            issue(issues, "error", "JSON_SCHEMA", f"Original upstream schema constraint failed: {error.validator}.", entry, path)
    required = ("name", "code", "type", "version", "description", "components", "networking", "volumes", "resources", "health_check", "parameters", "tags")
    for key in required:
        if key not in manifest:
            issue(issues, "error", "MISSING_FIELD", "Required manifest field is absent.", entry, key)
    code = manifest.get("code")
    if not isinstance(code, str) or not SLUG.fullmatch(code) or not 2 <= len(code) <= 50 or code != entry:
        issue(issues, "error", "CODE_DIRECTORY", "Code must be a valid 2–50 character slug identical to the directory name.", entry, "code")
    structural = {"components": list, "volumes": list, "parameters": list, "networking": dict, "resources": dict}
    for key, expected in structural.items():
        if not isinstance(manifest.get(key), expected):
            issue(issues, "error", "FIELD_TYPE", "Required structural field has an invalid type.", entry, key)
            return False
    if not manifest["components"]:
        issue(issues, "error", "NO_COMPONENTS", "Declare at least one explicit component; no legacy image fallback is used by this catalog.", entry)
    if not (directory / "icon.png").is_file():
        issue(issues, "warning", "ICON_MISSING", "icon.png is missing; the upstream repository validator expects an icon.", entry)
    if "disabled" in manifest or "is_active" in manifest:
        issue(issues, "error", "NOT_AN_APPROVAL_GATE", "Manifest disabled/is_active fields are not an Insula import approval gate.", entry)

    volume_keys: set[str] = set()
    volume_paths: set[str] = set()
    for volume in manifest["volumes"]:
        if not isinstance(volume, dict):
            issue(issues, "error", "VOLUME_OBJECT", "Volume definition must be an object.", entry)
            continue
        key, mount = volume.get("local_path"), volume.get("container_path")
        if not isinstance(key, str) or not VOLUME_KEY.fullmatch(key):
            issue(issues, "error", "VOLUME_LOCAL_PATH", "local_path must be '.' or one safe lowercase directory segment.", entry)
        elif key in volume_keys:
            issue(issues, "error", "DUPLICATE_VOLUME", "Volume local_path must be unique.", entry, key)
        else:
            volume_keys.add(key)
        if not isinstance(mount, str) or not mount.startswith("/") or ".." in mount.split("/"):
            issue(issues, "error", "VOLUME_CONTAINER_PATH", "Container mount must be an absolute path without '..'.", entry)
        else:
            volume_paths.add(mount)

    names: set[str] = set()
    ingress: list[tuple[str, int]] = []
    for component in manifest["components"]:
        if not isinstance(component, dict):
            issue(issues, "error", "COMPONENT_OBJECT", "Component definition must be an object.", entry)
            return False
        name = component.get("name")
        if not isinstance(name, str) or not DNS_LABEL.fullmatch(name) or len(name) > 63:
            issue(issues, "error", "COMPONENT_NAME", "Component name must be a Kubernetes DNS label.", entry)
            continue
        if name in names:
            issue(issues, "error", "DUPLICATE_COMPONENT", "Component name is duplicated.", entry, name)
        names.add(name)
        image = component.get("image")
        if not isinstance(image, str) or not image:
            issue(issues, "error", "IMAGE_MISSING", "Component image is missing.", entry, name)
        elif not pinned_image(image):
            issue(issues, "error", "UNPINNED_IMAGE", "Use an explicit version tag or valid sha256 digest, not a floating tag.", entry, name)
        command = component.get("command", [])
        if not string_list(command):
            issue(issues, "error", "COMMAND_ARGUMENTS", "Component command must be an argv string array.", entry, name)
        elif any(TOKEN.search(argument) for argument in command):
            issue(issues, "error", "UNRESOLVED_COMMAND_TOKEN", "Native Insula does not expand SERVICE/ENV tokens inside command. Resolve the value in top-level env_vars and read that environment variable from the application command.", entry, name)
        refs = component.get("volumes")
        if not string_list(refs):
            issue(issues, "error", "EXPLICIT_COMPONENT_VOLUMES", "Each component must explicitly declare volumes, including [] for stateless components.", entry, name)
        else:
            if len(set(refs)) != len(refs):
                issue(issues, "error", "DUPLICATE_COMPONENT_VOLUME", "A component lists the same volume more than once.", entry, name)
            component_mounts=set()
            for ref in refs:
                if ref not in volume_keys:
                    issue(issues, "error", "UNKNOWN_COMPONENT_VOLUME", "Component refers to an undeclared volume key.", entry, f"{name}.{ref}")
                else:
                    mount=next(v["container_path"] for v in manifest["volumes"] if v.get("local_path")==ref)
                    if mount in component_mounts:
                        issue(issues,"error","DUPLICATE_MOUNT_PATH","A single component cannot mount two volumes at the same container path.",entry,f"{name}.{mount}")
                    component_mounts.add(mount)
        for field in ("env_vars", "args", "securityContext", "initContainers", "depends_on", "gpu"):
            if field in component:
                issue(issues, "error", "UNSUPPORTED_NATIVE_FIELD", "This field is ignored by the native resolver or forbidden by the original schema; do not rely on it.", entry, f"{name}.{field}")
        if component.get("optional"):
            issue(issues, "error", "OPTIONAL_IS_NOT_A_SWITCH", "The native renderer starts this component despite optional=true.", entry, name)
        ports = component.get("ports", [])
        if not isinstance(ports, list):
            issue(issues, "error", "PORTS_ARRAY", "Component ports must be an array.", entry, name)
            continue
        seen_ports: set[tuple[int, str]] = set()
        for port in ports:
            if not isinstance(port, dict) or not isinstance(port.get("port"), int) or isinstance(port.get("port"), bool) or not 1 <= port["port"] <= 65535 or port.get("protocol") not in {"TCP", "UDP"}:
                issue(issues, "error", "COMPONENT_PORT", "Use integer ports 1–65535 and TCP or UDP protocol.", entry, name)
                continue
            pair = (port["port"], port["protocol"])
            if pair in seen_ports:
                issue(issues, "error", "DUPLICATE_PORT", "Component contains a duplicate port/protocol pair.", entry, name)
            seen_ports.add(pair)
            if port.get("ingress") is True:
                ingress.append((name, port["port"]))
                if port["protocol"] != "TCP" or component.get("type") in {"job", "cronjob"}:
                    issue(issues, "error", "INGRESS_NOT_ROUTABLE", "HTTP ingress requires a TCP port on a long-running component.", entry, name)
    if manifest.get("type") in {"database", "service"}:
        if ingress:
            issue(issues, "error", "INTERNAL_SERVICE_INGRESS", "Database/service entries must not declare ingress ports.", entry)
    elif len(ingress) != 1:
        issue(issues, "error", "ONE_INGRESS_PORT", "A routable app must expose exactly one ingress port on exactly one component.", entry)
    for host_port in manifest["networking"].get("host_ports", []):
        if not isinstance(host_port, dict) or host_port.get("component") not in names:
            issue(issues, "error", "HOST_PORT_COMPONENT", "Host port references an unknown component.", entry)
        else:
            issue(issues, "warning", "HOST_PORT_ADMIN_GATE", "Host-port deployment requires Insula's separate operator permission and firewall configuration.", entry)
    validate_resources(manifest, entry, issues)

    env = manifest.get("env_vars", {})
    if not isinstance(env, dict):
        issue(issues, "error", "ENV_OBJECT", "env_vars must be an object.", entry)
        return False
    fixed, generated, configurable = env.get("fixed", {}), env.get("generated", []), env.get("configurable", [])
    if not isinstance(fixed, dict) or not all(isinstance(v, str) for v in fixed.values()) or not string_list(generated) or not string_list(configurable):
        issue(issues, "error", "ENV_DECLARATIONS", "fixed must map strings to strings; generated/configurable must be string arrays.", entry)
        return False
    declared_env = set(fixed) | set(generated) | set(configurable)
    for key in declared_env:
        if not ENV_NAME.fullmatch(key):
            issue(issues, "error", "ENV_NAME", "Use a portable environment variable name, not a dotted Helm parameter.", entry, key)
    for label, sequence in (("generated", generated), ("configurable", configurable)):
        if len(set(sequence)) != len(sequence):
            issue(issues, "error", "DUPLICATE_ENV_DECLARATION", "Duplicate environment variable declaration.", entry, label)
    for key in set(generated) & set(fixed):
        issue(issues, "error", "GENERATED_SECRET_COLLISION", "A fixed value is overwritten by native secret generation; declare the key only as generated.", entry, key)
    for key in set(generated) & set(configurable):
        issue(issues, "info", "REDUNDANT_GENERATED_ALLOWLIST", "Native resolution already adds generated keys to the ENV allowlist; configurable is redundant for this key.", entry, key)
    for key, value in fixed.items():
        if public_sdk_placeholder(key, value):
            issue(issues, "info", "PUBLIC_SDK_PLACEHOLDER", "Explicit local-no-auth SDK placeholder is not treated as a credential; target authentication is not verified.", entry, key)
        elif key in BOOLEAN_SECRET_POLICY_KEYS and value.lower() in {"true","false","0","1"}:
            pass  # Password policy switches are not password values.
        elif key == "TOKEN_EXPIRY" and re.fullmatch(r"[0-9]+[smhd]", value):
            pass  # ByteStash token lifetime is a duration, not a credential.
        elif SECRET_NAME.search(key) and value and not TOKEN.search(value):
            issue(issues, "error", "HARDCODED_SECRET", "Nonempty secret-like fixed value: generate it or require explicit user input.", entry, key)
        if key.upper() in PUBLIC_URL_KEYS and re.search(r"(?:localhost|127\.0\.0\.1|0\.0\.0\.0)", value):
            issue(issues, "error", "PUBLIC_URL_LOCALHOST", "Public app URL must be supplied by the administrator, not fixed to localhost.", entry, key)
        stripped = TOKEN.sub("", value)
        if "{{" in stripped:
            issue(issues, "error", "UNKNOWN_TEMPLATE", "Only SERVICE, ENV and ENV_URLSAFE tokens are supported.", entry, key)
        for match in TOKEN.finditer(value):
            kind, target = match[1], match[2].strip()
            if kind == "SERVICE" and target not in names:
                issue(issues, "error", "UNKNOWN_SERVICE_TOKEN", "SERVICE token names an undeclared component.", entry, key)
            if kind != "SERVICE":
                if target not in declared_env:
                    issue(issues, "error", "UNKNOWN_ENV_TOKEN", "ENV token names an undeclared environment variable.", entry, key)
                if target == key:
                    issue(issues, "error", "SELF_ENV_TOKEN", "Environment variable references itself.", entry, key)
                if TOKEN.search(fixed.get(target, "")):
                    issue(issues, "error", "NESTED_ENV_TOKEN", "ENV expansion is single-pass; reference the service/secret directly instead of another templated value.", entry, key)

    parameter_keys: set[str] = set()
    for parameter in manifest["parameters"]:
        if not isinstance(parameter, dict) or not isinstance(parameter.get("key"), str):
            issue(issues, "error", "PARAMETER_OBJECT", "Parameter must declare a string key.", entry)
            return False
        key = parameter["key"]
        if key in parameter_keys:
            issue(issues, "error", "DUPLICATE_PARAMETER", "Parameter key is duplicated.", entry, key)
        parameter_keys.add(key)
        if key in generated:
            issue(issues, "error", "GENERATED_PARAMETER_OVERWRITTEN", "Native creation always replaces this form input with an auto-generated value. Remove the form parameter or choose required user input instead of generated.", entry, key)
        if key not in configurable:
            issue(issues, "error", "PARAMETER_NOT_INJECTED", "Parameter is not in env_vars.configurable and will not reach the application.", entry, key)
        if parameter.get("type") == "string[]":
            issue(issues, "error", "ARRAY_ENV_NOT_INJECTED", "Native configuration only injects scalar ENV values; use an explicitly formatted string.", entry, key)
        if placeholder(parameter.get("default")):
            issue(issues, "error", "PLACEHOLDER_DEFAULT", "Do not supply placeholder defaults that satisfy the UI's required-field check.", entry, key)
        if parameter.get("type") == "secret" and parameter.get("default") not in (None, "") and not public_sdk_placeholder(key, parameter.get("default")):
            issue(issues, "error", "SECRET_DEFAULT", "Secret parameters must not contain a nonempty default.", entry, key)
        if "default" in parameter and parameter["default"] not in (None, "") and key not in fixed:
            issue(issues, "warning", "UI_ONLY_DEFAULT", "Parameter default is applied by the UI only; mirror operational defaults in env_vars.fixed for API callers.", entry, key)
    for key in set(configurable) - parameter_keys - set(generated):
        issue(issues, "warning", "CONFIGURABLE_WITHOUT_FORM", "Configurable ENV has no initial-deployment form parameter.", entry, key)
    versions = manifest.get("supportedVersions", [])
    if not isinstance(versions, list):
        issue(issues, "error", "VERSIONS_ARRAY", "supportedVersions must be an array.", entry)
        return False
    version_ids = [v.get("version") for v in versions if isinstance(v, dict)]
    if len(set(version_ids)) != len(version_ids):
        issue(issues, "error", "DUPLICATE_VERSION", "Supported version identifiers must be unique.", entry)
    if sum(bool(v.get("isDefault")) for v in versions if isinstance(v, dict)) > 1:
        issue(issues, "error", "MULTIPLE_DEFAULT_VERSIONS", "Only one supported version may be the default.", entry)
    for version in versions:
        if not isinstance(version, dict):
            return False
        for prior in version.get("upgradeFrom", []):
            if prior not in version_ids:
                issue(issues, "error", "UNKNOWN_UPGRADE_SOURCE", "upgradeFrom references an absent supported version.", entry)
        for override in version.get("components", []):
            if not isinstance(override, dict) or override.get("name") not in names:
                issue(issues, "error", "UNKNOWN_VERSION_COMPONENT", "Version override names an undeclared component.", entry)
        if version.get("volumes") == []:
            issue(issues, "error", "EMPTY_VERSION_VOLUMES_IGNORED", "Native resolution falls back to base volumes for an empty version override.", entry)
    return True


def build_cases(manifest: dict, issues: list[dict]) -> list[dict]:
    entry = manifest["code"]
    cases = []
    for override in [None, *manifest.get("supportedVersions", [])]:
        effective = copy.deepcopy(manifest)
        label = "base" if override is None else str(override["version"])
        if override:
            images = {c["name"]: c["image"] for c in override.get("components", [])}
            for component in effective["components"]:
                component["image"] = images.get(component["name"], component["image"])
            if override.get("volumes"):
                effective["volumes"] = copy.deepcopy(override["volumes"])
            override_env = override.get("env_vars", {})
            base_env = effective.setdefault("env_vars", {})
            base_env["fixed"] = {**base_env.get("fixed", {}), **override_env.get("fixed", {})}
            if override_env.get("configurable"):
                base_env["configurable"] = list(override_env["configurable"])
        effective_keys = {v.get("local_path") for v in effective.get("volumes", [])}
        invalid_variant = False
        for key in effective_keys:
            if not isinstance(key, str) or not VOLUME_KEY.fullmatch(key):
                issue(issues, "error", "VERSION_VOLUME_PATH", "Effective version contains an invalid local_path.", entry, label)
                invalid_variant = True
        for component in effective["components"]:
            if any(key not in effective_keys for key in component.get("volumes", [])):
                issue(issues, "error", "VERSION_VOLUME_REFERENCE", "Effective version removes a volume still referenced by a component.", entry, f"{label}.{component['name']}")
                invalid_variant = True
            image = component.get("image", "")
            if not pinned_image(image):
                issue(issues, "error", "UNPINNED_VERSION_IMAGE", "Effective version contains an unpinned image.", entry, f"{label}.{component['name']}")
                invalid_variant = True
        if invalid_variant:
            continue
        env = effective.get("env_vars", {})
        fixed, generated = env.get("fixed", {}), env.get("generated", [])
        allowed = set(env.get("configurable", [])) | set(generated)
        for parameter in effective.get("parameters", []):
            if parameter['key'] not in allowed:
                issue(issues, "error", "VERSION_PARAMETER_NOT_INJECTED", "Effective version's ENV allowlist drops a form parameter.", entry, f"{label}.{parameter['key']}")
        form_values = {}
        for parameter in effective.get("parameters", []):
            key = parameter["key"]
            if "default" in parameter:
                form_values[key] = parameter["default"]
            if parameter.get("required") and form_values.get(key) in (None, ""):
                form_values[key] = synthetic_value(parameter)
        config = {**fixed, **form_values}
        config.update({key: generated_value(key) for key in generated})
        raw_env = dict(fixed)
        for key, value in config.items():
            if key in allowed and isinstance(value, (str, int, float, bool)):
                raw_env[key] = js_string(value)
        for prefix in ("validation", "alternate"):
            deployment = f"{prefix}-{entry}"[:40].rstrip("-")
            names = [c["name"] for c in effective["components"]]
            expected = {}
            failed = False
            for key, value in raw_env.items():
                def replace(match: re.Match) -> str:
                    kind, target = match[1], match[2].strip()
                    if kind == "SERVICE":
                        if target not in names:
                            raise ValueError("unknown service")
                        return deployment if len(names) == 1 else f"{deployment}-{target}"
                    if target not in raw_env:
                        raise ValueError("missing ENV value")
                    result = raw_env[target]
                    return quote(result, safe="~()*!.'-_") if kind == "ENV_URLSAFE" else result
                try:
                    # Preserve native expansion order and one-pass behavior.
                    result = value
                    for kind in ("SERVICE", "ENV_URLSAFE", "ENV"):
                        result = re.sub(r"\{\{" + kind + r":([^{}]+)\}\}", lambda m, k=kind: replace(TOKEN.fullmatch("{{" + k + ":" + m[1] + "}}")), result)
                    if "{{" in result:
                        raise ValueError("unexpanded token")
                    expected[key] = result
                except ValueError:
                    if prefix == "validation":
                        issue(issues, "error", "ENV_SIMULATION", "ENV expansion fails with defaults plus synthetic required inputs. An optional referenced value may be absent.", entry, f"{label}.{key}")
                    failed = True
            if failed:
                continue
            expected.setdefault("TZ", "Europe/Berlin")
            resolved_components = []
            for component in effective["components"]:
                resolved = {key: copy.deepcopy(component[key]) for key in ("name", "type", "image", "ports", "volumes", "command", "args", "resources", "resourceShare", "schedule", "optional") if key in component}
                resolved.setdefault("ports", [])
                resolved["diskClass"] = "database" if component.get("database") or effective.get("type") == "database" else "app"
                resolved_components.append(resolved)
            rec = effective["resources"]["recommended"]
            native_input = {
                "diskLimits": {"appMb": 2048, "databaseMb": 8192},
                "deploymentName": deployment, "namespace": "tenant-catalog-validation",
                "storagePath": f"application/{entry}/{deployment}",
                "components": resolved_components, "volumes": effective["volumes"],
                "replicaCount": 1, "cpuRequest": rec["cpu"], "memoryRequest": rec["memory"],
                "configuration": config, "envVars": {"fixed": fixed},
                "configurableEnvKeys": sorted(allowed), "multihost": None,
                "reuseExistingData": False, "timezone": "Europe/Berlin",
                "nodeName": "validation-node", "storageTier": "local",
                "hostPorts": effective.get("networking", {}).get("host_ports", []),
            }
            if effective.get("firewall"):
                native_input["firewall"] = effective["firewall"]
            cases.append({"id": f"{entry}/{label}/{prefix}", "entry": entry, "input": native_input, "expectedEnv": expected})
    return cases


NATIVE_RUNNER = r'''
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { stripTypeScriptTypes } from 'node:module';
const payload = JSON.parse(fs.readFileSync(0, 'utf8'));
const root = path.resolve(payload.source);
const context = vm.createContext({console: {log(){},warn(){},error(){}}});
const cache = new Map();
const sources = new Set();
const stubs = [];
const stubDefinitions = {
 'backend/src/shared/k8s-patch.ts': {STRATEGIC_MERGE_PATCH: {}},
 'backend/src/shared/scale-deployment.ts': {STORAGE_QUIESCED_ANNOTATION: 'insula.host/storage-quiesced'},
 'backend/src/modules/tenant-placement/pod-placement.ts': {
   resolveAutoPlacement: async (_k8s,_namespace,placement)=>placement,
   tenantPodScheduling: placement=>placement.nodeName ? {nodeSelector:{'kubernetes.io/hostname':placement.nodeName}} : {},
 },
 'backend/src/modules/deployments/workload-snapshot.ts': {
   deploymentKey: ()=>{throw new Error('Status path is outside renderer test scope');},
   podsForApp: ()=>{throw new Error('Status path is outside renderer test scope');},
 },
};
const allowed = new Set([
 'backend/src/modules/deployments/k8s-deployer.ts',
 'backend/src/modules/deployments/password-reset.ts',
 'backend/src/modules/deployments/resource-allocator.ts',
 'backend/src/shared/resource-parser.ts',
 'backend/src/shared/k8s-errors.ts',
 'backend/src/lib/container-termination.ts',
 'backend/src/modules/tenant-disk/pod-bounds.ts',
 'packages/api-contracts/src/tenant-disk.ts',
]);
function resolve(specifier, parent) {
 if(specifier==='@insula/api-contracts') return 'packages/api-contracts/src/tenant-disk.ts';
 if(!specifier.startsWith('.')) throw new Error('Blocked nonlocal renderer dependency: '+specifier);
 return path.relative(root,path.resolve(root,path.dirname(parent),specifier)).replace(/\.js$/,'.ts').split(path.sep).join('/');
}
async function load(id) {
 if(cache.has(id)) return cache.get(id);
 if(Object.hasOwn(stubDefinitions,id)) {
   const exports = stubDefinitions[id];
   const mod = new vm.SyntheticModule(Object.keys(exports),function(){for(const [k,v] of Object.entries(exports))this.setExport(k,v);},{context,identifier:id});
   cache.set(id,mod); stubs.push(id); return mod;
 }
 if(!allowed.has(id)) throw new Error('Unreviewed renderer dependency: '+id);
 const source = fs.readFileSync(path.join(root,id),'utf8');
 const js = stripTypeScriptTypes(source,{mode:'transform',sourceMap:false});
 const mod = new vm.SourceTextModule(js,{context,identifier:id});
 cache.set(id,mod); sources.add(id);
 await mod.link((specifier,referencing)=>load(resolve(specifier,referencing.identifier)));
 return mod;
}
const module = await load('backend/src/modules/deployments/k8s-deployer.ts');
await module.evaluate();
function check(condition,message){if(!condition)throw new Error(message);}
const rows=[];
for(const test of payload.cases){
 const writes=[];
 const recorder=(kind)=>async({body})=>{writes.push({kind,body});return {};};
 const k8s={
   apps:{createNamespacedDeployment:recorder('Deployment'),replaceNamespacedDeployment:recorder('Deployment')},
   core:{createNamespacedService:recorder('Service'),deleteNamespacedService:async()=>{}},
   batch:{createNamespacedCronJob:recorder('CronJob'),replaceNamespacedCronJob:recorder('CronJob'),createNamespacedJob:recorder('Job')},
   networking:{createNamespacedNetworkPolicy:recorder('NetworkPolicy'),replaceNamespacedNetworkPolicy:recorder('NetworkPolicy')},
 };
 try{
   await module.namespace.deployCatalogEntry(k8s,test.input);
   const input=test.input;
   for(const comp of input.components){
     const name=input.components.length===1 ? input.deploymentName : `${input.deploymentName}-${comp.name}`;
     check(name.length<=63,'Rendered Kubernetes name exceeds 63 characters');
     const kind=comp.type==='cronjob'?'CronJob':comp.type==='job'?'Job':'Deployment';
     const objects=writes.filter(w=>w.kind===kind&&w.body.metadata.name===name);
     check(objects.length===1,'Missing or duplicate component workload: '+comp.name);
     const body=objects[0].body;
     const template=kind==='CronJob'?body.spec.jobTemplate.spec.template:body.spec.template;
     const pod=template.spec;
     check(template.metadata.labels.app===input.deploymentName,'Incorrect app label');
     check(template.metadata.labels.component===comp.name,'Incorrect component label');
     check(template.metadata.labels['platform.io/managed']==='true','Missing platform-managed label');
     check(pod.automountServiceAccountToken===false,'Service-account token is mounted');
     check(!(pod.volumes??[]).some(v=>v.hostPath),'Unexpected hostPath volume');
     const container=pod.containers.find(c=>c.name===comp.name);
     check(container?.image===comp.image,'Component image differs from manifest');
     const env=Object.fromEntries((container.env??[]).map(e=>[e.name,e.value]));
     for(const [key,value] of Object.entries(test.expectedEnv))check(env[key]===value,'Environment contract mismatch for '+key);
     check(!Object.values(env).some(v=>String(v).includes('{{')),'Unresolved environment token');
     const expectedVolumes=input.volumes.filter(v=>comp.volumes.includes(v.local_path));
     const mounts=container.volumeMounts??[];
     check(mounts.length===expectedVolumes.length,'Unexpected component volume count');
     for(const v of expectedVolumes){
       const subPath=v.local_path==='.'?input.storagePath:`${input.storagePath}/${v.local_path}`;
       check(mounts.some(m=>m.mountPath===v.container_path&&m.subPath===subPath),'Incorrect component mount mapping');
     }
     if(kind==='Deployment')check(body.spec.strategy.type==='Recreate','Unexpected workload update strategy');
     if(comp.ports.length&&kind==='Deployment'){
       const svc=writes.find(w=>w.kind==='Service'&&w.body.metadata.name===name)?.body;
       check(svc?.spec.type==='ClusterIP','Missing ClusterIP service');
       check(svc.spec.selector.app===input.deploymentName&&svc.spec.selector.component===comp.name,'Service selector does not match pod');
       for(const p of comp.ports)check(svc.spec.ports.some(s=>s.port===p.port&&s.targetPort===p.port&&s.protocol===p.protocol),'Service port mismatch');
     }
   }
   rows.push({id:test.id,entry:test.entry,status:'passed',objects:writes.length});
 }catch(error){rows.push({id:test.id,entry:test.entry,status:'failed',error:String(error?.message??error)});}
}
process.stdout.write(JSON.stringify({status:rows.some(r=>r.status==='failed')?'failed':'passed',cases:rows,sourceFiles:[...sources].sort(),stubbedBoundaries:stubs.sort(),networkAccess:false,applicationCommandsExecuted:false}));
'''


def native_renderer(source: Path | None, cases: list[dict], mode: str, issues: list[dict]) -> dict:
    if mode == "off":
        return {"status": "not_run", "reason": "Explicitly disabled", "cases": []}
    if not cases:
        return {"status": "not_run", "reason": "No structurally valid cases available", "cases": []}
    node = os.environ.get("CODEX_PRIMARY_RUNTIME_NODE") or shutil.which("node")
    if not source or not (source / "backend/src/modules/deployments/k8s-deployer.ts").is_file() or not node:
        issue(issues, "error" if mode == "required" else "warning", "NATIVE_RENDERER_UNAVAILABLE", "Native renderer requires an external Insula checkout and Node.js with stripTypeScriptTypes/VM modules.")
        return {"status": "not_run", "reason": "External source or compatible Node runtime absent", "cases": []}
    try:
        result = subprocess.run(
            [node, "--experimental-vm-modules", "--disable-warning=ExperimentalWarning", "--input-type=module", "--eval", NATIVE_RUNNER],
            input=json.dumps({"source": str(source), "cases": cases}), capture_output=True, text=True, timeout=45,
        )
        if result.returncode:
            # Do not echo arbitrary stderr from external source; it may print ENV.
            issue(issues, "error", "NATIVE_RUNNER_ERROR", f"Isolated native renderer did not complete (exit {result.returncode}); source/runtime compatibility must be reviewed.")
            return {"status": "failed", "reason": "Runner process failed", "cases": []}
        report = json.loads(result.stdout)
        for row in report.get("cases", []):
            if row["status"] != "passed":
                issue(issues, "error", "NATIVE_RENDERER_CONTRACT", row.get("error", "Native renderer check failed"), row["entry"], row["id"])
        report["sourceCommit"] = git_commit(source)
        report["rendererSha256"] = sha256(source / "backend/src/modules/deployments/k8s-deployer.ts")
        return report
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        issue(issues, "error", "NATIVE_RUNNER_ERROR", f"Native renderer unavailable or interrupted ({type(error).__name__}).")
        return {"status": "failed", "cases": []}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--schema", type=Path, help="External upstream manifest.schema.json; never downloaded automatically")
    parser.add_argument("--require-schema", action="store_true", help="Fail if original JSON Schema validation cannot run")
    parser.add_argument("--platform-source", type=Path, help="External checkout of insulahq/insula")
    parser.add_argument("--native-renderer", choices=("auto", "required", "off"), default="auto")
    parser.add_argument("--report", nargs="?", const="-", metavar="JSON_PATH", help="Write JSON report; '-' or no value means stdout")
    parser.add_argument("--strict-warnings", action="store_true")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    issues: list[dict] = []
    if not root.is_dir():
        parser.error("Catalog root does not exist")
    schema_path = args.schema
    upstream = discover_checkout(root, "insula-community-upstream")
    if schema_path is None and upstream:
        schema_path = upstream / "schema/manifest.schema.json"
    schema_report: dict = {"status": "not_run", "referenceCommit": REFERENCE_CATALOG_COMMIT}
    validator = None
    if schema_path and schema_path.is_file():
        try:
            from jsonschema import Draft7Validator, FormatChecker
            schema = read_json(schema_path)
            Draft7Validator.check_schema(schema)
            validator = Draft7Validator(schema, format_checker=FormatChecker())
            schema_report.update(status="loaded", path=str(schema_path.resolve()), sha256=sha256(schema_path))
        except Exception as error:
            issue(issues, "error" if args.require_schema or args.schema else "warning", "SCHEMA_UNAVAILABLE", f"Cannot load external JSON Schema ({type(error).__name__}).")
    else:
        issue(issues, "error" if args.require_schema or args.schema else "warning", "SCHEMA_UNAVAILABLE", "Original schema was not supplied; native checks alone do not prove schema compatibility.")
    source = args.platform_source or discover_checkout(root, "insula-platform-upstream")
    source = source.resolve() if source else None
    source_commit = git_commit(source) if source else None
    if source_commit and source_commit != REFERENCE_PLATFORM_COMMIT:
        issue(issues, "warning", "UPSTREAM_VERSION_CHANGED", "The external Insula checkout differs from the documented reference; re-review native assumptions.")

    files = sorted(root.glob("*/manifest.json"))
    discovered = {p.parent.name: p for p in files}
    index_mode = "catalog.json"
    indexed: list[str] = []
    available: list[str] = []

    def load_index(filename: str) -> list[str]:
        try:
            index = read_json(root / filename)
            if not isinstance(index, dict) or not isinstance(index.get("version"), str) or not index.get("version") or not isinstance(index.get("name"), str) or not index.get("name") or not string_list(index.get("entries")):
                raise ValueError("Index requires nonempty name/version and a string entries array")
            values = index["entries"]
            if len(set(values)) != len(values):
                issue(issues, "error", "DUPLICATE_INDEX_ENTRY", "Index contains duplicate entries.", path=filename)
            for entry in values:
                if not SLUG.fullmatch(entry) or not 2 <= len(entry) <= 50:
                    issue(issues, "error", "INDEX_ENTRY_SLUG", "Index entry must be a native code slug, not a path or URL.", entry, filename)
                if entry not in discovered:
                    issue(issues, "error", "INDEX_MANIFEST_MISSING", "Indexed entry has no manifest.json.", entry, filename)
            return values
        except (OSError, ValueError, TypeError) as error:
            issue(issues, "error", "INDEX_INVALID", f"Cannot validate index ({type(error).__name__}).", path=filename)
            return []

    if (root / "catalog.json").exists():
        indexed = load_index("catalog.json")
        if not indexed:
            issue(issues, "info", "APPROVAL_INDEX_EMPTY", "The published catalog is intentionally empty: no app is released for native import.")
        for entry in discovered.keys() - set(indexed):
            issue(issues, "info", "MANIFEST_NOT_PUBLISHED", "Template is validated but omitted from the published catalog.json and will not be imported.", entry)
    else:
        index_mode = "discovery_without_index"
        issue(issues, "info", "INDEX_PENDING", "catalog.json absent: validating all immediate app directories; this is not yet a complete import index.")
    if (root / "catalog-available.json").exists():
        available = load_index("catalog-available.json")
        if (root / "catalog.json").exists():
            index_mode = "prepared-default-index"
        for entry in discovered.keys() - set(available):
            issue(issues, "error", "AVAILABLE_INDEX_MISSING_TEMPLATE", "Native template exists but is absent from catalog-available.json.", entry)
        for entry in set(indexed) - set(available):
            issue(issues, "error", "APPROVED_ENTRY_NOT_AVAILABLE", "Published entry is not in the available-template inventory.", entry)
    else:
        available = sorted(discovered)
    if not discovered:
        issue(issues, "error", "EMPTY_CATALOG", "No native manifest templates found.")
    for path in root.rglob("*"):
        if ".git" not in path.relative_to(root).parts and path.is_symlink():
            issue(issues, "error", "ARCHIVE_SYMLINK", "Insula refuses archive links; ship plain files only.", path=path.relative_to(root).as_posix())

    entries, cases = [], []
    for entry, path in discovered.items():
        before = len(issues)
        valid_shape = False
        try:
            manifest = read_json(path)
            valid_shape = validate_manifest(manifest, path.parent, issues, validator)
            if valid_shape and not any(i["severity"] == "error" for i in issues[before:]):
                cases.extend(build_cases(manifest, issues))
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as error:
            issue(issues, "error", "MANIFEST_INVALID", f"Cannot finish manifest validation ({type(error).__name__}); inspect the named JSON file.", entry)
        entries.append({"code": entry, "path": path.relative_to(root).as_posix(), "indexed": entry in indexed, "available": entry in available, "staticStatus": "failed" if any(i["severity"] == "error" for i in issues[before:]) else "passed"})
    native = native_renderer(source, cases, args.native_renderer, issues)
    errors = sum(i["severity"] == "error" for i in issues)
    warnings = sum(i["severity"] == "warning" for i in issues)
    if validator:
        schema_report["status"] = "failed" if any(i["code"] == "JSON_SCHEMA" for i in issues) else "passed"
    report = {
        "validatorVersion": "1.1.0", "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "root": str(root), "status": "failed" if errors or (args.strict_warnings and warnings) else "passed",
        "validationLevel": "static-and-mocked-native-renderer" if native.get("status") == "passed" else "static-only",
        "indexMode": index_mode, "counts": {"manifests": len(entries), "indexed": len(indexed), "available": len(available), "errors": errors, "warnings": warnings, "nativeCases": len(native.get("cases", []))},
        "schema": schema_report,
        "platform": {"referenceCommit": REFERENCE_PLATFORM_COMMIT, "observedCommit": source_commit},
        "nativeRenderer": native, "entries": entries, "issues": issues,
        "approvalSemantics": "New native imports are enabled by default; metadata and manifest fields do not provide an admin-only staging gate.",
        "notChecked": NOT_CHECKED,
    }
    if args.report:
        text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.report == "-":
            sys.stdout.write(text)
        else:
            Path(args.report).write_text(text, encoding="utf-8")
    else:
        print(f"{report['status'].upper()}: {len(entries)} manifests; {errors} errors; {warnings} warnings; {len(native.get('cases', []))} mocked native-renderer cases.")
        for item in issues:
            print(f"{item['severity'].upper()} {item['code']} {item.get('entry') or '-'} {item['path']}: {item['message']}")
        print("No application startup, deployment, license or MCP functionality has been verified.")
    return 1 if report["status"] == "failed" else 0


if __name__ == "__main__":
    raise SystemExit(main())
