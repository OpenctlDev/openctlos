<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.shell.launcher`

Application launcher and system-wide search surface.

Path: `desktop/shell/launcher`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `LAUNCH`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`
- `/desktop/shell/AGENTS.md`

## Owns

- the launcher surface and its search field
- the search provider interface and result ranking
- application grid and recents presentation

## Does not own

- file indexing (apps.files and the platform index)
- Store search (services.store.client, surfaced as one provider)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- the launcher search provider interface

## Depends on

Components: `desktop.shell`, `desktop.design-system`

Contracts:

- `/docs/contracts/shell-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0002-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build desktop.shell.launcher
./dev test  desktop.shell.launcher
./dev context desktop.shell.launcher
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/shell/launcher/src/` and `desktop/shell/launcher/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
