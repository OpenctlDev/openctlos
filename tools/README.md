<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# tools

Repository tooling - registry validation, context bundles, doc scaffolding.

A top-level area of the repository.

## Why it exists

- ./dev subcommand implementations that are not build logic
- the repository validator and the component scaffolder

## What it is not

- build logic (build)
- CI configuration (infrastructure, .github)

## From the outside

Exposes: nothing yet.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
