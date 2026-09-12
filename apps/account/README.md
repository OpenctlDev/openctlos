<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# apps.account

Openctl Account application - sign-in, devices, sync state.

Part of `apps` (`apps`).

## Why it exists

- sign-in and sign-out flows, device list, sync state presentation

## What it is not

- the account service (services.account)
- local user management (core.accounts, surfaced by apps.settings)

## From the outside

Exposes: nothing yet.
Consumes: account-service, cloud-drive.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
