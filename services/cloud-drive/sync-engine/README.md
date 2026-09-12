<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# services.cloud-drive.sync-engine

On-device sync engine - placeholders, conflict handling, selective sync.

Part of `services.cloud-drive` (`services/cloud-drive`).

## Why it exists

- the sync state machine, conflict detection and resolution
- placeholder and pinning behaviour
- bandwidth and metered-connection policy

## What it is not

- UI presentation of sync state (apps.files, control center)
- server-side storage (services.cloud-drive backend)

## From the outside

Exposes: cloud-drive.
Consumes: account-service, network-status.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
