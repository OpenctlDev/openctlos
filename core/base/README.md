<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.base

Init, filesystem layout, system identity, audio stack and the status aggregator.

Part of `core` (`core`).

## Why it exists

- init configuration and system targets
- filesystem layout and the declarative /etc policy
- os-release identity, locale, time and hostname
- the audio stack integration
- the system-status aggregator
- edition profiles

## What it is not

- kernel and drivers (core.hardware)
- networking (core.networking)
- the desktop session (desktop.compositor)

## From the outside

Exposes: system-status, audio-status.
Consumes: network-status, battery-status, display-service, update-service.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
