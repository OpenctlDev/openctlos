# Tasks — `services.store.backend`

Task ids use the prefix `STORE-BE`.

## Active

- [ ] none

## Next

- [ ] `STORE-BE-001` Write `services/store/contracts/openapi.yaml` from the contract and
      generate types for the client
- [ ] `STORE-BE-002` Data model: applications, versions, publishers, permissions, runtimes
- [ ] `STORE-BE-003` Search and browse endpoints with ranking, pagination and contract tests

## Later

- [ ] `STORE-BE-004` Entitlements and short-lived install tokens, degrading to anonymous
- [ ] `STORE-BE-005` Catalogue ingestion from the repository index
- [ ] `STORE-BE-006` Localised metadata and per-architecture filtering
- [ ] `STORE-BE-007` Rate limiting and abuse handling
- [ ] `STORE-BE-008` Deployment definition, once the backend deployment story is decided

## Blocked

- [ ] Everything beyond `STORE-BE-001` is shaped by ADR-0003, which is `Proposed`.
- [ ] Index signing is blocked on key custody (`docs/SECURITY.md` section 7).
