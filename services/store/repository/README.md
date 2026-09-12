<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# services.store.repository

Application repository - layout, index generation, artifact hosting, mirrors.

Part of `services.store` (`services/store`).

## Why it exists

- repository layout and index format
- index generation and publication
- mirror policy and cache behaviour

## What it is not

- signing keys and custody (packaging.signing, docs/SECURITY.md)
- the API service (services.store.backend)

## From the outside

Exposes: nothing yet.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
