<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Context — `desktop.portals`

XDG portal implementations - the only sanctioned path out of the application sandbox.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/desktop/AGENTS.md`
4. `/desktop/portals/AGENTS.md`
5. `/desktop/portals/STATUS.md`
6. `/desktop/portals/TASKS.md`

Contracts this component depends on:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/notification-service.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/session-api.md`

Relevant ADRs:

- ADR-0003

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

- `desktop.shell`
- `desktop.design-system`
- `core.security`

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
