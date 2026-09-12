<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `desktop.design-system`

The single source of visual values - tokens, materials, motion, components, icons.

Path: `desktop/design-system`
Edition: `user` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `DS`

Read the inherited instructions first:

- `/AGENTS.md`
- `/desktop/AGENTS.md`

## Owns

- design tokens exported as JSON and as a QML module
- the component library, materials and motion curves
- the icon set
- the generated theme mapping for non-Openctl toolkits

## Does not own

- design intent, which is documented in docs/DESIGN.md
- per-surface layout decisions (each shell surface)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

- design tokens and the component library

## Depends on

Components: none

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

This component holds values; `docs/DESIGN.md` holds intent. A token change is an
interface change: every shell surface and system application inherits it, so review
it as such and record the reason in the commit. Tokens are exported as JSON as well
as QML so that the installer, recovery, documentation and the non-Openctl toolkit
theme mapping all read the same values. No consumer may hard-code a colour, radius,
blur or duration; if a value is missing, add it here rather than locally.

## Commands

```bash
./dev build desktop.design-system
./dev test  desktop.design-system
./dev context desktop.design-system
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `desktop/design-system/src/` and `desktop/design-system/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
