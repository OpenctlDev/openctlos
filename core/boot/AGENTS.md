<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `core.boot`

Bootloader configuration, boot entries, measured boot and boot branding.

Path: `core/boot`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `BOOT`

Read the inherited instructions first:

- `/AGENTS.md`
- `/core/AGENTS.md`

## Owns

- bootloader configuration and generated boot entries
- deployment boot entries and fallback ordering
- measured boot into the TPM
- boot-time branding

## Does not own

- staging deployments (core.update)
- disk encryption policy (core.security)
- firmware and device trees (platform)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- boot entry management used by core.update and core.recovery

## Depends on

Components: `core.security`

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0001-*.md`
- `/docs/adr/ADR-0004-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build core.boot
./dev test  core.boot
./dev context core.boot
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `core/boot/src/` and `core/boot/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
