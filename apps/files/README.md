<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# apps.files

File manager, including the Cloud Drive surface when it is present.

Part of `apps` (`apps`).

## Why it exists

- browsing, file operations, search presentation and transfer progress
- the cloud surface - placeholders, sync badges, conflict presentation

## What it is not

- sync logic (services.cloud-drive.sync-engine)
- the file chooser used by sandboxed apps (desktop.portals)

## From the outside

Exposes: nothing yet.
Consumes: cloud-drive, notification-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
