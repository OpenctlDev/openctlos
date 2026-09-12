<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.shell.control-center`

Quick settings panel for network, audio, display, power and sync state.

Path: `desktop/shell/control-center`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `CC`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`
- `/desktop/shell/AGENTS.md`

## Owns

- the control center panel and its tiles
- quick-action behaviour and tile layout

## Does not own

- full settings UI (apps.settings)
- the subsystems behind each tile, which it reaches through contracts

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.shell`, `desktop.design-system`

Contracts:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/system-status.md`
- `/docs/contracts/network-status.md`
- `/docs/contracts/audio-status.md`
- `/docs/contracts/battery-status.md`
- `/docs/contracts/cloud-drive.md`

## Relevant ADRs

- `/docs/adr/ADR-0002-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build desktop.shell.control-center
./dev test  desktop.shell.control-center
./dev context desktop.shell.control-center
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/shell/control-center/src/` and `desktop/shell/control-center/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
