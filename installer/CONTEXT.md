<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Context — `installer`

OS installer - guided, unattended and OEM installation for both editions.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/installer/AGENTS.md`
4. `/installer/STATUS.md`
5. `/installer/TASKS.md`

Contracts this component depends on:

- `/docs/contracts/network-status.md`
- `/docs/contracts/account-service.md`

Relevant ADRs:

- ADR-0001
- ADR-0005

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

- `core.security`
- `core.accounts`

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
