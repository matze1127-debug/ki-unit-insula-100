#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SPEC="$ROOT/image-builds/build-spec.json"
OUT="${OUT_DIR:-$ROOT/build-output}"
REGISTRY="${REGISTRY_PREFIX:-}"
PLATFORMS="${PLATFORMS:-linux/amd64}"
RELEASE_TAG="${RELEASE_TAG:-2026.12.10}"

: "${REGISTRY:?Set REGISTRY_PREFIX, for example ghcr.io/my-org}"
command -v docker >/dev/null || { echo "docker missing" >&2; exit 1; }
command -v git >/dev/null || { echo "git missing" >&2; exit 1; }
command -v python3 >/dev/null || { echo "python3 missing" >&2; exit 1; }
docker buildx version >/dev/null

rm -rf "$OUT"
mkdir -p "$OUT/sources"
LOCK="$OUT/image-lock.json"
printf '{"version":1,"images":[]}\n' > "$LOCK"

add_lock() {
  local slug="$1" repo="$2" commit="$3" immutable="$4"
  python3 - "$LOCK" "$slug" "$repo" "$commit" "$immutable" <<'PY'
import json, sys
p, slug, repo, commit, immutable = sys.argv[1:]
d=json.load(open(p))
d["images"].append({"slug":slug,"source":repo,"commit":commit,"immutable_ref":immutable})
open(p,"w").write(json.dumps(d,indent=2)+"\n")
PY
}

digest_for() {
  local ref="$1"
  docker buildx imagetools inspect "$ref" --format '{{json .Manifest.Digest}}' | tr -d '"'
}

build_and_push() {
  local slug="$1" image_name="$2" context="$3" source="$4" commit="$5"
  local tag="$REGISTRY/$image_name:$RELEASE_TAG"
  echo "::group::Build $slug"
  docker buildx build \
    --platform "$PLATFORMS" \
    --provenance=true \
    --sbom=true \
    --label "org.opencontainers.image.source=$source" \
    --label "org.opencontainers.image.revision=$commit" \
    --tag "$tag" \
    --push "$context"
  local digest
  digest="$(digest_for "$tag")"
  [[ "$digest" =~ ^sha256:[0-9a-f]{64}$ ]] || { echo "No immutable digest for $tag" >&2; exit 1; }
  add_lock "$slug" "$source" "$commit" "$REGISTRY/$image_name@$digest"
  echo "$slug => $REGISTRY/$image_name@$digest"
  echo "::endgroup::"
}

# Bonsai BIM: local wrapper over the same pinned Blender image already used in the original catalog.
build_and_push \
  "kiunit-bonsai-bim" "kiunit-bonsai-bim" "$ROOT/image-builds/bonsai-bim" \
  "https://extensions.blender.org/add-ons/bonsai/" "bonsai-0.9.0-post1"

clone_source() {
  local slug="$1" repo="$2" ref="$3" recurse="${4:-false}"
  local dest="$OUT/sources/$slug"
  if [[ "$recurse" == "true" ]]; then
    git clone --filter=blob:none --recurse-submodules "$repo" "$dest"
  else
    git clone --filter=blob:none "$repo" "$dest"
  fi
  git -C "$dest" checkout "$ref"
  if [[ "$recurse" == "true" ]]; then git -C "$dest" submodule update --init --recursive; fi
  git -C "$dest" rev-parse HEAD
}

# OpenHeatLoss: upstream root Dockerfile.
s="$OUT/sources/kiunit-openheatloss"
commit="$(clone_source kiunit-openheatloss https://github.com/OpenHeatLoss/OpenHeatLoss.git main)"
build_and_push "kiunit-openheatloss" "kiunit-openheatloss" "$s" \
  "https://github.com/OpenHeatLoss/OpenHeatLoss" "$commit"

# ERP-Handwerk: upstream root Dockerfile.
s="$OUT/sources/kiunit-erp-handwerk"
commit="$(clone_source kiunit-erp-handwerk https://github.com/Winfo2024Kuhn/ERP-System-fuer-Handwerksbetriebe.git main)"
build_and_push "kiunit-erp-handwerk" "kiunit-erp-handwerk" "$s" \
  "https://github.com/Winfo2024Kuhn/ERP-System-fuer-Handwerksbetriebe" "$commit"

# OpenGewerk: clone submodules and use root Dockerfile.
s="$OUT/sources/kiunit-opengewerk"
commit="$(clone_source kiunit-opengewerk https://github.com/opengewerk/opengewerk.git main true)"
build_and_push "kiunit-opengewerk" "kiunit-opengewerk" "$s" \
  "https://github.com/opengewerk/opengewerk" "$commit"

# Carstio: overlay a single-container Caddy + PHP-FPM production runtime.
s="$OUT/sources/kiunit-carstio"
commit="$(clone_source kiunit-carstio https://github.com/carstio/carstio.git main)"
mkdir -p "$s/.kiunit"
cp "$ROOT/image-builds/carstio/Caddyfile" "$s/.kiunit/Caddyfile"
cp "$ROOT/image-builds/carstio/supervisord.conf" "$s/.kiunit/supervisord.conf"
cp "$ROOT/image-builds/carstio/entrypoint.sh" "$s/.kiunit/entrypoint.sh"
cp "$ROOT/image-builds/carstio/Dockerfile" "$s/Dockerfile.kiunit"
tag="$REGISTRY/kiunit-carstio-web:$RELEASE_TAG"
docker buildx build --platform "$PLATFORMS" --provenance=true --sbom=true \
  --label "org.opencontainers.image.source=https://github.com/carstio/carstio" \
  --label "org.opencontainers.image.revision=$commit" \
  -f "$s/Dockerfile.kiunit" -t "$tag" --push "$s"
digest="$(digest_for "$tag")"
[[ "$digest" =~ ^sha256:[0-9a-f]{64}$ ]] || exit 1
add_lock "kiunit-carstio" "https://github.com/carstio/carstio" "$commit" "$REGISTRY/kiunit-carstio-web@$digest"

# Openfront Dealership: build source with Node 22, migrate at start.
s="$OUT/sources/kiunit-openfront-dealership"
commit="$(clone_source kiunit-openfront-dealership https://github.com/openshiporg/openfront-dealership.git main)"
cp "$ROOT/image-builds/openfront-dealership/Dockerfile" "$s/Dockerfile.kiunit"
tag="$REGISTRY/kiunit-openfront-dealership:$RELEASE_TAG"
docker buildx build --platform "$PLATFORMS" --provenance=true --sbom=true \
  --label "org.opencontainers.image.source=https://github.com/openshiporg/openfront-dealership" \
  --label "org.opencontainers.image.revision=$commit" \
  -f "$s/Dockerfile.kiunit" -t "$tag" --push "$s"
digest="$(digest_for "$tag")"
[[ "$digest" =~ ^sha256:[0-9a-f]{64}$ ]] || exit 1
add_lock "kiunit-openfront-dealership" "https://github.com/openshiporg/openfront-dealership" "$commit" "$REGISTRY/kiunit-openfront-dealership@$digest"

# ARK Core: upstream root Dockerfile.
s="$OUT/sources/kiunit-ark-core"
commit="$(clone_source kiunit-ark-core https://github.com/EdwardSoaresJr/ark-core.git main)"
build_and_push "kiunit-ark-core" "kiunit-ark-core" "$s" \
  "https://github.com/EdwardSoaresJr/ark-core" "$commit"

python3 "$ROOT/scripts/patch_custom_image_digests.py" "$ROOT" --lock "$LOCK"
python3 "$ROOT/scripts/validate_release_candidate.py" "$ROOT" --release

echo "Seven custom images built and manifests pinned. Lock file: $LOCK"
