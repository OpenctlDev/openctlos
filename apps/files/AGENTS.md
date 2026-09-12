<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `apps.files`

File manager, including the Cloud Drive surface when it is present.

Path: `apps/files`
Edition: `user` · Status: `planned` · Stability: `experimental`
Task prefix: `FILES`

Read the inherited instructions first:

- `/AGENTS.md`
- `/apps/AGENTS.md`

## Owns

- browsing, file operations, search presentation and transfer progress
- the cloud surface - placeholders, sync badges, conflict presentation

## Does not own

- sync logic (services.cloud-drive.sync-engine)
- the file chooser used by sandboxed apps (desktop.portals)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.design-system`

Contracts:

- `/docs/contracts/cloud-drive.md`
- `/docs/contracts/notification-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build apps.files
./dev test  apps.files
./dev context apps.files
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `apps/files/src/` and `apps/files/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
