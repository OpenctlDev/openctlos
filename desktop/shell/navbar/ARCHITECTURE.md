# Navbar Architecture

Last reviewed: 2026-09-12
Status: design, no implementation.

## Position in the system

```text
desktop.compositor          Wayland, wlr-layer-shell, outputs
        ↑ layer-shell surface
desktop.shell (runtime)     placement arbitration, shell-wide state
        ↑ org.openctl.Shell1
navbar                      this component
        ↑ reads
system-status               network, audio, battery, updates, cloud, time
design-system               tokens, materials, motion, icons, components
```

The navbar is a leaf: everything flows into it, nothing depends on it.

## Internal shape

```text
surface controller      one per output; owns placement, visibility, exclusive zone
indicator host          ordered slots; each indicator is independent
indicators              network, audio, battery, updates, cloud, clock, custom
title element           active application name, elided
system menu trigger     opens the shell menu; does not own the menu
```

Rules that fall out of this shape:

- An indicator owns its own data subscription and its own unknown state. One failing
  indicator must not blank the navbar.
- The indicator host owns ordering and spacing; indicators do not position themselves.
- The surface controller is the only part that talks to the shell API for placement.

## Data flow

```text
system-status.Changed(section)
    → indicator for that section updates its model
    → property change
    → declarative UI updates
```

No polling. No indicator performs I/O in a paint path. An indicator that needs an expensive
value caches it and refreshes on the change signal.

## Multi-monitor

One navbar instance per enabled output. The primary output is the only one that shows
elements declared primary-only (for example the system menu trigger, pending a design
decision recorded in `TASKS.md`). Hotplug adds or removes an instance without restarting the
shell, which is `NAV-003`.

## States

```text
normal          full surface, indicators live
degraded        shell API or system-status unavailable: clock from the local system,
                indicators explicitly unknown, no interaction that would fail silently
hidden          a fullscreen client requested exclusivity; surface hidden, no exclusive zone
locked          session locked: the lockscreen owns the screen; navbar is not shown
```

## Performance budget

The navbar is always on screen, so its cost is permanent. Budget: no periodic work above 1 Hz
except the clock, no allocation in the paint path, and no blur beyond the `chrome` material.
Measured frame time belongs in `STATUS.md`.

## Open design questions

- Whether the system menu trigger appears on every output or only the primary one.
- Whether the active application title is shown when the focused window is on another output.
- Indicator overflow behaviour on narrow outputs.

These are recorded here rather than decided implicitly; each becomes a `NAV` task.
