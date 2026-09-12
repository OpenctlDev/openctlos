# Status — `desktop.shell.navbar`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

Design is written (`ARCHITECTURE.md`); no code exists. The navbar is the first surface to be
built once a session and design tokens exist, because it exercises the whole stack: layer
shell, shell API, system status, design system, multi-monitor.

## Working

- nothing yet

## Partial

- nothing yet

## Broken

- nothing yet

## Blocking

- `COMP-001` — no graphical session to render into.
- `DS-001` — no design tokens; hard-coding values is not allowed, even temporarily.
- `SHELL-001`/`SHELL-003` — no surface placement declaration and no shell API implementation.
- `system-status` has no provider yet, so indicators have nothing to read.

## Measurements

None. First numbers to produce: frame time at `Balanced` on the low-end reference target,
and idle CPU with the clock running.

## Open design questions

See `ARCHITECTURE.md` section "Open design questions": system menu trigger on every output,
title behaviour across outputs, indicator overflow on narrow outputs.

## Next

1. `NAV-001` — a navbar surface that renders on one output with the clock only.
2. `NAV-002` — indicators driven by `system-status`, including the unknown state.
3. `NAV-003` — per-output instances with hotplug.
