# Tasks — `build`

Task ids use the prefix `BUILD`.

## Active

- [ ] none

## Next

- [ ] `BUILD-001` Core image definition that builds from a clean clone, inputs pinned by
      digest — `/.tasks/BUILD-001.md`
- [ ] `BUILD-002` Build record inside the image (base digest, component and toolchain
      versions) plus a digest-stability check run twice in CI
- [ ] `BUILD-003` User and Server definitions layered on the same Core build

## Later

- [ ] `BUILD-004` ARM64 builds from the same definitions, native where possible
- [ ] `BUILD-005` Installation media (`./dev iso`)
- [ ] `BUILD-006` Changed-component detection so CI builds only what a change affects
- [ ] `BUILD-007` Development signing with clearly labelled untrusted keys
- [ ] `BUILD-008` Build-host role definition in `infrastructure/`

## Blocked

- [ ] `BUILD-001` is gated on ADR-0001's base choice; it is also the experiment that lets
      ADR-0001 be accepted, so it is written to be cheap to redo against the fallback base.
