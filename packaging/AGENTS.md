<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `packaging`

System content definitions, application manifests, repository layout and signing policy.

Path: `packaging`
Edition: `core` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `PKG`

Read the inherited instructions first:

- `/AGENTS.md`
- (none beyond the root)

## Owns

- system package definitions and image content lists
- application bundle manifests for applications we publish
- signing policy and tooling

## Does not own

- signing keys, which never live in this repository
- image assembly (build)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0001-*.md`
- `/docs/adr/ADR-0003-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Commands

```bash
./dev build packaging
./dev test  packaging
./dev context packaging
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `packaging/src/` and `packaging/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
