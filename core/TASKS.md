# Tasks — `core`

Task ids use the prefix `CORE`. Subsystems use their own prefixes (`BOOT`, `BASE`, `HW`,
`NET`, `SEC`, `ACCT`, `UPDATE`, `RECOV`, `OCTL`).

## Active

- [ ] none

## Next

- [x] `BUILD-001` Core image builds from a committed definition — done 2026-09-12,
      `/.tasks/completed/BUILD-001.md` (owned by `build`, listed here because everything
      below depended on it)
- [x] `CORE-001` Core image boots unattended and identifies itself — done 2026-09-12,
      `/.tasks/completed/CORE-001.md`
- [ ] `CORE-002` Network and first user come from the image definition, not from the
      disk-build customisation, including working non-interactive `sudo`
- [ ] `CORE-003` Stage a second image and roll back to the first, proving the deployment model

## Later

- [ ] `CORE-004` Edition profiles: express the User/Server differences without forking Core
- [ ] `CORE-005` Core-only build gate in CI — fail if desktop or server content is pulled in
- [ ] `CORE-006` ARM64 Core image from the same definitions

## Blocked

- [ ] Everything downstream of ADR-0001, which stays `Proposed` until `BUILD-001` and
      `CORE-001`…`CORE-003` provide evidence. That is the point of those four tasks.
