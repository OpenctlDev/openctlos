# Status — `infrastructure.proxmox`

Last reviewed: 2026-09-12
State: `architecture-only` — not yet audited

## Summary

The lab has not been audited. Credentials for a Proxmox host exist locally in a git-ignored
`.env`, but no capacity, network or VM inventory has been recorded, and this project has
created no VMs.

## Measured capacity

None recorded. `PROX-001` fills this in: CPU model and thread count, memory, storage pools
and free space, networks, Proxmox version, existing VM ids and which id ranges are free.

## VMs owned by this project

None. See `VMS.md`.

## Working

- nothing yet

## Partial

- nothing yet

## Broken

- nothing yet

## Blocking

- The audit (`PROX-001`) has not run, so build- and test-VM sizing is guesswork.
- Without the lab, `BUILD-001` has nowhere to run and `CORE-001` cannot be verified.

## Safety notes

The host runs unrelated workloads. Audit steps must be read-only. Any VM creation is a
separate, explicitly approved step, and every created VM must be recorded in `VMS.md` with
the definition that recreates it.

## Next

1. `PROX-001` — read-only audit; record capacity here and in `NETWORK.md`.
2. `PROX-002` — VM creation scripts driven by definitions, with disposable test targets.
3. `PROX-003` — build host for `BUILD-001`.
