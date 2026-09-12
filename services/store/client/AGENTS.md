<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `services.store.client`

On-device store client - verification, installation, updates of applications.

Path: `services/store/client`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `STORE-CL`

Read the inherited instructions first:

- `/AGENTS.md`
- `/services/AGENTS.md`
- `/services/store/AGENTS.md`

## Owns

- index and artifact verification on the device
- installation, update and removal of application bundles
- the local application catalogue cache

## Does not own

- UI (apps.store)
- the system update path (core.update)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- the on-device application management interface used by apps.store and octl

## Depends on

Components: `services.store`, `core.security`

Contracts:

- `/docs/contracts/store-api.md`
- `/docs/contracts/notification-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0003-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build services.store.client
./dev test  services.store.client
./dev context services.store.client
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `services/store/client/src/` and `services/store/client/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
