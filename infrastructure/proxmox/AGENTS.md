# Component — `infrastructure.proxmox`

The Proxmox development lab: build hosts, disposable test VMs, networks, and the definitions
that recreate them.

Path: `infrastructure/proxmox` · Edition: `infra` · Status: `architecture-only` · Task prefix: `PROX`

Read first: `/AGENTS.md`, `/docs/BUILDING.md`, `/docs/TESTING.md`.

## Owns

- The inventory of lab VMs and networks (`VMS.md`, `NETWORK.md`).
- Scripts and definitions that create, reset and destroy lab VMs (`scripts/`).
- Snapshot and template policy for disposable test machines.

## Does not own

- Product code of any kind.
- Credentials. They live in a git-ignored `.env`; the variable names are in `.env.example`.
- Workloads on the Proxmox host that predate this project.

## Hard safety rules

1. **Never modify or delete a VM this project did not create.** Unrelated workloads share
   the host. Check `VMS.md` before acting; if a VM is not listed there as ours, leave it.
2. **Never store a credential in this repository**, including in an example command, a log
   excerpt, a script default, or a commit message.
3. **Destructive operations are confirmed explicitly** and are scripted so the blast radius
   is visible before they run.
4. **Disposable means disposable.** Test VMs are recreated from definitions; nothing of value
   lives only inside one.
5. **Reproduce, do not remember.** If you configure something by hand while exploring,
   convert it into a script or a cloud-init definition before you finish, and say so in
   `STATUS.md`.

## VM naming

```text
openctlos-build-x86      build host, x86_64
openctlos-build-arm      build host, arm64 (native builds)
openctlos-test-user-x86  disposable User edition test target
openctlos-test-server-x86 disposable Server edition test target
openctlos-test-arm       disposable arm64 test target
openctlos-package-repo   package repository and update server for the lab
openctlos-ci             CI runner
```

A VM that exists must appear in `VMS.md` with its id, purpose, resources, whether it is
disposable, and how to recreate it. A VM that is not in `VMS.md` is either not ours or is a
documentation defect.

## Resource discipline

Size VMs from measured need, not from what the host can spare. Record actual CPU, memory and
disk use in `STATUS.md` so the next person can size the next machine from evidence.

## Commands

```bash
python infrastructure/proxmox/scripts/lab.py audit                  # measured capacity, read-only
python infrastructure/proxmox/scripts/lab.py vms                    # what exists, and whose it is
python infrastructure/proxmox/scripts/lab.py vm-create <name>       # from vms/<name>.yaml
python infrastructure/proxmox/scripts/lab.py sync 101               # committed tree into a guest
python infrastructure/proxmox/scripts/lab.py guest-exec 101 "<cmd>"
python infrastructure/proxmox/scripts/lab.py publish-disk 101 <path> <name>
```

Requires `pip install paramiko pyyaml`. Guest commands tunnel through the node, because the
guest subnet is not routable from a developer machine.

**Ownership is decided by the definitions in `vms/`.** A VM with no definition there is not
ours, and every write path in `lab.py` refuses it. To add a machine, write its definition
first, then create it, then record it in `VMS.md`.

## Before you finish

Checklist in `/AGENTS.md` section 13, plus: `VMS.md` must match reality, and anything you
did by hand must be written down as a reproducible definition or marked as an open item.
