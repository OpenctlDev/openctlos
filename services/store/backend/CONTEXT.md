# Context — `services.store.backend`

The Store API service. You should not need the Store UI, the client, the desktop, or the
installer to work here.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/services/AGENTS.md`
4. `/services/store/AGENTS.md`
5. `./AGENTS.md`
6. `./STATUS.md`
7. `./TASKS.md`

The interface you implement:

- `/docs/contracts/store-api.md` — explanation
- `services/store/contracts/openapi.yaml` — authoritative schema

Policy that constrains it:

- `/docs/PACKAGING.md` — system content versus applications, repository trust
- `/docs/adr/ADR-0003-application-packaging.md` — why the split exists
- `/docs/SECURITY.md` sections 4 and 7 — signing and custody

Neighbours (only if your task crosses the boundary):

- `services.store.client` — verification and installation on the device
- `services.store.repository` — index generation and artifact hosting
- `services.account` — entitlements

Do not read `apps/store`, `desktop/` or `core/` for backend work.
