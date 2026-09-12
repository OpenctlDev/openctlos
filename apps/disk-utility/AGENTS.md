<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `apps.disk-utility`

Disk and volume management application.

Path: `apps/disk-utility`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `DISK`

Read the inherited instructions first:

- `/AGENTS.md`
- `/apps/AGENTS.md`

## Owns

- disk and partition presentation, formatting, mounting, encryption unlock and SMART data

## Does not own

- installation partitioning (installer)
- encryption policy (core.security)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.design-system`

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build apps.disk-utility
./dev test  apps.disk-utility
./dev context apps.disk-utility
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `apps/disk-utility/src/` and `apps/disk-utility/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
