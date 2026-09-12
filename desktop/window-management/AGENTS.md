<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.window-management`

Window placement, tiling, workspace model and window animation policy.

Path: `desktop/window-management`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `WM`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`

## Owns

- placement and focus policy
- tiling and snapping behaviour
- the workspace model
- window animation policy within what the compositor allows

## Does not own

- rendering (desktop.compositor)
- the workspace overview surface (desktop.shell.workspace)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- the workspace model consumed by shell surfaces

## Depends on

Components: `desktop.compositor`

Contracts:

- `/docs/contracts/display-service.md`
- `/docs/contracts/shell-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0002-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build desktop.window-management
./dev test  desktop.window-management
./dev context desktop.window-management
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/window-management/src/` and `desktop/window-management/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
