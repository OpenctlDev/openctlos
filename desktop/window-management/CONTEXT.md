<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Context — `desktop.window-management`

Window placement, tiling, workspace model and window animation policy.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/desktop/AGENTS.md`
4. `/desktop/window-management/AGENTS.md`
5. `/desktop/window-management/STATUS.md`
6. `/desktop/window-management/TASKS.md`

Contracts this component depends on:

- `/docs/contracts/display-service.md`
- `/docs/contracts/shell-api.md`

Relevant ADRs:

- ADR-0002

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

- `desktop.compositor`

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
