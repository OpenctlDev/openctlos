# Status — `infrastructure.proxmox`

Last reviewed: 2026-09-12
State: `architecture-only` — audited, no OpenctlOS VMs yet

## Summary

The lab host was audited read-only on 2026-09-12 (`PROX-001`). It is a single Proxmox node
with plenty of CPU and storage and **almost no free memory**: one pre-existing workload holds
85 GB of the node's 94 GB. Build and test VMs cannot be created until that is resolved, and
resolving it is the owner's decision, not ours — the workload is not ours to change.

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

- API access to the node works from a developer machine over the tailnet.
- Storage capacity is ample for images, ISOs and several disposable test VMs.
- CPU capacity is sufficient: 24 threads, and the existing workload's CPU allocation is
  time-shared rather than pinned.

## Partial

- Nothing is automated yet: the audit was done by hand through the API, not by a script in
  `scripts/` (`PROX-002`).

## Broken

- nothing

## Blocking

1. **Memory.** 3.4 GB free. VM 100 is configured with 85000 MB and no ballooning, so the
   memory is reserved whether or not it is in use (it was using 75.9 GB at audit time). A
   build host needs roughly 8–16 GB and each disposable test VM 4–8 GB. Until the owner
   enables ballooning on VM 100, lowers its allocation, or adds RAM, the lab cannot host
   OpenctlOS VMs. **Do not change VM 100** — it is an unrelated workload.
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

1. Resolve the memory constraint with the host's owner (blocking, not a task we can do).
2. `PROX-002` — VM lifecycle scripts, with certificate verification fixed.
3. `PROX-003` — create `openctlos-build-x86` so that `BUILD-001` has somewhere to run.
