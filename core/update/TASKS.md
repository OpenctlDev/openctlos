# Tasks — `core.update`

Task ids use the prefix `UPDATE`.

## Active

- [ ] none

## Next

- [ ] `UPDATE-001` State machine, pure logic, every invalid transition covered by tests
- [ ] `UPDATE-002` Artifact verification: signature, digest, fail-closed, development keys
- [ ] `UPDATE-003` Staging and boot-entry switching through `core.boot`
- [ ] `UPDATE-004` Health checks and automatic rollback, plus the broken-update system test

## Later

- [ ] `UPDATE-005` Channels and automatic-update policy, including the Server reboot window
- [ ] `UPDATE-006` Offline apply from signed local media
- [ ] `UPDATE-007` Pinning to an image digest for fleets
- [ ] `UPDATE-008` Deployment retention policy and its disk budget
- [ ] `UPDATE-009` Delta transfer for large images on slow links

## Blocked

- [ ] `UPDATE-003` and later are blocked until `BUILD-001` and `CORE-001`…`CORE-003` prove the deployment
      model and ADR-0001 is accepted.
- [ ] Production-key verification is blocked on key custody (`docs/SECURITY.md` section 7).
