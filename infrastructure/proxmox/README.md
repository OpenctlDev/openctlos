# infrastructure.proxmox

The Proxmox environment used as an isolated development laboratory: build hosts, package and
update servers for testing, and disposable VMs that boot OpenctlOS images.

## Why it exists

An operating system cannot be tested on the machine that builds it. Every system, boot and
desktop test needs a real machine that can be destroyed and recreated, which is exactly what
the lab provides.

## What is documented here

```text
STATUS.md    measured host capacity and the current lab state
VMS.md       every VM this project owns: id, purpose, resources, how to recreate it
NETWORK.md   lab networks, isolation and addressing
scripts/     definitions that create, reset and destroy lab VMs
```

## Two rules

1. Unrelated workloads share this host. Never touch a VM that is not listed in `VMS.md` as
   ours.
2. Credentials never enter this repository. They live in a git-ignored `.env`; the variable
   names are documented in `.env.example`.

## Working on it

Start with `CONTEXT.md`, and read the safety rules in `AGENTS.md` before running anything
that changes state.
