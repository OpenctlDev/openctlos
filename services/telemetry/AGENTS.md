<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `services.telemetry`

Opt-in diagnostics. Off by default, inspectable, never required.

Path: `services/telemetry`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `TELEM`

Read the inherited instructions first:

- `/AGENTS.md`
- `/services/AGENTS.md`

## Owns

- the telemetry schema, consent flow, local inspection and deletion

## Does not own

- any behaviour that depends on telemetry being enabled

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

None recorded yet.

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build services.telemetry
./dev test  services.telemetry
./dev context services.telemetry
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `services/telemetry/src/` and `services/telemetry/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
