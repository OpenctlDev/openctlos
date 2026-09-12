<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.portals`

XDG portal implementations - the only sanctioned path out of the application sandbox.

Path: `desktop/portals`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `PORTAL`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`

## Owns

- portal backends for file chooser, screenshot, screencast, print, settings, notifications
- the user-facing permission dialogs and their wording

## Does not own

- sandbox policy definition (core.security)
- the services behind each portal

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- portal backends for sandboxed applications

## Depends on

Components: `desktop.shell`, `desktop.design-system`, `core.security`

Contracts:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/notification-service.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/session-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0003-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build desktop.portals
./dev test  desktop.portals
./dev context desktop.portals
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/portals/src/` and `desktop/portals/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
