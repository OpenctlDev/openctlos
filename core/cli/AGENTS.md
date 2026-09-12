<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `core.cli`

octl, the unified management CLI for both editions.

Path: `core/cli`
Edition: `core` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `OCTL`

Read the inherited instructions first:

- `/AGENTS.md`
- `/core/AGENTS.md`

## Owns

- the octl command surface and its output formats
- human and machine-readable rendering of system state
- shell completion and documentation of the CLI

## Does not own

- any subsystem logic; octl is a client of contracts only
- replacing standard Linux utilities

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- the octl command surface

## Depends on

Components: `core.update`, `core.base`, `core.networking`

Contracts:

- `/docs/contracts/update-service.md`
- `/docs/contracts/system-status.md`
- `/docs/contracts/network-status.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/store-api.md`
- `/docs/contracts/account-service.md`
- `/docs/contracts/cloud-drive.md`
- `/docs/contracts/session-api.md`

## Relevant ADRs

- `/docs/adr/ADR-0006-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

octl is a client, never an implementation. If a subcommand needs logic that is not
in a contract, the fix is to extend the owning component and its contract, not to
put the logic here. Every subcommand supports `--json` for machine consumption, and
prints human-readable output by default. When a subsystem is absent (no Account, no
Cloud Drive, no update server reachable), the subcommand says so and exits non-zero
rather than pretending. octl must never become a replacement for `ip`, `systemctl`
or the container runtime; it coordinates them and reports state.

## Commands

```bash
./dev build core.cli
./dev test  core.cli
./dev context core.cli
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `core/cli/src/` and `core/cli/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
