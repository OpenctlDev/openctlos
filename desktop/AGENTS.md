# Component — `desktop`

The OpenctlOS User desktop layer: compositor, shell, design system, window management,
portals.

Path: `desktop` · Edition: `user` · Status: `architecture-only` · Task prefix: `DESK`

Read `/AGENTS.md` first, then `/docs/USER-EDITION.md` and `/docs/DESIGN.md`.

## Owns

- The composition of the desktop layer and the boundaries between its subsystems.
- Desktop-wide policy that spans subsystems: adaptive quality, theme propagation,
  accessibility behaviour, session startup order.

## Does not own

- System applications (`apps/`) — they consume the desktop, they are not part of it.
- Anything in Core. The desktop is a consumer of Core contracts.
- Server content, which must never depend on anything here (ADR-0006).

## Subsystems

| Path | Component | Owns |
|---|---|---|
| `desktop/compositor` | `desktop.compositor` | Wayland session, outputs, input, display configuration |
| `desktop/shell` | `desktop.shell` | Shell runtime, shell API, the surfaces below it |
| `desktop/design-system` | `desktop.design-system` | Every visual value: tokens, materials, motion, components |
| `desktop/window-management` | `desktop.window-management` | Placement, tiling, workspaces, window animation policy |
| `desktop/portals` | `desktop.portals` | The sanctioned path out of the application sandbox |

## Architecture rules for this layer

1. **The compositor is replaceable.** Only `desktop/compositor` knows which compositor is in
   use (ADR-0002). Shell code that imports a compositor-specific symbol is a defect.
2. **One source of visual values.** Every colour, radius, blur, shadow and duration comes
   from `desktop/design-system`. No exceptions, including "just for now".
3. **Surfaces are clients.** Shell surfaces talk to the shell API and to contracts; they do
   not talk to each other.
4. **Sandboxed applications reach the desktop only through portals.**
5. **Performance is a boundary condition**, not a later optimisation: the frame-time gate in
   `docs/TESTING.md` applies to every surface, at every adaptive quality level.
6. **Accessibility is part of done**: keyboard reachability, focus ring, screen-reader
   semantics, reduced motion and reduced transparency.

## Adaptive quality

The quality level (`automatic`, `performance`, `balanced`, `high`, `ultra`) is shell-wide
state exposed through the shell API. Dropping a level may change rendering cost only — never
layout, never behaviour, never what is on screen.

## Commands

```bash
./dev build desktop
./dev test desktop
./dev context desktop.shell.navbar
```

## Before you finish

Checklist in `/AGENTS.md` section 13, plus: if you changed rendering, record the measured
frame time at each quality level in the component's `STATUS.md`.
