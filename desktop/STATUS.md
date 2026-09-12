# Status — `desktop`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

No implementation. The layer's boundaries, the shell API and display service contracts, and
the design language are documented. Nothing renders yet.

## Working

- nothing yet

## Partial

- `shell-api` and `display-service` contracts: drafted, unimplemented, untested

## Broken

- nothing yet

## Blocking

- ADR-0002 (compositor) is `Proposed`. Until its gate runs, shell work beyond the design
  system is an experiment.
- ADR-0005 (toolkit) is `Proposed`, gated on a measured layer-shell surface.
- There is no Core image to start a session on (`BUILD-001`, `CORE-001`).

## Subsystem status

| Subsystem | State |
|---|---|
| `desktop.compositor` | architecture-only |
| `desktop.design-system` | architecture-only |
| `desktop.shell` | architecture-only |
| `desktop.shell.navbar` | architecture-only |
| other shell surfaces | planned |
| `desktop.window-management` | planned |
| `desktop.portals` | planned |

## Measurements

No frame timing recorded yet. The first number to produce is a layer-shell surface at
`Balanced` on the low-end reference target (`docs/TESTING.md` section 6).

## Next

1. `DS-001` — define and export the token set.
2. `COMP-001` — start a session with the candidate compositor, no upstream shell.
3. `NAV-001` — first navbar surface on that session, measured.
