<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.recovery

Recovery environment - repair, rollback, restore, reset, reinstall, diagnostics.

Part of `core` (`core`).

## Why it exists

- the recovery environment image and its boot path
- repair, restore, reset and reinstall actions
- the diagnostic bundle
- text and graphical recovery front ends

## What it is not

- normal-path rollback (core.update)
- installation of a fresh system (installer, which recovery invokes)

## From the outside

Exposes: recovery actions exposed to core.cli.
Consumes: update-service, session-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
