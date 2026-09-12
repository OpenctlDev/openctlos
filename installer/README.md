<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# installer

OS installer - guided, unattended and OEM installation for both editions.

A top-level area of the repository.

## Why it exists

- the installation flow, disk layout, encryption setup and first-boot configuration
- unattended installation from a signed configuration file
- graphical and text front ends over one implementation

## What it is not

- the recovery environment (core.recovery), which invokes the installer for reinstall
- image production (build)

## From the outside

Exposes: nothing yet.
Consumes: network-status, account-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
