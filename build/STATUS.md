# Status — `build`

Last reviewed: 2026-09-12
State: `active`

## Summary

`./dev image core` builds an OpenctlOS Core image from a committed definition. The first
image was built on the lab host (VM 101) on 2026-09-12 from commit `ed9a4be`, and
`bootc container lint` passed on the result.

## Working

- `build/images/core/Containerfile`: Fedora bootc base pinned by digest
  (`quay.io/fedora/fedora-bootc@sha256:b81bc4c7…`), Openctl identity, build record,
  `bootc container lint` as a build-time gate.
- `build/scripts/build-image.sh`: supplies version, source commit and build date; labels a
  dirty working tree as dirty; reads the commit recorded by `lab.py sync` when it runs
  outside a git work tree; refuses editions that are not implemented yet.
- `./dev image core` on a machine with podman, and on the lab build host.
- The image reports itself: `octl system info` prints edition, version, architecture, base
  image and digest, source commit, build date and signing identity.

## Partial

- **Not reproducible yet.** Two builds of the same commit produce different digests, because
  the build date is injected into the image. `BUILD-002` fixes this with a fixed timestamp
  derived from the commit, and then proves digest stability by building twice in CI.
- Only the host architecture is exercised. `--arch arm64` is accepted by the script but has
  never been run (`BUILD-004`), and the lab has no ARM64 hardware.
- No disk image or installation media yet: the artifact is an OCI image, not something a VM
  can boot. `CORE-001` needs `bootc-image-builder` to produce a bootable disk.

## Broken

- nothing known

## Blocking

- ADR-0001 stays `Proposed` until an image also **boots** (`CORE-001`). Building is half the
  gate; the lab has too little free memory to run a test VM alongside the build host
  (`infrastructure/proxmox/STATUS.md`).

## Measurements

| | |
|---|---|
| First successful build | 2026-09-12, commit `ed9a4be`, on VM 101 |
| Base image | `quay.io/fedora/fedora-bootc@sha256:b81bc4c7793ad4ea4c2999dcab93eab44287b13cf0b2304cb1bb510f734fb277` |
| Built image digest | `sha256:a9c1c3c45e3151adda3d1b6d552d36f7e9c357591449c7cb47655867abe49b1d` |
| Image size on disk | ~2.0 GB (base dominates) |
| `bootc container lint` | 14 checks passed, 1 skipped |
| Signing | development keys; the image says so at runtime |

## Next

1. `BUILD-002` — deterministic build metadata, then prove two builds of one commit match.
2. `CORE-001` — produce a bootable disk image and boot it in the lab.
3. `BUILD-003` — User and Server definitions layered on the same Core build.
