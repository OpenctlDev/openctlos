<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.shell.workspace`

Workspace overview and switching surface.

Path: `desktop/shell/workspace`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `WS`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`
- `/desktop/shell/AGENTS.md`

## Owns

- the workspace overview surface and its transitions
- workspace switching gestures and shortcuts at the shell layer

## Does not own

- workspace model and window assignment (desktop.window-management)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.shell`, `desktop.design-system`, `desktop.window-management`

Contracts:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/display-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0002-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build desktop.shell.workspace
./dev test  desktop.shell.workspace
./dev context desktop.shell.workspace
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/shell/workspace/src/` and `desktop/shell/workspace/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
