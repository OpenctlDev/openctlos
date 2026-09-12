<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# services.cloud-drive

Openctl Cloud Drive - client, backend and sync engine.

Part of `services` (`services`).

## Why it exists

- the cloud storage backend and its protocol
- the on-device client and its integration points

## What it is not

- the file manager UI (apps.files)
- account authentication (services.account)

## From the outside

Exposes: cloud-drive.
Consumes: account-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
