<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# server

OpenctlOS Server edition - image, roles, services and management.

A top-level area of the repository.

## Why it exists

- the server image composition and its footprint budget
- server roles - container host, storage, edge, build
- SSH, firewall defaults and headless management ergonomics

## What it is not

- Core subsystems it shares with the User edition
- anything in desktop or apps; a dependency there is a build failure

## From the outside

Exposes: nothing yet.
Consumes: update-service, network-status, session-api.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
