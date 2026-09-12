<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# apps.settings

System settings application.

Part of `apps` (`apps`).

## Why it exists

- settings navigation, search and presentation
- settings pages for network, display, audio, power, accounts, privacy, updates, appearance

## What it is not

- the subsystems it configures, all of which it reaches through contracts
- quick settings (desktop.shell.control-center)

## From the outside

Exposes: nothing yet.
Consumes: network-status, audio-status, battery-status, display-service, update-service, account-service, cloud-drive, session-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
