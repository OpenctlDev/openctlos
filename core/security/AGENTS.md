<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `core.security`

Secure Boot, TPM, disk encryption, MAC policy, sandbox policy and credential storage.

Path: `core/security`
Edition: `core` · Status: `planned` · Stability: `experimental`
Task prefix: `SEC`

Read the inherited instructions first:

- `/AGENTS.md`
- `/core/AGENTS.md`

## Owns

- Secure Boot and measured-boot policy
- TPM usage and key sealing
- disk encryption policy and recovery keys
- mandatory access control and seccomp policy
- the credential store
- the sandbox policy consumed by portals and the Store

## Does not own

- artifact signing infrastructure (packaging)
- update verification logic (core.update, which uses this component's key material)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- credential store interface
- sandbox policy definition

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0001-*.md`
- `/docs/adr/ADR-0003-*.md`
- `/docs/adr/ADR-0004-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build core.security
./dev test  core.security
./dev context core.security
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `core/security/src/` and `core/security/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
