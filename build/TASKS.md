# Tasks — `build`

Task ids use the prefix `BUILD`.

## Active

- [ ] none

## Next

- [x] `BUILD-001` Core image definition that builds from a committed tree, inputs pinned by
      digest — first successful build 2026-09-12, `/.tasks/completed/BUILD-001.md`
- [ ] `BUILD-002` Deterministic build metadata so two builds of one commit produce the same
      digest, plus the twice-in-CI stability check. The build record itself already ships in
      the image; the injected build date is what breaks reproducibility.
- [ ] `BUILD-003` User and Server definitions layered on the same Core build

## Later

- [ ] `BUILD-004` ARM64 builds from the same definitions, native where possible
- [ ] `BUILD-005` Installation media (`./dev iso`)
- [ ] `BUILD-006` Changed-component detection so CI builds only what a change affects
- [ ] `BUILD-007` Development signing with clearly labelled untrusted keys
- [ ] `BUILD-008` Build-host role definition in `infrastructure/`

## Blocked

- [ ] Booting what we build (`CORE-001`) is blocked on lab memory: the node cannot run a test
      VM alongside the build host. See `infrastructure/proxmox/STATUS.md`.
- [ ] ARM64 builds (`BUILD-004`) are blocked on hardware; the lab node is x86_64 only.
