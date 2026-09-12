<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# platform

Architecture-specific support for x86_64 and arm64.

A top-level area of the repository.

## Why it exists

- bootloader and firmware specifics per architecture
- device trees and per-target enablement for arm64
- architecture-specific build flags and quirks

## What it is not

- image assembly (build)
- hardware detection logic (core.hardware)

## From the outside

Exposes: nothing yet.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
