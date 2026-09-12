<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# services.store

Openctl Store - the split between UI, client, API, backend and repository.

Part of `services` (`services`).

## Why it exists

- the store contract and the boundaries between its parts

## What it is not

- the Store UI (apps.store)
- packaging policy (packaging, ADR-0003)

## From the outside

Exposes: store-api.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
