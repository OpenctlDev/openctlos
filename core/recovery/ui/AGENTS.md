<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `core.recovery.ui`

Graphical front end for the recovery environment, used by the User edition.

Path: `core/recovery/ui`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `RECOV-UI`

Read the inherited instructions first:

- `/AGENTS.md`
- `/core/AGENTS.md`
- `/core/recovery/AGENTS.md`

## Owns

- the graphical presentation of recovery actions and their consequences

## Does not own

- recovery actions themselves (core.recovery)
- the text front end, which ships in both editions

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `core.recovery`, `desktop.design-system`

Contracts:

- `/docs/contracts/display-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0004-*.md`
- `/docs/adr/ADR-0005-*.md`
- `/docs/adr/ADR-0006-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

Recovery must work on a headless server over a serial console, so the actions live in
`core.recovery` and stay edition-neutral. This component adds a graphical face for the
User edition and is excluded from Server images. Every action it offers must state,
before it runs, exactly what it keeps and what it removes.

## Commands

```bash
./dev build core.recovery.ui
./dev test  core.recovery.ui
./dev context core.recovery.ui
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `core/recovery/ui/src/` and `core/recovery/ui/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
