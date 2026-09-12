<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.hardware

Device detection, firmware, GPU enablement, power profiles and thermal state.

Part of `core` (`core`).

## Why it exists

- hardware detection and device database
- firmware packaging and loading
- GPU enablement, including the proprietary-driver layer
- power profiles, battery reporting and thermal state

## What it is not

- display configuration (desktop.compositor via display-service)
- architecture-specific firmware and device trees (platform)

## From the outside

Exposes: battery-status.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
