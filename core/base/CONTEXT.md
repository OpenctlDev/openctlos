<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Context — `core.base`

Init, filesystem layout, system identity, audio stack and the status aggregator.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/core/AGENTS.md`
4. `/core/base/AGENTS.md`
5. `/core/base/STATUS.md`
6. `/core/base/TASKS.md`

Contracts this component depends on:

- `/docs/contracts/network-status.md`
- `/docs/contracts/battery-status.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/update-service.md`

Relevant ADRs:

- ADR-0001
- ADR-0006

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

- `core.hardware`
- `core.networking`

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
