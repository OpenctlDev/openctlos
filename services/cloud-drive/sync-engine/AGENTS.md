<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `services.cloud-drive.sync-engine`

On-device sync engine - placeholders, conflict handling, selective sync.

Path: `services/cloud-drive/sync-engine`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `SYNC`

Read the inherited instructions first:

- `/AGENTS.md`
- `/services/AGENTS.md`
- `/services/cloud-drive/AGENTS.md`

## Owns

- the sync state machine, conflict detection and resolution
- placeholder and pinning behaviour
- bandwidth and metered-connection policy

## Does not own

- UI presentation of sync state (apps.files, control center)
- server-side storage (services.cloud-drive backend)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- cloud-drive

## Depends on

Components: `services.cloud-drive`

Contracts:

- `/docs/contracts/account-service.md`
- `/docs/contracts/network-status.md`

## Relevant ADRs

None recorded yet.

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build services.cloud-drive.sync-engine
./dev test  services.cloud-drive.sync-engine
./dev context services.cloud-drive.sync-engine
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `services/cloud-drive/sync-engine/src/` and `services/cloud-drive/sync-engine/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
