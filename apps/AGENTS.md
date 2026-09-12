<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Component — `apps`

System applications that ship inside the image.

Path: `apps`
Edition: `user` · Status: `architecture-only` · Stability: `experimental`
Task prefix: `APPS`

Read the inherited instructions first:

- `/AGENTS.md`
- (none beyond the root)

## Owns

- which applications are system applications and why
- shared application conventions and packaging of system apps

## Does not own

- third-party applications (services.store)
- shell surfaces (desktop.shell)

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

Nothing yet.

## Depends on

Components: `desktop.design-system`

Contracts:

None. This component does not cross a boundary yet.

## Relevant ADRs

- `/docs/adr/ADR-0003-*.md`
- `/docs/adr/ADR-0005-*.md`

## Languages and frameworks

Not chosen yet. Introducing one requires an ADR.

## Notes for this component

Applications in this directory ship inside the image because they must work before
any repository is reachable (ADR-0003). That privilege comes with rules: a system
application consumes contracts only, never another application's internals; it uses
the design system for every visual value; it must start and render something useful
when the service behind it is unavailable; and it must be keyboard-navigable and
screen-reader usable. Adding a new system application requires justification, since
anything that can ship from the Store should.

## Commands

```bash
./dev build apps
./dev test  apps
./dev context apps
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `apps/src/` and `apps/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
