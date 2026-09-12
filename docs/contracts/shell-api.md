# Contract — Shell API

Status: Draft
Last reviewed: 2026-09-12

## Purpose

The shared surface every Openctl Shell component uses to place itself on screen, learn about
the session, and cooperate with other shell surfaces. It exists so that shell surfaces do not
depend on compositor internals (ADR-0002).

## Provider

`desktop.shell` (the shell runtime), backed by `desktop.compositor` for the Wayland parts.

## Consumers

`desktop.shell.navbar`, `.dock`, `.launcher`, `.notifications`, `.control-center`,
`.lockscreen`, `.workspace`.

## Transport

- Wayland `wlr-layer-shell` for surface placement, anchoring, exclusive zones and keyboard
  interactivity.
- D-Bus (`org.openctl.Shell1`) for shell-wide state and coordination.

## API / schema

D-Bus interface definition: `desktop/shell/contracts/org.openctl.Shell1.xml`.

```text
Properties
  QualityLevel      s   automatic|performance|balanced|high|ultra
  Theme             s   light|dark
  ReducedMotion     b
  ReducedTransparency b
  ActiveWindowTitle s
  ActiveWindowAppId s
  ShellVisible      b   false while a fullscreen client requests exclusivity

Methods
  RequestFocus(surface: s) -> ()
  RequestExclusiveZone(surface: s, edge: s, size: u) -> ()
  ToggleSurface(surface: s) -> ()        launcher, control center, notification centre
  Announce(text: s, priority: s) -> ()   accessibility announcement

Signals
  SurfaceToggled(surface: s, visible: b)
  QualityLevelChanged(level: s)
  ThemeChanged(theme: s)
```

Layer placement per surface (layer, anchor, exclusive zone, keyboard mode) is declared in
`desktop/shell/contracts/surfaces.yaml` so that two surfaces cannot silently claim the same
edge.

## Inputs

Surface identity, requested placement, focus and visibility requests, accessibility
announcements.

## Outputs

Session-wide presentation state (theme, quality level, motion and transparency preferences),
active window information, surface visibility events.

## Errors

```text
InvalidSurface        unknown surface identity
PlacementConflict     requested edge and exclusive zone conflict with a declared surface
NotPermitted          caller is not a shell surface
Unavailable           shell runtime not running
```

Errors are returned, never silently ignored. A surface that receives `Unavailable` must render
in a safe default state rather than exiting.

## Versioning

Interface name carries the major version (`org.openctl.Shell1`). Adding properties, methods or
signals is additive. Removing or changing semantics means `Shell2` plus an ADR.

## Security model

Only processes in the shell session may call the interface; the compositor authenticates
clients before exposing layer-shell privileges. Sandboxed applications never talk to this
contract; they use portals (`desktop/portals`).

## Compatibility guarantees

- Property semantics do not change within a major version.
- A consumer that ignores unknown properties keeps working.
- `surfaces.yaml` is versioned with the contract; adding a surface is additive, changing an
  existing surface's edge is breaking.

## Tests

`/tests/integration/contracts/shell-api/`
