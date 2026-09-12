<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.shell.control-center

Quick settings panel for network, audio, display, power and sync state.

Part of `desktop.shell` (`desktop/shell`).

## Why it exists

- the control center panel and its tiles
- quick-action behaviour and tile layout

## What it is not

- full settings UI (apps.settings)
- the subsystems behind each tile, which it reaches through contracts

## From the outside

Exposes: nothing yet.
Consumes: shell-api, system-status, network-status, audio-status, battery-status, cloud-drive.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
