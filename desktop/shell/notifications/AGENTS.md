<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.shell.notifications`

Notification delivery, history, do-not-disturb and per-application policy.

Path: `desktop/shell/notifications`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `NOTIF`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`
- `/desktop/shell/AGENTS.md`

## Owns

- the notification service implementation and its surfaces
- history storage and retention
- do-not-disturb and per-application policy
- rate limiting

## Does not own

- the content of notifications, which comes from applications
- the lockscreen privacy policy source (core.security defines sensitivity handling)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- notification-service

## Depends on

Components: `desktop.shell`, `desktop.design-system`

Contracts:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/session-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0002-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build desktop.shell.notifications
./dev test  desktop.shell.notifications
./dev context desktop.shell.notifications
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/shell/notifications/src/` and `desktop/shell/notifications/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
