<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `services.account`

Openctl Account - identity, sign-in, devices, entitlements, encrypted settings sync.

Path: `services/account`
Edition: `core` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `ACCOUNT`

Read the inherited instructions first:

- `/AGENTS.md`
- `/services/AGENTS.md`

## Owns

- the account backend and its web frontend
- the account contract, token lifetime and revocation policy
- encrypted settings-sync storage

## Does not own

- local accounts (core.accounts)
- the account application UI (apps.account)
- cloud file storage (services.cloud-drive)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- account-service

## Depends on

Components: `core.security`

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

None recorded yet.

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build services.account
./dev test  services.account
./dev context services.account
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `services/account/src/` and `services/account/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
