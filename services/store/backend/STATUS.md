# Status — `services.store.backend`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

The API shape is drafted in `docs/contracts/store-api.md`. No schema file, no
implementation, no deployment target.

## Working

- nothing yet

## Partial

- `store-api` contract: drafted in prose; `openapi.yaml` not written

## Broken

- nothing yet

## Blocking

- ADR-0003 is `Proposed`. The bundle format decision changes the metadata model.
- No repository layout yet (`services.store.repository`), so index generation has no target.
- Signing key custody is undecided (`docs/SECURITY.md` section 7), so the index cannot be
  signed with anything but a development key.
- Deployment target for backends is undecided (`services/STATUS.md`).

## Next

1. `STORE-BE-001` — write `openapi.yaml` from the contract and generate client types.
2. `STORE-BE-002` — data model for applications, versions, publishers and permissions.
3. `STORE-BE-003` — search endpoint with ranking and pagination, plus provider contract tests.
