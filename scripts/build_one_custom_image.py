#!/usr/bin/env python3
"""Build a single declared KIUnit custom image, publish it and record its digest."""
import json, os, re, shutil, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
def run(*args, **kw):
    return subprocess.run(args, check=True, **kw)

def main():
    slug = sys.argv[1]
    spec = json.loads((ROOT / "image-builds/build-spec.json").read_text())
    matches = [item for item in spec["images"] if item["slug"] == slug]
    if len(matches) != 1:
        raise SystemExit("Unknown or duplicate build slug")
    item = matches[0]
    registry = os.environ["REGISTRY_PREFIX"].lower()
    tag = os.environ["RELEASE_TAG"]
    if not re.fullmatch(r"ghcr\.io/[a-z0-9-]+", registry) or not re.fullmatch(r"[a-zA-Z0-9_.-]+", tag):
        raise SystemExit("Invalid registry or release tag")
    with TemporaryDirectory(prefix="kiunit-image-") as work:
        work = Path(work)
        strategy = item["strategy"]
        if strategy == "local-dockerfile":
            context = ROOT / item["context"]
            revision = run("git", "-C", str(ROOT), "rev-parse", "HEAD", capture_output=True, text=True).stdout.strip()
            source = item["source"]
            dockerfile = context / "Dockerfile"
        else:
            context = work / "source"
            source = item["repo"]
            run("git", "clone", "--no-checkout", "--filter=blob:none", source, str(context))
            revision = run("git", "-C", str(context), "rev-parse", "origin/" + item["ref"], capture_output=True, text=True).stdout.strip()
            if not re.fullmatch(r"[0-9a-f]{40}", revision):
                raise SystemExit("No upstream commit")
            run("git", "-C", str(context), "checkout", "--detach", revision)
            if item.get("recurse_submodules"):
                run("git", "-C", str(context), "submodule", "update", "--init", "--recursive")
            if strategy == "overlay-dockerfile":
                overlay = ROOT / item["overlay"]
                dockerfile = context / "Dockerfile.kiunit"
                shutil.copyfile(overlay / "Dockerfile", dockerfile)
                extra = context / ".kiunit"
                extra.mkdir(exist_ok=True)
                for f in overlay.iterdir():
                    if f.is_file() and f.name != "Dockerfile":
                        shutil.copyfile(f, extra / f.name)
            elif strategy == "upstream-root-dockerfile":
                dockerfile = context / "Dockerfile"
            else:
                raise SystemExit("Unknown build strategy")
        if not dockerfile.is_file():
            raise SystemExit("Dockerfile missing")
        image = registry + "/" + item["image_name"]
        ref = image + ":" + tag
        metadata = work / "build-metadata.json"
        args = ["docker", "buildx", "build", "--platform", "linux/amd64", "--file", str(dockerfile),
                "--metadata-file", str(metadata), "--provenance=true", "--sbom=true",
                "--label", "org.opencontainers.image.source=" + source,
                "--label", "org.opencontainers.image.revision=" + revision,
                "--label", "io.kiunit.catalog=https://github.com/" + os.environ["GITHUB_REPOSITORY"],
                "--tag", ref, "--push"]
        if slug == "kiunit-erp-handwerk":
            args += ["--build-arg", "GIT_COMMIT=" + revision]
        if slug == "kiunit-ark-core":
            args += ["--build-arg", "GIT_SHA=" + revision]
        run(*args, str(context))
        digest = json.loads(metadata.read_text())["containerimage.digest"]
        if not re.fullmatch(r"sha256:[0-9a-f]{64}", digest):
            raise SystemExit("Invalid image digest")
        immutable = image + "@" + digest
        run("docker", "buildx", "imagetools", "inspect", immutable)
        record = {"slug": slug, "source": source, "commit": revision, "immutable_ref": immutable,
                  "build_catalog_commit": os.environ["GITHUB_SHA"], "platform": "linux/amd64"}
        out = ROOT / "build-output"
        out.mkdir(exist_ok=True)
        (out / (slug + ".json")).write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps(record, indent=2))
if __name__ == "__main__":
    main()
