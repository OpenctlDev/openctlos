<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.compositor`

Wayland session - outputs, input routing, rendering, protocols, display configuration.

Path: `desktop/compositor`
Edition: `user` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `COMP`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`

## Owns

- the compositor choice, configuration and session startup
- output enumeration and display configuration
- input routing and Wayland protocol surface
- maintained compositor patches and their upstreaming plan

## Does not own

- shell surfaces (desktop.shell)
- window placement policy (desktop.window-management)
- portal implementations (desktop.portals)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- display-service

## Depends on

Components: `core.hardware`

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0002-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

This component is the only place allowed to know which compositor OpenctlOS uses
(ADR-0002). Everything the shell needs is expressed through the shell-api and
display-service contracts, so that a compositor change is confined here. Upstream
changes are carried as maintained patches in `patches/` with a stated upstreaming
plan; a fork is not acceptable. Session startup, seat and input configuration, and
the Wayland protocol set we enable all belong here.

## Commands

```bash
./dev build desktop.compositor
./dev test  desktop.compositor
./dev context desktop.compositor
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/compositor/src/` and `desktop/compositor/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
