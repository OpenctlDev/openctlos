<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `core.hardware`

Device detection, firmware, GPU enablement, power profiles and thermal state.

Path: `core/hardware`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `HW`

Read the inherited instructions first:

- `/AGENTS.md`
- `/core/AGENTS.md`

## Owns

- hardware detection and device database
- firmware packaging and loading
- GPU enablement, including the proprietary-driver layer
- power profiles, battery reporting and thermal state

## Does not own

- display configuration (desktop.compositor via display-service)
- architecture-specific firmware and device trees (platform)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- battery-status

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0001-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build core.hardware
./dev test  core.hardware
./dev context core.hardware
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `core/hardware/src/` and `core/hardware/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
