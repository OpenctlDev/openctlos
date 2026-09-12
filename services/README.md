<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# services

Optional online services - account, cloud drive, store, telemetry.

A top-level area of the repository.

## Why it exists

- service composition, the client/backend/contract split, shared service conventions

## What it is not

- the OS itself; every service here must be absent-tolerant

## From the outside

Exposes: nothing yet.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
