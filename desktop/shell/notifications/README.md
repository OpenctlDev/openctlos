<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.shell.notifications

Notification delivery, history, do-not-disturb and per-application policy.

Part of `desktop.shell` (`desktop/shell`).

## Why it exists

- the notification service implementation and its surfaces
- history storage and retention
- do-not-disturb and per-application policy
- rate limiting

## What it is not

- the content of notifications, which comes from applications
- the lockscreen privacy policy source (core.security defines sensitivity handling)

## From the outside

Exposes: notification-service.
Consumes: shell-api, session-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
