<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `tools`

Repository tooling - registry validation, context bundles, doc scaffolding.

Path: `tools`
Edition: `core` · Status: `active` · Stability: `provisional`
Task prefix: `TOOLS`

Read the inherited instructions first:

- `/AGENTS.md`
- (none beyond the root)

## Owns

- ./dev subcommand implementations that are not build logic
- the repository validator and the component scaffolder

## Does not own

- build logic (build)
- CI configuration (infrastructure, .github)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

None recorded yet.

## Languages and frameworks

python

## Commands

```bash
./dev build tools
./dev test  tools
./dev context tools
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `tools/src/` and `tools/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
