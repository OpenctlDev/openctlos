# Status — `core`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

**OpenctlOS Core boots.** A disk image built from the committed definition starts unattended
in the lab on x86_64 (UEFI, Secure Boot off), takes a DHCP address, accepts SSH with the key
the disk build injected, publishes its identity at boot, and survives a reboot. Subsystem
boundaries, the contracts Core provides, and the shared-core rule are documented; the
subsystems themselves are still unimplemented.

## Working

- The Core image builds from a committed definition (`BUILD-001`, `build/STATUS.md`).
- A bootable disk image (`./dev disk core`) that boots in the lab (`CORE-001`).
- Openctl identity: `os-release`, hostname `openctlos`, login banner, in-image build record.
- Identity published at boot to `/run/openctl/deployment`, readable without root.
- `octl system info` and `octl system info --json` report edition, version, architecture,
  base image and digest, source commit, build date and signing identity, with tests
  (`./dev test core.cli`).

## Partial

- nothing yet

## Broken

- nothing yet

## Blocking

- ADR-0001 (base distribution) is still `Proposed`: two of its six gate criteria are met
  (builds, boots). Rollback between deployments (`CORE-003`) and an arm64 image are open.
- Secure Boot is off on the test target; the gap is recorded in `docs/SECURITY.md` section 2.
- Builds are not reproducible yet (`BUILD-002`), so "the same definition gives the same
  image" is unproven.

## Subsystem status

| Subsystem | State |
|---|---|
| `core.boot` | planned |
| `core.base` | planned |
| `core.hardware` | planned |
| `core.networking` | planned |
| `core.security` | planned |
| `core.accounts` | planned |
| `core.update` | architecture-only, contract drafted |
| `core.recovery` | planned |
| `core.cli` | active: `octl system info` implemented and tested |

## Measured on 2026-09-12

| | |
|---|---|
| Image | `sha256:654327bb82f43708cb9d9a68320491a861f738a661433b7b6082638d8255a78a` |
| Deployed digest on the running system | `sha256:18e858a086be3dccd2fe82d749607ad012dd3113a5c3ca9815e91e5878f293bb` |
| Test target | VM 102 `openctlos-test-core-x86`, UEFI, 2 vCPU, 4 GB |
| Checks | 8 of 8 identity checks pass; reboot survived |

## Next

1. `CORE-002` — bring up networking and the first user from the definition rather than from
   the disk-build customisation, and make `sudo` work for that user without a password
   prompt the test cannot answer.
2. `CORE-003` — stage a second image and roll back to the first, proving the deployment model.
3. `BUILD-002` — reproducible builds, so a digest means something.

Task files live in `/.tasks/`.
