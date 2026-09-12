<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# apps.updater

Update user interface.

Part of `apps` (`apps`).

## Why it exists

- update presentation - what is available, progress, reboot prompts, failure explanation

## What it is not

- the update mechanism (core.update); this application holds no update logic

## From the outside

Exposes: nothing yet.
Consumes: update-service, notification-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
