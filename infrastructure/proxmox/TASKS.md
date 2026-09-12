# Tasks — `infrastructure.proxmox`

Task ids use the prefix `PROX`.

## Active

- [ ] none

## Next

- [x] `PROX-001` Read-only audit of the Proxmox host — done 2026-09-12,
      `/.tasks/completed/PROX-001.md`; results in `STATUS.md`, `VMS.md`, `NETWORK.md`
- [ ] `PROX-002` VM lifecycle scripts: create, reset, destroy, from definitions, with a
      confirmation step for anything destructive, and certificate verification fixed
      (the audit had to disable it)
- [ ] `PROX-008` Isolated lab bridge `vmbr1` on the unused `enp6s0`, so test VMs cannot
      reach the LAN or the internet
- [ ] `PROX-003` Build host `openctlos-build-x86`, sized from the audit, documented in `VMS.md`

## Later

- [ ] `PROX-004` Disposable test targets for User and Server editions, recreated per test run
- [ ] `PROX-005` Lab package repository and update server for end-to-end update tests
- [ ] `PROX-006` ARM64 build and test capacity, native if the hardware allows
- [ ] `PROX-007` CI runner in the lab, or a documented reason to keep CI elsewhere

## Blocked

- [ ] `PROX-003` and every VM we would create are blocked on host memory: 3.4 GB was free at
      audit time because VM 100 reserves 85000 MB without ballooning. VM 100 is not ours to
      change; the host's owner decides. See `STATUS.md`.
- [ ] ARM64 lab capacity (`PROX-006`) is blocked on hardware: the node is x86_64 only.
