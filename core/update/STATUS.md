# Status — `core.update`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

The model and the interface are designed; no implementation exists. The contract
(`docs/contracts/update-service.md`) is deliberately mechanism-neutral so that it survives
the ADR-0001 fallback.

## Working

- nothing yet

## Partial

- `update-service` contract: drafted, not implemented, no contract tests yet

## Broken

- nothing yet

## Blocking

- ADR-0001 is `Proposed`; deployment management comes from the base, so the implementation
  cannot start before the boot experiment (`BUILD-001`, `CORE-001`…`CORE-003`).
- Signing key custody is undecided (`docs/SECURITY.md` section 7), so end-to-end verification
  can only be exercised with development keys.

## Rollback guarantee

Not yet demonstrated. `CORE-003` is the first evidence; `UPDATE-004` makes it automatic.

## Next

1. `UPDATE-001` — implement the state machine with no I/O, fully unit-tested.
2. `UPDATE-002` — implement verification against development keys, failing closed.
3. `UPDATE-003` — implement staging and boot-entry switching through `core.boot`.
4. `UPDATE-004` — health checks and automatic rollback, with the deliberately broken update
   system test.
