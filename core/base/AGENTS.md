<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `core.base`

Init, filesystem layout, system identity, audio stack and the status aggregator.

Path: `core/base`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `BASE`

Read the inherited instructions first:

- `/AGENTS.md`
- `/core/AGENTS.md`

## Owns

- init configuration and system targets
- filesystem layout and the declarative /etc policy
- os-release identity, locale, time and hostname
- the audio stack integration
- the system-status aggregator
- edition profiles

## Does not own

- kernel and drivers (core.hardware)
- networking (core.networking)
- the desktop session (desktop.compositor)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- system-status
- audio-status

## Depends on

Components: `core.hardware`, `core.networking`

Contracts:

- `/docs/contracts/network-status.md`
- `/docs/contracts/battery-status.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/update-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0001-*.md`
- `/docs/adr/ADR-0006-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build core.base
./dev test  core.base
./dev context core.base
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `core/base/src/` and `core/base/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
