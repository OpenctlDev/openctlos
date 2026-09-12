# Component — `services.store.backend`

The Store API service: catalogue, search, metadata, entitlements.

Path: `services/store/backend` · Edition: `core` · Status: `architecture-only` · Task prefix: `STORE-BE`

Read first: `/AGENTS.md`, `/services/AGENTS.md`, `/docs/PACKAGING.md`, ADR-0003.

## Owns

- The Store API implementation and its data model.
- Catalogue ingestion, search, and metadata serving per locale and architecture.
- Entitlement checks and short-lived install tokens.
- The OpenAPI document in `services/store/contracts/openapi.yaml`, which is authoritative.

## Does not own

- The on-device client (`services.store.client`) — verification and installation happen there.
- The Store user interface (`apps.store`).
- Artifact hosting, index generation and mirrors (`services.store.repository`).
- Signing keys and custody (`packaging/signing`, `docs/SECURITY.md` section 7).
- Packaging policy, which is ADR-0003, not a backend decision.

## Rules

1. **Contract first.** Change `openapi.yaml` and the consumer expectations together; the
   contract tests in `/tests/integration/contracts/store-api/` decide disputes.
2. **Never assume a trusted client.** The device verifies the signed index and every
   artifact itself. The backend serving metadata is not a trust anchor, and no endpoint may
   require the client to skip verification.
3. **Anonymous must work.** Browsing, searching and installing free applications work with
   no Openctl Account. Account-bound behaviour is limited to entitlements and install tokens.
4. **Declared permissions must match the artifact manifest.** A mismatch is a hard failure
   surfaced to the client, not a warning.
5. **No secret in a URL, no personal data in a query string.** Tokens go in headers, and
   expire.
6. **Additive changes only within `/v1`.** Removing or reinterpreting a field means `/v2` and
   an ADR.

## Interfaces

Provides: `docs/contracts/store-api.md` (schema: `services/store/contracts/openapi.yaml`).
Consumes: `account-service` for entitlements — and must degrade to anonymous behaviour when
it is unavailable rather than failing the whole request.

## Testing

- Unit tests for the data model, search ranking and entitlement logic.
- Provider contract tests against `openapi.yaml`.
- A tampered-index test: the client must fail closed. This test lives on the client side but
  is the backend's responsibility to keep meaningful.
- Load behaviour for search, since it is the hot path.

## Operations

Deployment is not decided yet (`services/STATUS.md`). Whatever it becomes, it must be
reproducible from a definition in this repository or in `infrastructure/`, never configured
by hand.

## Commands

```bash
./dev build services.store.backend
./dev test  services.store.backend
./dev context services.store.backend
```

## Before you finish

Checklist in `/AGENTS.md` section 13, plus: if the API changed, say in the commit message
whether the change is additive and which clients you checked.
