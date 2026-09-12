# Status — `core`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

No implementation. Subsystem boundaries, the contracts Core provides, and the shared-core
rule are documented. Nothing boots yet: the first Core image is the v0.1 milestone.

## Working

- nothing yet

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
| `core.cli` | architecture-only |

## Next

1. `BUILD-001` — build a Core image from a committed definition (blocks everything else).
2. `CORE-001` — boot it unattended in the lab and report identity through `octl system info`.
3. `CORE-002` — bring up networking and create the first non-root user from the definition.
4. `CORE-003` — stage a second image and roll back to the first, by hand, to prove the model.

Task files live in `/.tasks/`.
