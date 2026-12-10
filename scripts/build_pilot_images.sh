#!/bin/sh
set -eu
if [ "$#" -ne 2 ]; then echo "Usage: $0 <registry>/<owner> <image-name: openheatloss|erp-handwerk|ark-core>"; exit 2; fi
registry=$1; app=$2
case "$app" in
 openheatloss) repo=https://github.com/OpenHeatLoss/OpenHeatLoss.git; image=openheatloss;;
 erp-handwerk) repo=https://github.com/Winfo2024Kuhn/ERP-System-fuer-Handwerksbetriebe.git; image=erp-handwerk;;
 ark-core) repo=https://github.com/EdwardSoaresJr/ark-core.git; image=ark-core;;
 *) echo "No verified root Dockerfile recipe for $app" >&2; exit 2;;
esac
command -v docker >/dev/null || { echo 'Docker fehlt' >&2; exit 1; }
command -v git >/dev/null || { echo 'Git fehlt' >&2; exit 1; }
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
# A source commit lock is REQUIRED for final release; this script builds a pilot image.
git clone --depth 1 "$repo" "$tmp/source"
( cd "$tmp/source" && git rev-parse HEAD )
[ -f "$tmp/source/Dockerfile" ] || { echo 'No root Dockerfile' >&2; exit 1; }
docker build -t "$registry/kiunit-$image:pilot" "$tmp/source"
docker push "$registry/kiunit-$image:pilot"
echo "Image built. Pin by immutable digest, replace BUILD_REQUIRED, then test on Insula."
