<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.cli

octl, the unified management CLI for both editions.

Part of `core` (`core`).

## Why it exists

- the octl command surface and its output formats
- human and machine-readable rendering of system state
- shell completion and documentation of the CLI

## What it is not

- any subsystem logic; octl is a client of contracts only
- replacing standard Linux utilities

## From the outside

Exposes: the octl command surface.
Consumes: update-service, system-status, network-status, display-service, store-api, account-service, cloud-drive, session-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
