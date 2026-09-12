# PROX-001 — Audit the Proxmox development lab

Status:        Not started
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

Not started.

## Handoff

Nothing to hand off yet.
