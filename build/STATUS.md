# Status — `build`

Last reviewed: 2026-09-12
State: `architecture-only`

## Summary

No build system yet. The model is documented (`docs/BUILDING.md`) and the directory layout
is fixed, but no definition produces an image. This is the single biggest blocker in the
project: nothing downstream can be tested without it.

## Working

- nothing yet

## Partial

- `./dev image` exists as a command surface that exits non-zero and names `BUILD-001`

## Broken

- nothing yet

## Blocking

- ADR-0001 is `Proposed`; the base image and the build mechanism come from it.
- No build host: the lab was audited (`PROX-001`) and has 3.4 GB of free memory, so
  `openctlos-build-x86` (8 vCPU / 16 GB) cannot be created yet. See
  `infrastructure/proxmox/STATUS.md`.

## Reproducibility

Not yet demonstrated. The first measurement is two consecutive `./dev image core` runs
producing the same digest, in `BUILD-002`.

## Next

1. `BUILD-001` — a Core image definition that builds on a clean clone.
2. `BUILD-002` — record build metadata into the image and prove digest stability.
3. `BUILD-003` — User and Server definitions layered on the same Core build.
