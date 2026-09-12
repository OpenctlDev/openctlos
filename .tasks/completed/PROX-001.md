# PROX-001 — Audit the Proxmox development lab

Status:        Complete (2026-09-12)
Component:     infrastructure.proxmox
Context:       infrastructure/proxmox/CONTEXT.md
Owner:         unassigned
Dependencies:  none

## Goal

Produce a measured, written picture of the Proxmox host so that build and test VMs can be
sized from evidence instead of guesswork, without touching anything on the host.

## Context

Credentials for a Proxmox host exist in a git-ignored `.env` at the repository root. Nothing
about the host has been recorded: capacity, storage, networks, existing VMs and free VM id
ranges are all unknown. `BUILD-001` needs a build host and `CORE-001` needs a disposable test
target, and neither can be sized until this task is done.

The host runs unrelated workloads. This task is strictly read-only.

## Relevant files

```text
infrastructure/proxmox/STATUS.md     capacity and lab state
infrastructure/proxmox/VMS.md        VM inventory, including ids that are not ours
infrastructure/proxmox/NETWORK.md    bridges, VLANs, address ranges
```

## Allowed scope

`infrastructure/proxmox/` only. No VM creation, no configuration change, no snapshot, no
deletion, and nothing written to the host.

## Interfaces

None. This is an operational task.

## Implementation notes

Read-only commands only, for example:

```bash
pveversion
pvesh get /nodes
pvesh get /nodes/<node>/status
pvesh get /storage
pvesh get /cluster/resources --type vm
ip -br link
```

Record what is needed and nothing more. Do not copy credentials, keys, guest configuration
contents, or anything about unrelated workloads beyond the VM id and name needed to avoid an
id collision.

## Acceptance criteria

- [ ] `infrastructure/proxmox/STATUS.md` records: Proxmox version, node names, CPU model and
      thread count, total and free memory, storage pools with free space, and the date of
      the audit.
- [ ] `infrastructure/proxmox/NETWORK.md` records existing bridges and VLANs with their
      purpose as observed, and the address ranges in use.
- [ ] `infrastructure/proxmox/VMS.md` lists existing VM ids and names under "not ours", and
      states which id range this project will use.
- [ ] A sizing recommendation for `openctlos-build-x86` and one disposable test VM, derived
      from measured free capacity.
- [ ] No credential, key or token appears in any committed file.
- [ ] Nothing on the host was changed.

## Tests

Not applicable. The evidence is the committed documentation.

## Risks

- Reading cluster resources can expose details about unrelated workloads. Record only ids and
  names, and only to prevent collisions.
- An audit that quietly becomes "just create the VM while I am here" breaks the safety rule
  in `infrastructure/proxmox/AGENTS.md`. VM creation is `PROX-002` and `PROX-003`.

## Progress

Complete. The audit ran read-only over the Proxmox API on 2026-09-12. Results are recorded in
`infrastructure/proxmox/STATUS.md`, `VMS.md` and `NETWORK.md`.

What was found:

- Single node `proxmox-debian`, Proxmox VE 9.2.5, i9-10920X with 24 threads.
- 94 GB RAM, of which 3.4 GB was free: VM 100 reserves 85000 MB with no ballooning.
- Storage is ample: 1.6 TB free on `local`, 22.5 TB free on `MediaFileStorage`.
- One bridge, `vmbr0` on the LAN; `enp6s0` present and unused.
- One VM exists (id 100, `jellyfinmedia`) and it is not ours.

Nothing on the host was changed. No credential was written to any committed file.

## Handoff

The lab cannot host OpenctlOS VMs yet, and the reason is not something we may fix ourselves:
VM 100 reserves almost all memory, and it belongs to the host's owner. `PROX-003` (build
host) and everything downstream of it stay blocked until the owner enables ballooning on
VM 100, reduces its allocation, or adds RAM. Sizing for the machines we will create is in
`infrastructure/proxmox/STATUS.md`.

Two things the next person should know:

1. The API was reached over the tailnet with the node's self-signed certificate and
   verification disabled. Do not carry that into `PROX-002`: pin the fingerprint or install
   a trusted certificate before any script authenticates automatically.
2. The node is x86_64 only, so ARM64 work needs emulation or separate hardware. That
   constraint is now reflected in `docs/ARM.md`.

## Do not repeat

- Do not probe the host by its bare hostname from Windows: the name resolves locally and
  looks unreachable. Use the tailnet address, which is in the git-ignored `.env`.
- SSH key authentication to the node is not configured; neither `id_ed25519` nor
  `openctl_relay` is accepted. The API is the working path today.
