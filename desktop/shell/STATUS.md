# Status — `desktop.shell`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

The shell API is drafted and the surface set is defined. No runtime exists, no surface
renders.

## Working

- nothing yet

## Partial

- `shell-api` contract: drafted; `surfaces.yaml` format described but not written

## Broken

- nothing yet

## Blocking

- ADR-0002 is `Proposed`: the layer-shell assumption is unproven until `COMP-001` runs.
- ADR-0005 is `Proposed`: the toolkit for surfaces is not fixed.
- No design tokens yet (`DS-001`), so any surface built now would hard-code values, which is
  forbidden.

## Surface status

| Surface | State |
|---|---|
| navbar | architecture-only, first target |
| dock, launcher, notifications, control-center, lockscreen, workspace | planned |

## Next

1. `SHELL-001` — write `contracts/surfaces.yaml` and the placement rules it encodes.
2. `SHELL-002` — implement the shell runtime with one registered surface and crash isolation.
3. `SHELL-003` — implement `org.openctl.Shell1` and its contract tests.
