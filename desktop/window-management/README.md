<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.window-management

Window placement, tiling, workspace model and window animation policy.

Part of `desktop` (`desktop`).

## Why it exists

- placement and focus policy
- tiling and snapping behaviour
- the workspace model
- window animation policy within what the compositor allows

## What it is not

- rendering (desktop.compositor)
- the workspace overview surface (desktop.shell.workspace)

## From the outside

Exposes: the workspace model consumed by shell surfaces.
Consumes: display-service, shell-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
