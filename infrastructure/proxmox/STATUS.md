# Status — `infrastructure.proxmox`

Last reviewed: 2026-09-12
State: `active` — audited, build host running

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
- `openctlos-build-x86` (VM 101) runs Debian 13 with 4 vCPU, 120 GB disk and ballooned memory.
- `lab.py` reaches the guest by tunnelling through the node, because the guest subnet is not
  routable from a developer machine.
- Storage capacity is ample for images, ISOs and several disposable test VMs.
- CPU capacity is sufficient: 24 threads, and the existing workload's CPU allocation is
  time-shared rather than pinned.

## Partial

- `scripts/lab.py` covers audit, VM listing and command execution on the node and in our
  guests. VM creation itself is still manual: `PROX-002` turns the `PROX-003` steps into a
  definition-driven script.
- Memory for the build host comes from ballooning headroom, not from spare capacity. It works,
  but a second concurrent test VM will not fit until the node has more free memory.

## Broken

- nothing

## Blocking

1. **Memory.** 3.4 GB was free at audit time: VM 100 reserves 85000 MB with no ballooning.
   The build host works within that (1–4 GB, ballooned), but it is tight, and disposable
   test VMs for `CORE-001` still need roughly 4–8 GB each. Until the owner enables ballooning
   on VM 100, lowers its allocation, or adds RAM, system and boot tests cannot run alongside
   the build host. **Do not change VM 100** — it is an unrelated workload.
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

1. `PROX-002` — turn the build-host creation into a definition-driven script, and fix
   certificate verification while doing it.
2. Resolve the memory constraint with the host's owner, so that test VMs can run
   (blocks `CORE-001`, not `BUILD-001`).
3. `PROX-008` — isolated lab bridge, so test VMs cannot reach the LAN or the internet.
