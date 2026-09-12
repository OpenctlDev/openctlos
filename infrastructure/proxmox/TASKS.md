# Tasks — `infrastructure.proxmox`

Task ids use the prefix `PROX`.

## Active

- [ ] none

## Next

- [ ] `PROX-001` Read-only audit of the Proxmox host: CPU, memory, storage pools, networks,
      Proxmox version, existing VM ids, free id ranges — `/.tasks/PROX-001.md`
- [ ] `PROX-002` VM lifecycle scripts: create, reset, destroy, from definitions, with a
      confirmation step for anything destructive
- [ ] `PROX-003` Build host `openctlos-build-x86`, sized from the audit, documented in `VMS.md`

## Later

- [ ] `PROX-004` Disposable test targets for User and Server editions, recreated per test run
- [ ] `PROX-005` Lab package repository and update server for end-to-end update tests
- [ ] `PROX-006` ARM64 build and test capacity, native if the hardware allows
- [ ] `PROX-007` CI runner in the lab, or a documented reason to keep CI elsewhere

## Blocked

- [ ] `PROX-003` and later wait on `PROX-001`, because sizing without measurement is how a
      lab ends up unusable.
