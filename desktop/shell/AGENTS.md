# Component — `desktop.shell`

The Openctl Shell runtime and the API its surfaces share.

Path: `desktop/shell` · Edition: `user` · Status: `architecture-only` · Task prefix: `SHELL`

Read first: `/AGENTS.md`, `/desktop/AGENTS.md`, `/docs/DESIGN.md`.

## Owns

- The shell runtime: process lifecycle, surface registration, startup and restart behaviour.
- The shell API (`docs/contracts/shell-api.md`) and the surface placement declaration
  (`desktop/shell/contracts/surfaces.yaml`).
- Shell-wide state: theme, adaptive quality level, reduced motion, reduced transparency,
  active window information, surface visibility.
- Arbitration between surfaces: exclusive zones, focus, and who may claim which edge.

## Does not own

- Individual surfaces. Each is its own component: `navbar`, `dock`, `launcher`,
  `notifications`, `control-center`, `lockscreen`, `workspace`.
- Compositor internals (`desktop.compositor`).
- Window placement and workspace model (`desktop.window-management`).
- Visual values (`desktop.design-system`).

## Rules for surfaces

1. A surface is an ordinary Wayland client using `wlr-layer-shell`. It never calls
   compositor-specific APIs.
2. A surface declares its placement in `contracts/surfaces.yaml`. Two surfaces may not claim
   the same edge and exclusive zone; the runtime rejects it rather than letting them fight.
3. Surfaces do not talk to each other. Shared state goes through the shell API.
4. A surface must render a safe default when the shell API returns `Unavailable`, and must
   never display stale system state as if it were current.
5. Every surface is keyboard reachable and exposes screen-reader semantics.
6. A surface respects the quality level: it may change rendering cost, never layout.

## Restart behaviour

The shell must survive a crash of any single surface. A surface that fails to start is
reported, and the rest of the shell continues. Losing the navbar must not take down the
session.

## Interfaces

Provides: `docs/contracts/shell-api.md`.
Consumes: `display-service` (outputs), `system-status` (indicator data), `session-api`
(lock, logout, inhibitors).

## Commands

```bash
./dev build desktop.shell
./dev test desktop.shell
./dev context desktop.shell.navbar
```

## Before you finish

Checklist in `/AGENTS.md` section 13, plus: if you changed the shell API or
`surfaces.yaml`, update every surface that depends on it in the same change, and say so in
the commit message.
