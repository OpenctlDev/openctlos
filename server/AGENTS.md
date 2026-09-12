<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `server`

OpenctlOS Server edition - image, roles, services and management.

Path: `server`
Edition: `server` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `SRV`

Read the inherited instructions first:

- `/AGENTS.md`
- (none beyond the root)

## Owns

- the server image composition and its footprint budget
- server roles - container host, storage, edge, build
- SSH, firewall defaults and headless management ergonomics

## Does not own

- Core subsystems it shares with the User edition
- anything in desktop or apps; a dependency there is a build failure

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `core`

Contracts:

- `/docs/contracts/update-service.md`
- `/docs/contracts/network-status.md`
- `/docs/contracts/session-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0006-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

The Server edition shares Core and adds server content only (ADR-0006). A
dependency on any desktop or apps component is a build failure, not a code-review
comment: CI builds the Server image with desktop content absent. Everything must be
drivable over SSH and scriptable non-interactively, because the reference user is
headless. Footprint is a feature - idle memory under 400 MB with SSH and the update
service running - so a new default service must justify its cost in STATUS.md.
Roles are declarative, idempotent, reversible and visible in `octl system info`.

## Commands

```bash
./dev build server
./dev test  server
./dev context server
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `server/src/` and `server/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
