# Lab VMs

Last reviewed: 2026-09-12 (audit `PROX-001`)

Every VM this project owns is listed here. A VM that is not listed is **not ours**: do not
modify, snapshot, reconfigure or delete it.

## Owned by OpenctlOS

_None yet._ Creation is blocked on the memory constraint in `STATUS.md`.

Reserved id range for this project: **900–999**. The existing numbering starts at 100, so
staying high keeps our machines visually separate and makes an accidental collision unlikely.

Planned machines and their sizing are in `STATUS.md`; they become entries here the moment
they exist, together with the command that recreates them.

## Not ours — do not touch

| VM ID | Name | Type | Status at audit | Notes |
|---|---|---|---|---|
| 100 | `jellyfinmedia` | qemu | running | 85000 MB reserved, no ballooning, 24 cores, 24.5 TB disk on `MediaFileStorage`, three PCI devices passed through |

VM 100 is the reason the lab has no free memory. It is a pre-existing workload of the host's
owner. Changing its configuration — including "just enabling ballooning" — is their decision,
not ours (`/AGENTS.md` section 16).

## Record format

When we create a VM, add a block like this:

```text
### openctlos-build-x86

VM ID:         9xx
Purpose:       x86_64 image builds
Resources:     8 vCPU / 16 GB / 200 GB on local
OS:            <base image>
Disposable:    no
Recreate with: infrastructure/proxmox/scripts/<script> (definition: <path>)
Depends on:    vmbr0
Notes:         <anything a new operator must know>
```

Rules:

- `Recreate with` must be a real command, not a description of manual steps.
- Disposable test VMs are recreated per test run and hold nothing of value.
- Never record passwords, keys or tokens here; reference the variable name in `.env.example`.
