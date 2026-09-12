<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# apps.store

Store user interface.

Part of `apps` (`apps`).

## Why it exists

- browsing, search, application pages and install progress presentation
- permission presentation before installation

## What it is not

- download, verification and installation (services.store.client)
- the repository and its policy (services.store.repository)

## From the outside

Exposes: nothing yet.
Consumes: store-api, account-service, notification-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
