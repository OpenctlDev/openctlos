# Context — `desktop`

The User edition's desktop layer.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/desktop/AGENTS.md`
4. `/desktop/STATUS.md`
5. `/desktop/TASKS.md`

Then the subsystem you are working on, through its own `CONTEXT.md`:

```text
desktop/compositor  desktop/shell  desktop/design-system
desktop/window-management  desktop/portals
```

Design and product context:

- `/docs/DESIGN.md` — the design language
- `/docs/USER-EDITION.md` — what the edition promises

Contracts the desktop layer depends on:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/system-status.md`
- `/docs/contracts/session-api.md`

Relevant ADRs:

- ADR-0002 — compositor and desktop architecture
- ADR-0005 — GUI toolkit and design system
- ADR-0006 — shared-core model, which forbids Server depending on anything here

Do not read Core implementation, the Store backend or the installer for desktop work.
