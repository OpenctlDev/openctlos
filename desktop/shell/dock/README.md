<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.shell.dock

Application launch and window switching surface.

Part of `desktop.shell` (`desktop/shell`).

## Why it exists

- the dock surface, its placement, autohide and magnification behaviour
- pinned application list and running-window indicators

## What it is not

- window placement and focus policy (desktop.window-management)
- application metadata (services.store.client, desktop entries)

## From the outside

Exposes: nothing yet.
Consumes: shell-api, display-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
