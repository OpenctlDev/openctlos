# Lab VMs

Last reviewed: 2026-09-12

Every VM this project owns is listed here. A VM that is not listed is **not ours**: do not
modify, snapshot, reconfigure or delete it.

## Owned by OpenctlOS

_None yet._ The lab has not been audited (`PROX-001`) and no VM has been created.

## Record format

When a VM is created, add a row and a block like this:

```text
### openctlos-build-x86

VM ID:         <id>
Purpose:       x86_64 image builds
Resources:     <vCPU> / <RAM> / <disk> on <storage pool>
OS:            <base image>
Disposable:    no
Recreate with: infrastructure/proxmox/scripts/<script> (definition: <path>)
Depends on:    <networks, storage, other VMs>
Notes:         <anything a new operator must know>
```

Rules:

- `Recreate with` must be a real command, not a description of manual steps. If the machine
  cannot be recreated from a definition, that is an open item in `STATUS.md`, not a
  permanent state.
- Disposable test VMs are recreated per test run; they hold nothing of value.
- Never record passwords, keys or tokens here. Reference the variable name in `.env.example`
  instead.

## Existing VMs on the host that are not ours

To be filled in by the audit (`PROX-001`) with ids and names only, so that nobody
accidentally reuses an id or touches an unrelated workload. No details beyond what is needed
to avoid collisions.
