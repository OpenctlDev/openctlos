<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `services`

Optional online services - account, cloud drive, store, telemetry.

Path: `services`
Edition: `core` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `SVC`

Read the inherited instructions first:

- `/AGENTS.md`
- (none beyond the root)

## Owns

- service composition, the client/backend/contract split, shared service conventions

## Does not own

- the OS itself; every service here must be absent-tolerant

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0003-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

Every service here is optional at runtime, and that is a hard product requirement
(docs/PRODUCT.md). A machine with no network, no Openctl Account and telemetry
refused must behave correctly, and each consumer is tested in that state. Services
are split into contract, backend and client so that a backend agent never needs the
UI and a client agent never needs the server implementation. Backends are the only
components in this repository that run off-device; they never assume a trusted
client, and they never receive local account passwords or disk-encryption keys.

## Commands

```bash
./dev build services
./dev test  services
./dev context services
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `services/src/` and `services/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
