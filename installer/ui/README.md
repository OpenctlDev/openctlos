<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# installer.ui

Graphical front end for the installer, used by the User edition.

Part of `installer` (`installer`).

## Why it exists

- the graphical installation flow and its screens
- presentation of disk, encryption and account steps

## What it is not

- installation logic, disk layout and configuration (installer)
- the text front end, which is edition-neutral and lives in installer

## From the outside

Exposes: nothing yet.
Consumes: display-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
