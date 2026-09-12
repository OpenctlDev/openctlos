#!/usr/bin/env bash
# Boot test for OpenctlOS Core (CORE-001).
#
#   bash tests/boot/test_core_boot.sh [vmid]
#
# Boots the disposable test VM from the built Core disk image and asserts that the system
# comes up and can say what it is. It drives the lab through
# infrastructure/proxmox/scripts/lab.py, so it needs the lab credentials in .env.
#
# This is a system-tier test: it needs real hardware in the lab, and it is not part of the
# per-change CI run. See docs/TESTING.md.
set -euo pipefail

VMID="${1:-102}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
LAB="$ROOT/infrastructure/proxmox/scripts/lab.py"
PYTHON="${PYTHON:-python}"
failures=0

check() {
    local name="$1" expected="$2" actual="$3"
    if [[ "$actual" == *"$expected"* ]]; then
        echo "  ok    $name"
    else
        echo "  FAIL  $name: expected to contain '$expected'"
        echo "        got: ${actual:0:400}"
        failures=$((failures + 1))
    fi
}

echo "starting vm $VMID"
# qm start on a running VM exits non-zero; that is not a failure of this test.
"$PYTHON" "$LAB" node-exec "qm start $VMID >/dev/null 2>&1 || true; sleep 45; qm status $VMID"

echo "waiting for the guest to answer"
address=""
for attempt in $(seq 1 10); do
    if address="$("$PYTHON" "$LAB" guest-ip "$VMID" 2>/dev/null)"; then
        [ -n "$address" ] && break
    fi
    sleep 15
done
[ -n "$address" ] || { echo "  FAIL  guest never appeared on the network"; exit 1; }
echo "  ok    guest reachable at $address"

echo "identity"
info="$("$PYTHON" "$LAB" guest-exec "$VMID" "octl system info" 2>&1 || true)"
check "reports OpenctlOS core"          "OpenctlOS core"   "$info"
check "reports the architecture"        "x86_64"           "$info"
check "warns about development signing" "not trusted"      "$info"

json="$("$PYTHON" "$LAB" guest-exec "$VMID" "octl system info --json" 2>&1 || true)"
check "deployed digest is reported"     '"imageDigest": "sha256:' "$json"

published="$("$PYTHON" "$LAB" guest-exec "$VMID" "cat /run/openctl/deployment" 2>&1 || true)"
check "identity is published at boot"   "deployed_digest=sha256:" "$published"
check "identity is readable unprivileged" "transport=" "$published"

hostname="$("$PYTHON" "$LAB" guest-exec "$VMID" "hostname" 2>&1 || true)"
check "default hostname is ours"        "openctlos" "$hostname"

echo "os identity"
release="$("$PYTHON" "$LAB" guest-exec "$VMID" "cat /etc/os-release" 2>&1 || true)"
check "os-release identifies OpenctlOS" "ID=openctlos" "$release"

echo "survives a reboot"
"$PYTHON" "$LAB" guest-exec "$VMID" "sudo systemctl reboot" >/dev/null 2>&1 || true
sleep 60
after="$("$PYTHON" "$LAB" guest-exec "$VMID" "uptime -p; octl system info | head -1" 2>&1 || true)"
check "comes back after a reboot" "OpenctlOS core" "$after"

echo
if [ "$failures" -eq 0 ]; then
    echo "all checks passed"
else
    echo "$failures check(s) failed"
    exit 1
fi
