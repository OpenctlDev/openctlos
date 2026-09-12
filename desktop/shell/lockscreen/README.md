<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.shell.lockscreen

Lock and unlock surface, including privacy rules for on-screen content.

Part of `desktop.shell` (`desktop/shell`).

## Why it exists

- the lock surface, unlock entry and failure feedback
- what is visible while locked, including notification privacy

## What it is not

- authentication itself (core.accounts through session-api)
- the credential store (core.security)

## From the outside

Exposes: nothing yet.
Consumes: shell-api, session-api, notification-service, battery-status.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
