#!/usr/bin/env bash
# Tests for `octl system info` (OCTL-001).
#
# Run: bash core/cli/tests/test_system_info.sh
# No image required: the build record path is overridden, which is why octl reads it from a
# variable rather than a fixed path.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OCTL="$HERE/../src/octl"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

cat > "$WORK/build-record" <<'RECORD'
version=0.1.0-dev
edition=core
architecture=x86_64
base_image=quay.io/fedora/fedora-bootc
base_digest=sha256:b81bc4c7793ad4ea4c2999dcab93eab44287b13cf0b2304cb1bb510f734fb277
source_commit=abc1234
build_date=2026-09-12T00:00:00Z
signing=development
RECORD

export OPENCTL_BUILD_RECORD="$WORK/build-record"
failures=0

check() {
    local name="$1" expected="$2" actual="$3"
    if [[ "$actual" == *"$expected"* ]]; then
        echo "  ok    $name"
    else
        echo "  FAIL  $name: expected to contain '$expected'"
        echo "        got: $actual"
        failures=$((failures + 1))
    fi
}

echo "octl system info"
out="$("$OCTL" system info)"
check "reports edition and version" "OpenctlOS core 0.1.0-dev" "$out"
check "reports the base image"      "quay.io/fedora/fedora-bootc" "$out"
check "warns about development signing" "not trusted for production" "$out"

echo "octl system info --json"
json="$("$OCTL" system info --json)"
check "json carries the contract field names" '"imageDigest"' "$json"
check "json carries the edition"              '"edition": "core"' "$json"
check "json carries the source commit"        '"sourceCommit": "abc1234"' "$json"
# The deployed digest is not the base digest. Reporting the base digest here would be a wrong
# value presented as a current one, which the shell and CLI rules both forbid.
check "unknown deployed digest is not faked" '"imageDigest": "unknown"' "$json"
python_bin=""
for candidate in python3 python py; do
    if "$candidate" -c "import sys" >/dev/null 2>&1; then python_bin="$candidate"; break; fi
done
if [ -n "$python_bin" ]; then
    if "$python_bin" -c "import json,sys; json.load(sys.stdin)" <<< "$json" >/dev/null 2>&1; then
        echo "  ok    json parses"
    else
        echo "  FAIL  json does not parse"; failures=$((failures + 1))
    fi
else
    echo "  skip  json parse check (no working python)"
fi

echo "unimplemented commands"
set +e
"$OCTL" system update >/dev/null 2>"$WORK/err"; code=$?
set -e
check "exit code is non-zero" "2" "$code"
check "names the implementing task" "UPDATE-001" "$(cat "$WORK/err")"

echo "bootc present but failing"
# Regression: on the first booted OpenctlOS system, `bootc status` refused an unprivileged
# caller and `set -euo pipefail` turned that into octl exiting 1 with no output at all.
mkdir -p "$WORK/bin"
printf '%s
' '#!/bin/sh' 'exit 1' > "$WORK/bin/bootc"
chmod +x "$WORK/bin/bootc"
set +e
out="$(PATH="$WORK/bin:$PATH" "$OCTL" system info)"; code=$?
set -e
check "still exits zero"             "0"               "$code"
check "still reports the edition"    "OpenctlOS core"  "$out"
check "digest falls back to unknown" "unknown"         "$out"

echo "missing build record"
export OPENCTL_BUILD_RECORD="$WORK/does-not-exist"
out="$("$OCTL" system info)"
check "degrades to unknown rather than lying" "unknown" "$out"

echo
if [ "$failures" -eq 0 ]; then
    echo "all checks passed"
else
    echo "$failures check(s) failed"
    exit 1
fi
