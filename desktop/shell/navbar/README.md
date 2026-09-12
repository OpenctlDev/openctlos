# navbar

The top bar of the OpenctlOS desktop: system status on one side, the active application and
the system menu trigger on the other, present on every display.

## What it does

- Shows network, audio, battery, update, cloud-sync and time state.
- Shows which application is focused.
- Opens the system menu and the control center.
- Adapts to theme, adaptive quality level, reduced motion and reduced transparency.

## What it does not do

It implements none of the systems it displays. Every value arrives through the
`system-status` contract; every placement decision comes from the shell API. That is what
lets the navbar be developed, tested and replaced on its own.

## Build and run

```bash
./dev build desktop.shell.navbar
./dev test  desktop.shell.navbar
```

Running it requires a session from `desktop/compositor`; see `desktop/shell/README.md`.

## Documentation

- `ARCHITECTURE.md` — internal shape, data flow, states, performance budget
- `AGENTS.md` — working rules
- `STATUS.md` — what works today
- `TASKS.md` — what is next
- `CONTEXT.md` — the exact reading list for a new agent
