<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.portals

XDG portal implementations - the only sanctioned path out of the application sandbox.

Part of `desktop` (`desktop`).

## Why it exists

- portal backends for file chooser, screenshot, screencast, print, settings, notifications
- the user-facing permission dialogs and their wording

## What it is not

- sandbox policy definition (core.security)
- the services behind each portal

## From the outside

Exposes: portal backends for sandboxed applications.
Consumes: shell-api, notification-service, display-service, session-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
