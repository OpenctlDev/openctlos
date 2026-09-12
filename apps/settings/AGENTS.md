<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `apps.settings`

System settings application.

Path: `apps/settings`
Edition: `user` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `SET`

Read the inherited instructions first:

- `/AGENTS.md`
- `/apps/AGENTS.md`

## Owns

- settings navigation, search and presentation
- settings pages for network, display, audio, power, accounts, privacy, updates, appearance

## Does not own

- the subsystems it configures, all of which it reaches through contracts
- quick settings (desktop.shell.control-center)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.design-system`

Contracts:

- `/docs/contracts/network-status.md`
- `/docs/contracts/audio-status.md`
- `/docs/contracts/battery-status.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/update-service.md`
- `/docs/contracts/account-service.md`
- `/docs/contracts/cloud-drive.md`
- `/docs/contracts/session-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

Settings is a front end over contracts. It contains no subsystem logic: no network
management code, no update state machine, no account protocol. If a page needs
something a contract does not expose, extend that contract with its owner rather
than reaching around it. Pages must degrade honestly - a page whose service is
unavailable says so and disables its controls instead of showing stale values.
Search must cover every setting, including ones nested inside pages.

## Commands

```bash
./dev build apps.settings
./dev test  apps.settings
./dev context apps.settings
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `apps/settings/src/` and `apps/settings/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
