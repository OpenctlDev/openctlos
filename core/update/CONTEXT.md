# Context — `core.update`

Transactional image updates with verification, health checks and automatic rollback.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/core/AGENTS.md`
4. `/core/update/AGENTS.md`
5. `/core/update/STATUS.md`
6. `/core/update/TASKS.md`

Then, for the design itself:

- `/docs/UPDATES.md` — the model in prose
- `/docs/adr/ADR-0004-update-architecture.md` — why it is that model
- `/docs/contracts/update-service.md` — the interface you must satisfy

Contracts:

- provides `/docs/contracts/update-service.md`
- depends on boot-entry management (`core.boot`) and verification primitives (`core.security`)

Relevant ADRs:

- ADR-0004 — update architecture
- ADR-0001 — base distribution and image model, which supplies deployments

Neighbours (read only if your task crosses the boundary):

- `core.boot`, `core.security`, `core.recovery`, `apps.updater`, `core.cli`

Do not read the desktop, the Store or the installer for update work.
