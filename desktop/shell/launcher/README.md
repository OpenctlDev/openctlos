<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.shell.launcher

Application launcher and system-wide search surface.

Part of `desktop.shell` (`desktop/shell`).

## Why it exists

- the launcher surface and its search field
- the search provider interface and result ranking
- application grid and recents presentation

## What it is not

- file indexing (apps.files and the platform index)
- Store search (services.store.client, surfaced as one provider)

## From the outside

Exposes: the launcher search provider interface.
Consumes: shell-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
