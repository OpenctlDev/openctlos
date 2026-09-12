# Status — `core`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

A Core **image** exists and identifies itself; nothing **boots** yet. Subsystem boundaries,
the contracts Core provides, and the shared-core rule are documented.

## Working

- The Core image builds from a committed definition (`BUILD-001`, `build/STATUS.md`).
- Openctl identity in the image: `os-release`, login banner, build record.
- `octl system info` and `octl system info --json` report edition, version, architecture,
  base image and digest, source commit, build date and signing identity, with tests
  (`./dev test core.cli`).

## Partial

- nothing yet

## Broken

- nothing yet

## Blocking

- ADR-0001 (base distribution) is `Proposed`. Every Core subsystem inherits its outcome, so
  implementation beyond the boot experiment is premature.
- No build system yet (`build/`), so there is nothing to boot.
- No lab capacity measured (`infrastructure/proxmox/STATUS.md`).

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

## Next

1. `CORE-001` — produce a bootable disk image with `bootc-image-builder` and boot it
   unattended in the lab. Blocked on lab memory, not on the build.
2. `CORE-002` — bring up networking and create the first non-root user from the definition.
3. `CORE-003` — stage a second image and roll back to the first, by hand, to prove the model.

Task files live in `/.tasks/`.
