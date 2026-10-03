#!/usr/bin/env bash
# Build an OpenctlOS image from a committed definition.
#
#   build/scripts/build-image.sh core [--arch x86_64|arm64] [--tag <tag>]
#
# Called by `./dev image <edition>`. Every input is pinned in the image definition; this
# script only supplies the build record (version, commit, date) and runs the container build.
#
# Rules this script enforces (docs/BUILDING.md):
#   - the definition must exist in build/images/<edition>/
#   - the build record is written into the image, so a machine can say where it came from
#   - a build from a dirty working tree is labelled dirty, never silently passed off as clean
set -euo pipefail

EDITION="${1:-}"
shift || true
ARCH="$(uname -m)"
TAG=""

while [ $# -gt 0 ]; do
    case "$1" in
        --arch) ARCH="$2"; shift 2 ;;
        --tag)  TAG="$2";  shift 2 ;;
        *) echo "unknown argument: $1" >&2; exit 1 ;;
    esac
done

case "$EDITION" in
    core) ;;
    user|server)
        echo "image $EDITION: not implemented yet" >&2
        echo "implemented by: BUILD-003" >&2
        exit 2 ;;
    *) echo "usage: build-image.sh core [--arch x86_64|arm64] [--tag <tag>]" >&2; exit 1 ;;
esac

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DEFINITION="$ROOT/build/images/$EDITION"
# The build context is the repository root: components keep their own sources.
CONTEXT="$ROOT"
[ -f "$DEFINITION/Containerfile" ] || { echo "no definition at $DEFINITION/Containerfile" >&2; exit 1; }

command -v podman >/dev/null 2>&1 || { echo "podman is required (see ./dev setup)" >&2; exit 1; }

VERSION="$(sed -n 's/^version: *//p' "$ROOT/build/images/$EDITION/version" 2>/dev/null || true)"
VERSION="${VERSION:-0.1.0-dev}"
# Source commit: from git when we are in a work tree, otherwise from the marker that
# `lab.py sync` writes. A build that cannot name its source says so, and never guesses.
if git -C "$ROOT" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    COMMIT="$(git -C "$ROOT" rev-parse --short HEAD)"
    if ! git -C "$ROOT" diff --quiet || ! git -C "$ROOT" diff --cached --quiet; then
        COMMIT="${COMMIT}-dirty"
    fi
elif [ -r "$ROOT/.openctl-source-commit" ]; then
    COMMIT="$(cat "$ROOT/.openctl-source-commit")"
else
    COMMIT="unknown"
fi
BUILD_DATE="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
TAG="${TAG:-openctlos/$EDITION:$VERSION}"

echo "building $TAG"
echo "  definition   build/images/$EDITION/Containerfile"
echo "  architecture $ARCH"
echo "  commit       $COMMIT"

podman build \
    --file "$DEFINITION/Containerfile" \
    --platform "linux/${ARCH/x86_64/amd64}" \
    --build-arg "OPENCTL_VERSION=$VERSION" \
    --build-arg "OPENCTL_EDITION=$EDITION" \
    --build-arg "OPENCTL_ARCH=$ARCH" \
    --build-arg "OPENCTL_COMMIT=$COMMIT" \
    --build-arg "OPENCTL_BUILD_DATE=$BUILD_DATE" \
    --build-arg "OPENCTL_SIGNING=development" \
    --tag "$TAG" \
    "$CONTEXT"

DIGEST="$(podman image inspect "$TAG" --format '{{.Digest}}')"
echo
echo "built $TAG"
echo "  image digest $DIGEST"
echo "  signing      development (this image is not trusted for production)"
