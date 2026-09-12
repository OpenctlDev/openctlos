<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.shell.lockscreen`

Lock and unlock surface, including privacy rules for on-screen content.

Path: `desktop/shell/lockscreen`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `LOCK`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`
- `/desktop/shell/AGENTS.md`

## Owns

- the lock surface, unlock entry and failure feedback
- what is visible while locked, including notification privacy

## Does not own

- authentication itself (core.accounts through session-api)
- the credential store (core.security)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.shell`, `desktop.design-system`

Contracts:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/session-api.md`
- `/docs/contracts/notification-service.md`
- `/docs/contracts/battery-status.md`

## Relevant ADRs

- `/docs/adr/ADR-0002-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build desktop.shell.lockscreen
./dev test  desktop.shell.lockscreen
./dev context desktop.shell.lockscreen
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/shell/lockscreen/src/` and `desktop/shell/lockscreen/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
