# Tasks — `desktop.shell.navbar`

Task ids use the prefix `NAV`. Substantial tasks get a file in `/.tasks/`.

## Active

- [ ] none

## Next

- [ ] `NAV-001` Minimal navbar surface: layer-shell placement on one output, clock only,
      tokens from the design system, frame time measured — `/.tasks/NAV-001.md`
- [ ] `NAV-002` Indicators driven by `system-status`: network, audio, battery, updates, with
      an explicit unknown state for each
- [ ] `NAV-003` Per-output instances and hotplug, driven by `display-service`

## Later

- [ ] `NAV-004` Active application title, elided, plain text only
- [ ] `NAV-005` System menu trigger and control center hand-off
- [ ] `NAV-006` Indicator overflow behaviour on narrow outputs
- [ ] `NAV-007` Accessibility pass: keyboard traversal, focus ring, screen-reader labels
- [ ] `NAV-008` Quality-level response: material downgrade without layout change

## Blocked

- [ ] `NAV-001` is blocked by `COMP-001` (session), `DS-001` (tokens) and `SHELL-003`
      (shell API).
- [ ] `NAV-002` is additionally blocked by the `system-status` provider in `core.base`.
