#!/usr/bin/env bash
# Build an OpenctlOS image from a committed definition.
#
#   build/scripts/build-image.sh core [--arch x86_64|arm64] [--tag <tag>] [--verify-reproducible]
#
# Called by `./dev image <edition>`. Every input is pinned in the image definition; this
# script only supplies the build record (version, commit, date) and runs the container build.
#
# Rules this script enforces (docs/BUILDING.md):
#   - the definition must exist in build/images/<edition>/
#   - the build record is written into the image, so a machine can say where it came from
#   - a build from a dirty working tree is labelled dirty, never silently passed off as clean
#   - two builds of one commit produce one digest (BUILD-002): nothing in the build may
#     depend on the wall clock, the host's umask or the checkout's file times
set -euo pipefail

EDITION="${1:-}"
shift || true
ARCH="$(uname -m)"
TAG=""
VERIFY=0

while [ $# -gt 0 ]; do
    case "$1" in
        --arch) ARCH="$2"; shift 2 ;;
        --tag)  TAG="$2";  shift 2 ;;
        --verify-reproducible) VERIFY=1; shift ;;
        *) echo "unknown argument: $1" >&2; exit 1 ;;
    esac
done

case "$EDITION" in
    core) ;;
    user|server)
        echo "image $EDITION: not implemented yet" >&2
        echo "implemented by: BUILD-003" >&2
        exit 2 ;;
    *) echo "usage: build-image.sh core [--arch x86_64|arm64] [--tag <tag>] [--verify-reproducible]" >&2; exit 1 ;;
esac

# One architecture has one name in the build record. `uname -m` says aarch64 where the
# project says arm64, and that difference alone would give the same build two digests.
case "$ARCH" in
    x86_64|amd64)  ARCH=x86_64; PLATFORM=linux/amd64 ;;
    arm64|aarch64) ARCH=arm64;  PLATFORM=linux/arm64 ;;
    *) echo "unsupported architecture: $ARCH (x86_64 or arm64)" >&2; exit 1 ;;
esac

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
DEFINITION="$ROOT/build/images/$EDITION"
# The build context is the repository root: components keep their own sources.
CONTEXT="$ROOT"
[ -f "$DEFINITION/Containerfile" ] || { echo "no definition at $DEFINITION/Containerfile" >&2; exit 1; }

command -v podman >/dev/null 2>&1 || { echo "podman is required (see ./dev setup)" >&2; exit 1; }

VERSION="$(sed -n 's/^version: *//p' "$ROOT/build/images/$EDITION/version" 2>/dev/null || true)"
VERSION="${VERSION:-0.1.0-dev}"
# Source commit and source date: from git when we are in a work tree, otherwise from the
# markers that `lab.py sync` writes. A build that cannot name its source says so, and never
# guesses. The commit is recorded in full: an abbreviated hash changes length with the
# repository it was computed in, and a different string is a different digest.
SOURCE_DATE_EPOCH=""
if git -C "$ROOT" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    COMMIT="$(git -C "$ROOT" rev-parse HEAD)"
    SOURCE_DATE_EPOCH="$(git -C "$ROOT" log -1 --format=%ct HEAD)"
    if ! git -C "$ROOT" diff --quiet || ! git -C "$ROOT" diff --cached --quiet; then
        COMMIT="${COMMIT}-dirty"
    fi
elif [ -r "$ROOT/.openctl-source-commit" ]; then
    COMMIT="$(cat "$ROOT/.openctl-source-commit")"
    [ -r "$ROOT/.openctl-source-epoch" ] && SOURCE_DATE_EPOCH="$(cat "$ROOT/.openctl-source-epoch")"
else
    COMMIT="unknown"
fi

# The build date is the commit date, not the time of the build: the image says when its
# source was written, and the same source always gives the same answer. --timestamp applies
# the same instant to the image's creation time, its history and every file in the layers
# this build writes, which is what makes the digest independent of the clock and the checkout.
TIMESTAMP_ARGS=()
if [ -n "$SOURCE_DATE_EPOCH" ]; then
    BUILD_DATE="$(date -u -d "@$SOURCE_DATE_EPOCH" +%Y-%m-%dT%H:%M:%SZ)"
    TIMESTAMP_ARGS=(--timestamp "$SOURCE_DATE_EPOCH")
else
    BUILD_DATE="unknown"
    echo "warning: no source date (not a git work tree and no .openctl-source-epoch);" >&2
    echo "         this build is not reproducible" >&2
fi

# The builder is an input too: buildah's version is written into the image as a label, and
# history and layer encoding follow it. Builds only match on the same builder version.
BUILDER="podman $(podman version --format '{{.Client.Version}}' 2>/dev/null || echo unknown)"
TAG="${TAG:-openctlos/$EDITION:$VERSION}"

echo "building $TAG"
echo "  definition   build/images/$EDITION/Containerfile"
echo "  architecture $ARCH"
echo "  commit       $COMMIT"
echo "  source date  $BUILD_DATE"
echo "  builder      $BUILDER"

# build_into <tag>
#
# Always from nothing. A cached layer keeps the history time of the build that first wrote
# it, so a cached rebuild of one commit gets a different digest than a fresh one; measured on
# podman 4.9.3 during BUILD-002. The layers this definition adds are small and the base is
# not re-pulled, so the cache saves little and costs the guarantee.
build_into() {
    local into="$1"
    podman build \
        --no-cache \
        --file "$DEFINITION/Containerfile" \
        --platform "$PLATFORM" \
        ${TIMESTAMP_ARGS[@]+"${TIMESTAMP_ARGS[@]}"} \
        --build-arg "OPENCTL_VERSION=$VERSION" \
        --build-arg "OPENCTL_EDITION=$EDITION" \
        --build-arg "OPENCTL_ARCH=$ARCH" \
        --build-arg "OPENCTL_COMMIT=$COMMIT" \
        --build-arg "OPENCTL_BUILD_DATE=$BUILD_DATE" \
        --build-arg "OPENCTL_BUILDER=$BUILDER" \
        --build-arg "OPENCTL_SIGNING=development" \
        --tag "$into" \
        "$CONTEXT"
}

if [ "$VERIFY" -eq 1 ]; then
    [ -n "$SOURCE_DATE_EPOCH" ] || { echo "cannot verify a build with no source date" >&2; exit 1; }
    build_into "$TAG"
    build_into "$TAG-verify"
    DIGEST="$(podman image inspect "$TAG" --format '{{.Digest}}')"
    SECOND="$(podman image inspect "$TAG-verify" --format '{{.Digest}}')"
    podman rmi "$TAG-verify" >/dev/null
    echo
    if [ "$DIGEST" != "$SECOND" ]; then
        echo "NOT REPRODUCIBLE: two builds of $COMMIT differ" >&2
        echo "  first  $DIGEST" >&2
        echo "  second $SECOND" >&2
        exit 1
    fi
    echo "reproducible: two builds from nothing produced $DIGEST"
else
    build_into "$TAG"
    DIGEST="$(podman image inspect "$TAG" --format '{{.Digest}}')"
    echo
fi

echo "built $TAG"
echo "  image digest $DIGEST"
echo "  signing      development (this image is not trusted for production)"
