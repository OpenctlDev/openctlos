<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `installer`

OS installer - guided, unattended and OEM installation for both editions.

Path: `installer`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `INSTALL`

Read the inherited instructions first:

- `/AGENTS.md`
- (none beyond the root)

## Owns

- the installation flow, disk layout, encryption setup and first-boot configuration
- unattended installation from a signed configuration file
- graphical and text front ends over one implementation

## Does not own

- the recovery environment (core.recovery), which invokes the installer for reinstall
- image production (build)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `core.security`, `core.accounts`

Contracts:

- `/docs/contracts/network-status.md`
- `/docs/contracts/account-service.md`

## Relevant ADRs

- `/docs/adr/ADR-0001-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

One implementation, two front ends: graphical for the User edition, text for Server
and for serial consoles. The installer is also invoked by the recovery environment
for reinstall, so it must be callable non-interactively with a configuration file.
The account step offers sign-in, account creation and local account as three equal
choices; demoting the local path is a defect, not a design preference. Encryption is
offered with a recovery passphrase shown exactly once, and the installer must never
write a key to disk in the clear. Every destructive step states what it will erase
before it runs.

## Commands

```bash
./dev build installer
./dev test  installer
./dev context installer
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `installer/src/` and `installer/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
