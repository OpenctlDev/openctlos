# Lab VMs

Last reviewed: 2026-09-12 (audit `PROX-001`)

Every VM this project owns is listed here. A VM that is not listed is **not ours**: do not
modify, snapshot, reconfigure or delete it.

## Owned by OpenctlOS

### openctlos-build-x86

```text
VM ID:         101
Purpose:       x86_64 build host; the machine BUILD-001 runs on
Resources:     4 vCPU (host CPU type) / 4096 MB with ballooning down to 1024 MB / 120 GB on local
OS:            Debian 13 (trixie) generic cloud image, cloud-init provisioned
Login:         user `openctl`, SSH key only (the developer public key installed by cloud-init)
Network:       vmbr0, DHCP, tagged `openctlos`
Autostart:     no
Disposable:    no (but rebuildable: it holds no state that is not in git)
Recreate with: infrastructure/proxmox/scripts/lab.py plus the steps in PROX-003;
               scripted end to end by PROX-002
Reach it with: python infrastructure/proxmox/scripts/lab.py guest-exec 101 "<command>"
Notes:         Sized deliberately small. The node has little free memory because VM 100
               reserves 85 GB without ballooning, so this VM balloons between 1 and 4 GB and
               gives memory back under pressure. Do not raise its memory without checking
               the node first. Its address is not routable from a developer machine, which is
               why lab.py tunnels through the node.
```

### openctlos-test-core-x86

```text
VM ID:         102
Purpose:       boot the OpenctlOS Core disk image and verify identity (CORE-001)
Resources:     2 vCPU / 4096 MB / 20 GB on local, UEFI (ovmf, q35), Secure Boot off
OS:            the OpenctlOS Core disk image itself, imported from
               /var/lib/vz/template/openctlos/openctlos-core.qcow2
Login:         user `openctl`, SSH key only (injected by the disk build)
Network:       vmbr0, DHCP, tagged `openctlos`
Autostart:     no
Disposable:    yes - destroy and recreate it per test run
Recreate with: python infrastructure/proxmox/scripts/lab.py vm-create openctlos-test-core-x86
               (definition: infrastructure/proxmox/vms/openctlos-test-core-x86.yaml)
Test with:     bash tests/boot/test_core_boot.sh 102
Notes:         First booted 2026-09-12 from image digest sha256:b73c693c…; /etc/os-release
               reports OpenctlOS. Secure Boot is off, which is part of the gap recorded in
               docs/SECURITY.md section 2.
```

Reserved id range for this project: **101 and upward**, staying clear of VM 100. Further
machines planned in `STATUS.md` (test targets, package repository) are added here when they
exist, together with the command that recreates them.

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
