<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `services.store.repository`

Application repository - layout, index generation, artifact hosting, mirrors.

Path: `services/store/repository`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `STORE-REPO`

Read the inherited instructions first:

- `/AGENTS.md`
- `/services/AGENTS.md`
- `/services/store/AGENTS.md`

## Owns

- repository layout and index format
- index generation and publication
- mirror policy and cache behaviour

## Does not own

- signing keys and custody (packaging.signing, docs/SECURITY.md)
- the API service (services.store.backend)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `services.store`

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0003-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build services.store.repository
./dev test  services.store.repository
./dev context services.store.repository
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `services/store/repository/src/` and `services/store/repository/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
