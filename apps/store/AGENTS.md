<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `apps.store`

Store user interface.

Path: `apps/store`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `STORE-UI`

Read the inherited instructions first:

- `/AGENTS.md`
- `/apps/AGENTS.md`

## Owns

- browsing, search, application pages and install progress presentation
- permission presentation before installation

## Does not own

- download, verification and installation (services.store.client)
- the repository and its policy (services.store.repository)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.design-system`, `services.store.client`

Contracts:

- `/docs/contracts/store-api.md`
- `/docs/contracts/account-service.md`
- `/docs/contracts/notification-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0003-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build apps.store
./dev test  apps.store
./dev context apps.store
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `apps/store/src/` and `apps/store/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
