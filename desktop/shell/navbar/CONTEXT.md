# Context — `desktop.shell.navbar`

The top shell surface: status indicators, active application, system menu trigger.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/desktop/AGENTS.md`
4. `/desktop/shell/AGENTS.md`
5. `./AGENTS.md`
6. `./ARCHITECTURE.md`
7. `./STATUS.md`
8. `./TASKS.md`

Contracts:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/system-status.md`
- `/docs/contracts/display-service.md`

Relevant ADRs:

- ADR-0002 — the navbar is a layer-shell client, not a compositor plugin
- ADR-0005 — toolkit and design system

Design intent: `/docs/DESIGN.md` (materials, motion, accessibility).

Do not load unrelated subsystems. The navbar never needs the Store backend, the installer,
the server edition, or any other application's implementation. If a task seems to require
one of those, the boundary is wrong — say so instead of crossing it.
