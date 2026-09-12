<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `core.recovery`

Recovery environment - repair, rollback, restore, reset, reinstall, diagnostics.

Path: `core/recovery`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `RECOV`

Read the inherited instructions first:

- `/AGENTS.md`
- `/core/AGENTS.md`

## Owns

- the recovery environment image and its boot path
- repair, restore, reset and reinstall actions
- the diagnostic bundle
- text and graphical recovery front ends

## Does not own

- normal-path rollback (core.update)
- installation of a fresh system (installer, which recovery invokes)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- recovery actions exposed to core.cli

## Depends on

Components: `core.update`, `core.boot`, `core.security`

Contracts:

- `/docs/contracts/update-service.md`
- `/docs/contracts/session-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0004-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build core.recovery
./dev test  core.recovery
./dev context core.recovery
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `core/recovery/src/` and `core/recovery/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
