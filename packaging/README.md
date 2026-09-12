<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# packaging

System content definitions, application manifests, repository layout and signing policy.

A top-level area of the repository.

## Why it exists

- system package definitions and image content lists
- application bundle manifests for applications we publish
- signing policy and tooling

## What it is not

- signing keys, which never live in this repository
- image assembly (build)

## From the outside

Exposes: nothing yet.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
