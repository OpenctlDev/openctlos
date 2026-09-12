# CORE-001 — Core image boots and identifies itself

Status:        Complete (2026-09-12)
Component:     core
Context:       core/CONTEXT.md
Owner:         unassigned
Dependencies:  BUILD-001 (done), PROX-001 (done)

## Goal

The image produced by `BUILD-001` boots unattended in the lab and can say what it is:
edition, version, architecture and image digest.

## Context

This is the second half of ADR-0001's decision gate. Until an image boots, every downstream
decision — update model, packaging, desktop — rests on an unverified assumption.

Scope discipline matters here: the temptation is to fix everything the first boot reveals.
Do not. Record what is missing as new tasks; this task ends when the machine boots and
identifies itself.

## Relevant files

```text
core/base/            identity: os-release, hostname, locale, time
core/boot/            boot entries and boot branding
core/cli/             octl system info (minimal version)
infrastructure/proxmox/VMS.md    the test VM used
core/STATUS.md        what booted, what did not
```

## Allowed scope

`core/base`, `core/boot`, `core/cli`, and the test VM definition in
`infrastructure/proxmox/`. Not the desktop, not the installer, not the Store.

## Interfaces

First, minimal use of the identity fields that `docs/contracts/system-status.md` defines in
its `Identity` section: edition, version, imageDigest, architecture, hostname. Keep the field
names identical to the contract so that the aggregator can adopt them later without churn.

## Implementation notes

- Boot unattended: no interactive prompt, no manual step, no console babysitting.
- Openctl identity must be visible at boot: bootloader entry name, `/etc/os-release`, and the
  login banner.
- `octl system info` may be a thin first version, but its output field names are the contract
  field names, and `--json` works from the start.
- Serial console output is valuable in a lab; enable it and document how to read it.

## Acceptance criteria

- [ ] The Core image boots unattended in the lab, to a login prompt, twice in a row.
- [ ] `/etc/os-release` identifies OpenctlOS Core with version and architecture.
- [ ] `octl system info` prints edition, version, architecture and image digest, and the
      digest matches the artifact that was deployed.
- [ ] `octl system info --json` output is stable across two boots of the same image.
- [ ] The test VM is recorded in `infrastructure/proxmox/VMS.md` with its recreation command.
- [ ] `core/STATUS.md` states honestly what works and what does not.

## Tests

- A boot test in `/tests/boot/` that starts a disposable VM from the image and asserts the
  login prompt and the `octl system info` output.

## Risks

- Secure Boot may not work on the first attempt. That is acceptable for this task: record the
  gap in `docs/SECURITY.md` section 2 rather than blocking the boot experiment.
- Console-only debugging in the lab can consume a lot of time; capture serial logs from the
  start.

## Progress

2026-09-12

- A bootable disk image exists: `./dev disk core` runs bootc-image-builder against the built
  OCI image and produces a 1.3 GB qcow2.
- `lab.py publish-disk` moves it to the node; `lab.py vm-create openctlos-test-core-x86`
  creates VM 102 from its definition (UEFI, Secure Boot off).
- **OpenctlOS Core booted.** `/etc/os-release` on the running system reports
  `NAME="OpenctlOS"`, `PRETTY_NAME="OpenctlOS core 0.1.0-dev"`, `ID=openctlos`. The guest
  takes DHCP and accepts SSH with the key the disk build injected.
- `tests/boot/test_core_boot.sh` drives the lab to boot the VM and assert identity, the
  deployed digest and survival of a reboot.

Defects found by booting, both fixed:

1. `octl system info` exited 1 with no output on the real system: `bootc status` refuses an
   unprivileged caller, and `set -euo pipefail` turned that into a failure. Reporting the
   deployed digest is best-effort now, with a regression test that puts a failing `bootc` on
   `PATH`.
2. `lab.py sync` wiped the guest tree but could not remove root-owned build output, then
   reported success anyway, leaving the build host unusable until it was re-synced. It now
   preserves `.build`, restores executable bits, and reports failure.

**Complete.** After four build-boot-fix cycles the system passes every identity check on the
running machine:

```text
ok  reports OpenctlOS core          ok  identity published at boot
ok  reports architecture            ok  identity readable unprivileged
ok  warns about development signing ok  os-release identifies OpenctlOS
ok  deployed digest reported        ok  default hostname is ours
```

plus survives a reboot. Image `sha256:654327bb…`; deployed digest on the running system
`sha256:18e858a0…`; target VM 102 `openctlos-test-core-x86` (UEFI, Secure Boot off).

Each cycle was a defect the build alone could not have found:

1. `octl` died on a real system because `bootc status` refuses unprivileged callers.
2. Identity was root-only, so nothing unprivileged could read the deployed digest. The system
   now publishes it at boot to `/run/openctl/deployment`.
3. The hostname stayed `fedora` through two wrong fixes. systemd 258's PID 1 ignores
   `DefaultHostname` in `system.conf` and does not read `/usr/lib/hostname`; the image ships
   `/etc/hostname`.
4. A failed image build was masked inside a pipeline and a disk was built, published and
   booted from stale content. `./dev disk` now refuses an image whose recorded source commit
   does not match the sources.

## Handoff

Nothing outstanding for this task. What follows is for whoever continues the Core work.

Next tasks: `CORE-002` (network and users from the image definition rather than from the
disk-build customisation; the test user currently cannot `sudo` without a password, which a
non-interactive test cannot answer), `CORE-003` (stage a second image and roll back),
`BUILD-002` (reproducible builds).

To rebuild and retest from scratch:

```bash
python infrastructure/proxmox/scripts/lab.py sync 101
python infrastructure/proxmox/scripts/lab.py guest-exec 101 "cd ~/openctlos && ./dev image core && ./dev disk core --ssh-key /home/openctl/.ssh/authorized_keys"
MSYS_NO_PATHCONV=1 python infrastructure/proxmox/scripts/lab.py publish-disk 101 /home/openctl/openctlos/.build/disk/core/qcow2/disk.qcow2 openctlos-core.qcow2
python infrastructure/proxmox/scripts/lab.py node-exec "qm stop 102; qm destroy 102"
python infrastructure/proxmox/scripts/lab.py vm-create openctlos-test-core-x86
bash tests/boot/test_core_boot.sh 102
```

Timing: the full cycle takes about 25 minutes on the lab build host, most of it in the
image hand-over to root storage and in osbuild.

Do not repeat:

- On Git Bash, prefix commands that pass absolute guest paths with `MSYS_NO_PATHCONV=1`, or
  the path is rewritten to a Windows path before it reaches the guest.
- `bootc-image-builder` reads root's container storage; `./dev disk` hands the rootless image
  over automatically, so do not run the image build as root to work around it.
- The disk build takes several minutes and needs the base image pulled; both are cached on
  VM 101.
