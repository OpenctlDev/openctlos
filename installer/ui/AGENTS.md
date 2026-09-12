<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `installer.ui`

Graphical front end for the installer, used by the User edition.

Path: `installer/ui`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `INSTALL-UI`

Read the inherited instructions first:

- `/AGENTS.md`
- `/installer/AGENTS.md`

## Owns

- the graphical installation flow and its screens
- presentation of disk, encryption and account steps

## Does not own

- installation logic, disk layout and configuration (installer)
- the text front end, which is edition-neutral and lives in installer

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `installer`, `desktop.design-system`

Contracts:

- `/docs/contracts/display-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0005-*.md`
- `/docs/adr/ADR-0006-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

This component exists because the installer itself must stay edition-neutral: the
Server edition installs from a text front end and must never pull in the design
system (ADR-0006). Keep every installation decision in `installer`; this component
only presents it. If a screen needs logic that the text front end cannot express,
the logic is in the wrong place.

## Commands

```bash
./dev build installer.ui
./dev test  installer.ui
./dev context installer.ui
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `installer/ui/src/` and `installer/ui/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
