# Status — `build`

Last reviewed: 2026-10-03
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

- **Reproducible in the sandbox, not yet proven on the real base.** `BUILD-002` removed every
  input that varied: the build date is now the commit time, `--timestamp` fixes image and
  file times, every COPY states its mode, builds never use the layer cache, the record holds
  the full commit hash and a normalised architecture, and the podman version is recorded as
  `builder=`. On 2026-10-03, with podman 4.9.3, the real definition on a stand-in base gave one
  digest for a fresh clone, a clone under umask 0002 and a lab-style `git archive` tree. The
  stand-in was Alpine, because quay.io is unreachable from that sandbox. Still open: run
  `./dev image core --verify-reproducible` on the lab host against Fedora bootc, which also
  shows whether `bootc container lint` leaves files in its layer.
- Only the host architecture is exercised. `--arch arm64` is accepted by the script but has
  never been run (`BUILD-004`), and the lab has no ARM64 hardware.
- Installation media (`./dev iso`) does not exist yet (`BUILD-005`). Bootable disk images do:
  `./dev disk core` produces a 1.3 GB qcow2 that boots in the lab.

## Broken

- nothing known

## Blocking

- Nothing blocks the build. Reproducibility on the real base is unproven until the lab
  double build runs (`BUILD-002`).

## Measurements

| | |
|---|---|
| First successful build | 2026-09-12, commit `ed9a4be`, on VM 101 |
| Base image | `quay.io/fedora/fedora-bootc@sha256:b81bc4c7793ad4ea4c2999dcab93eab44287b13cf0b2304cb1bb510f734fb277` |
| Built image digest | `sha256:a9c1c3c45e3151adda3d1b6d552d36f7e9c357591449c7cb47655867abe49b1d` |
| Image size on disk | ~2.0 GB (base dominates) |
| `bootc container lint` | 14 checks passed, 1 skipped |
| Disk image | 1.3 GB qcow2, built by `./dev disk core`, boots in the lab |
| Full cycle on the lab build host | about 25 minutes: image build, hand-over to root storage, osbuild |
| Signing | development keys; the image says so at runtime |
| Reproducibility | two builds from nothing match on a stand-in base (2026-10-03, podman 4.9.3); not yet run on Fedora bootc |
| Disk builder | `bootc-image-builder` not yet pinned: resolved to a digest at run time, with a warning |

## Next

1. `BUILD-002` — run `./dev image core --verify-reproducible` on the lab host, and record the
   `bootc-image-builder` digest it prints.
2. `BUILD-003` — User and Server definitions layered on the same Core build.
3. `BUILD-006` — build only what changed, so the 25-minute cycle is not paid for every edit.
