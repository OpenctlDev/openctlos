<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# services.store.client

On-device store client - verification, installation, updates of applications.

Part of `services.store` (`services/store`).

## Why it exists

- index and artifact verification on the device
- installation, update and removal of application bundles
- the local application catalogue cache

## What it is not

- UI (apps.store)
- the system update path (core.update)

## From the outside

Exposes: the on-device application management interface used by apps.store and octl.
Consumes: store-api, notification-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
