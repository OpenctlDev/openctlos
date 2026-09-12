# Component — `desktop.shell.navbar`

The top-level desktop navigation surface.

Path: `desktop/shell/navbar` · Edition: `user` · Status: `architecture-only` · Task prefix: `NAV`

Read first: `/AGENTS.md`, `/desktop/AGENTS.md`, `/desktop/shell/AGENTS.md`.

## Owns

- The navbar surface: layout, per-output placement, exclusive zone, show and hide behaviour.
- Presentation of status indicators: network, audio, battery, updates, cloud sync, time.
- The active application title and the system menu trigger.
- Quick shell actions that live on the navbar.

## Does not own

- Wi-Fi, Bluetooth, audio, battery or update implementations. The navbar **reads** them
  through `system-status` and never talks to those subsystems directly.
- The control center panel a tile opens (`desktop.shell.control-center`).
- Notification storage or policy (`desktop.shell.notifications`).
- Compositor rendering (`desktop.compositor`) and output configuration
  (`display-service` is read-only here).
- Visual values. Every colour, spacing, radius, blur and duration comes from
  `desktop.design-system`.

## Interfaces

Consumes:

- `/docs/contracts/shell-api.md` — placement, theme, quality level, active window
- `/docs/contracts/system-status.md` — indicator data
- `/docs/contracts/display-service.md` — outputs, for per-display instances

Provides: nothing. The navbar is a leaf surface. If another component needs something from
it, that is a design smell — raise it rather than adding an interface here.

## Rules

1. **One instance per output.** Placement comes from the shell API; the navbar does not
   guess geometry, and it handles hotplug without a restart.
2. **Never block the frame.** Indicator updates are event-driven; no polling, no synchronous
   I/O in a paint path.
3. **Unknown is a state.** When `system-status` is unavailable or a section reports
   `available: false`, the indicator renders an explicit unknown state. Stale values must
   never be shown as current.
4. **Text from elsewhere is untrusted.** Window titles and application names are plain text:
   no markup interpretation, and elide rather than expand the layout.
5. **Quality level changes cost, not layout.** Blur may drop; positions may not move.
6. **Keyboard and screen reader first-class.** Every indicator is reachable and labelled.

## Structure

```text
src/        surface implementation and indicators
tests/      unit tests, including unknown-state and hotplug cases
assets/     surface-specific assets, if any (icons come from the design system)
docs/       component documentation beyond ARCHITECTURE.md
```

## Commands

```bash
./dev build desktop.shell.navbar
./dev test  desktop.shell.navbar
./dev context desktop.shell.navbar
```

## Before you finish

Checklist in `/AGENTS.md` section 13, plus: record measured frame time at `Balanced` on the
low-end reference target in `STATUS.md` if you touched rendering.
