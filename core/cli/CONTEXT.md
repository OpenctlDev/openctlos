<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Context — `core.cli`

octl, the unified management CLI for both editions.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/core/AGENTS.md`
4. `/core/cli/AGENTS.md`
5. `/core/cli/STATUS.md`
6. `/core/cli/TASKS.md`

Contracts this component depends on:

- `/docs/contracts/update-service.md`
- `/docs/contracts/system-status.md`
- `/docs/contracts/network-status.md`
- `/docs/contracts/display-service.md`
- `/docs/contracts/store-api.md`
- `/docs/contracts/account-service.md`
- `/docs/contracts/cloud-drive.md`
- `/docs/contracts/session-api.md`

Relevant ADRs:

- ADR-0006

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

- `core.update`
- `core.base`
- `core.networking`

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
