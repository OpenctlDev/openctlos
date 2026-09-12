<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `services.store`

Openctl Store - the split between UI, client, API, backend and repository.

Path: `services/store`
Edition: `core` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `STORE`

Read the inherited instructions first:

- `/AGENTS.md`
- `/services/AGENTS.md`

## Owns

- the store contract and the boundaries between its parts

## Does not own

- the Store UI (apps.store)
- packaging policy (packaging, ADR-0003)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- store-api

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0003-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build services.store
./dev test  services.store
./dev context services.store
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `services/store/src/` and `services/store/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
