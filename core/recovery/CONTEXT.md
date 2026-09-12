<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Context — `core.recovery`

Recovery environment - repair, rollback, restore, reset, reinstall, diagnostics.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/core/AGENTS.md`
4. `/core/recovery/AGENTS.md`
5. `/core/recovery/STATUS.md`
6. `/core/recovery/TASKS.md`

Contracts this component depends on:

- `/docs/contracts/update-service.md`
- `/docs/contracts/session-api.md`

Relevant ADRs:

- ADR-0004

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

- `core.update`
- `core.boot`
- `core.security`

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
