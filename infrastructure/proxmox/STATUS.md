# Status — `infrastructure.proxmox`

Last reviewed: 2026-10-03
State: `active` — build host and Core test VM running

## Summary

The lab host was audited read-only on 2026-09-12 (`PROX-001`). It is a single Proxmox node
with plenty of CPU and storage and **almost no free memory**: one pre-existing workload holds
85 GB of the node's 94 GB, and it is not ours to change.

Rather than touch that workload, the lab now runs its own machine: **VM 101,
`openctlos-build-x86`**, sized small and ballooned so it gives memory back under pressure
(`PROX-003`). It is a Debian 13 cloud image provisioned by cloud-init, reachable through
`infrastructure/proxmox/scripts/lab.py`.

Access is over the tailnet; credentials live in a git-ignored `.env`.

## Measured capacity

| | |
|---|---|
| Node | `proxmox-debian` (single node, no cluster) |
| Proxmox VE | 9.2.5 (kernel 7.0.14-8-pve) |
| CPU | Intel Core i9-10920X, 1 socket, 12 cores, 24 threads |
| Memory | 94.0 GB total, 86.1 GB used, **3.4 GB free** |
| Swap | 94.1 GB, unused |
| Storage `local` (dir) | 1738 GB total, **1638 GB free** — images, ISO, backups, templates |
| Storage `MediaFileStorage` (dir) | 24.1 TB total, **22.5 TB free** — images, ISO, backups |
| Uptime at audit | 20 days, load average ~1.3 |

## Networks

See `NETWORK.md`. One active bridge (`vmbr0`) on the wired interface; two further interfaces
present and unused.

## VM inventory

See `VMS.md`. One VM exists (id 100) and it is **not ours**. VM ids 101 and upward are free;
this project will use 900–999 to stay clear of the existing numbering.

## Working

- API and SSH access to the node from a developer machine over the tailnet.
- `openctlos-build-x86` (VM 101): Debian 13, 4 vCPU, 8 GB (ballooning off), 120 GB disk.
  Builds both the OCI image and the bootable disk image.
- `openctlos-test-core-x86` (VM 102): boots the OpenctlOS Core disk image over UEFI.
- `lab.py vm-create` builds either from its definition in `vms/`; `publish-disk` moves a
  built disk from the build host to the node over the lab bridge.
- `lab.py` reaches the guest by tunnelling through the node, because the guest subnet is not
  routable from a developer machine.
- Storage capacity is ample for images, ISOs and several disposable test VMs.
- CPU capacity is sufficient: 24 threads, and the existing workload's CPU allocation is
  time-shared rather than pinned.

## Partial

- `scripts/lab.py` covers audit, VM listing, node and guest commands, tree sync, disk
  publishing and VM creation from definitions. Destroying and recreating a disposable test
  VM per run is not scripted yet.
- `lab.py sync` writes the full source commit and its commit time
  (`.openctl-source-commit`, `.openctl-source-epoch`) into the synced tree. The build
  reads them to stay reproducible outside a git work tree (`BUILD-002`). A tree synced
  before this change builds with `build_date=unknown` until it is synced again.
- Certificate verification is still disabled when talking to the API (`PROX-002`).

## Broken

- nothing

## Blocking

1. **Memory — resolved 2026-09-12.** VM 100's allocation was reduced by its owner; the node
   now reports about 15.6 GB free. The build host runs with 8 GB and the test VM with 4 GB.
   VM 100 remains not ours to change.
2. **No ARM64 capacity.** The node is x86_64 only. ARM64 builds will need emulation (slow) or
   separate hardware; recorded as a constraint in `docs/ARM.md`.
3. **TLS verification.** The audit used the node's self-signed certificate without
   verification, over the tailnet. Before any automation is written, pin the certificate
   fingerprint or install a trusted certificate (`PROX-002`).

## Sizing recommendation

Once memory is available:

| VM | vCPU | RAM | Disk | Storage | Disposable |
|---|---|---|---|---|---|
| `openctlos-build-x86` | 8 | 16 GB | 200 GB | `local` | no |
| `openctlos-test-user-x86` | 4 | 8 GB | 64 GB | `local` | yes |
| `openctlos-test-server-x86` | 2 | 4 GB | 32 GB | `local` | yes |
| `openctlos-package-repo` | 2 | 4 GB | 100 GB | `local` | no |

Total: 32 GB of RAM if all four run at once; 20 GB if the test targets run one at a time,
which is the normal case. Disk comes from `local`, which has 1.6 TB free.

## Next

1. `PROX-002` — pin the API certificate instead of disabling verification, and script the
   destroy/recreate cycle for disposable test VMs.
2. `PROX-008` — isolated lab bridge, so test VMs cannot reach the LAN or the internet.
3. `PROX-005` — lab package repository and update server, for end-to-end update tests.
