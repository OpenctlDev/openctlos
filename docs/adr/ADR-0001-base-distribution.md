# ADR-0001 — Base distribution and image model

Status: **Proposed**
Date: 2026-09-12
Deciders: OpenctlOS architecture
Supersedes: none

---

## Context

OpenctlOS must ship two editions on two architectures from one core, with signed updates,
automatic rollback, Secure Boot, a modern graphics stack, and reproducible builds. Building a
distribution from scratch (own toolchain, own package set, own security response) is not
affordable, so we inherit a base and add our identity, shell and services on top.

The base choice constrains almost everything downstream: update model (ADR-0004), packaging
(ADR-0003), Secure Boot story, kernel and Mesa freshness, ARM64 options, and how much
release-engineering work we must do ourselves.

Requirements used to evaluate candidates:

1. Transactional, rollback-capable system updates without us inventing the mechanism.
2. Secure Boot support with an existing shim chain on x86_64.
3. A graphics stack fresh enough for fractional scaling, VRR, HDR and explicit sync — the
   User edition's visual goals depend on it.
4. One definition producing Core, User and Server images, for `x86_64` and `arm64`.
5. Serviceable security response (CVE flow) that we do not have to staff ourselves.
6. NVIDIA enablement possible without forking the kernel policy.
7. A build definition that lives in Git and is reproducible from a clean clone.

## Decision

Base OpenctlOS on a **Fedora-derived, image-based (bootc / OSTree native container) model**:

- The image is defined as an OCI container build in `build/images/`, from a pinned upstream
  base digest.
- Core, User and Server are layers of the same definition (ADR-0006).
- The on-device system is an immutable, digest-addressed deployment; `/etc` is declarative,
  `/var` and `/home` are persistent state.
- Updates fetch a signed image and stage it as a new deployment (ADR-0004).
- Hardware enablement that cannot live in the base image (for example proprietary GPU
  drivers) is applied as a declared layer recorded in the deployment.

This decision is **Proposed** until the Phase 1 boot experiment (below) provides evidence.

## Alternatives

| Option | Update/rollback | Graphics freshness | Secure Boot | ARM64 | Cost to us |
|---|---|---|---|---|---|
| **Fedora + bootc/OSTree** (chosen) | Native, deployments + rollback | Fresh | Existing shim chain | Good UEFI/ACPI support | Medium: fast base cadence to track |
| Debian stable + custom transactional layer | We build it (A/B or Btrfs snapshots) | Old during a release cycle | Existing shim chain | Broad board support | High: we own the update mechanism |
| Ubuntu LTS | Snap-centric; image model less aligned | Middling, HWE kernels help | Existing shim chain | Good | Medium, plus ecosystem/brand constraints that conflict with ADR-0003 |
| openSUSE MicroOS (transactional-update, Btrfs) | Native, snapshot-based rollback | Fresh (Tumbleweed) | Existing shim chain | Reasonable | Medium: closest runner-up, smaller ecosystem for our app story |
| Arch | None built in | Newest | Weak story | Community | High: no stability contract for a product |
| Linux From Scratch / own base | Whatever we build | Whatever we build | We own it | We own it | Prohibitive |

The runner-up is openSUSE MicroOS. It satisfies the same requirements through Btrfs snapshots
rather than OSTree deployments. It is the fallback if the boot experiment disqualifies the
chosen option.

## Advantages

- Rollback and transactional updates come from the base, not from code we maintain.
- The image definition is a Containerfile-style artifact in Git: reproducible, reviewable,
  diffable — it satisfies the "no manual VM state" rule directly.
- Layering Core → User/Server is the model's native shape, so ADR-0006 is cheap.
- Fresh Mesa and kernel, which the desktop goals require.
- Secure Boot works through an existing shim chain on x86_64.
- The same tooling builds `arm64` images from the same definitions.

## Disadvantages

- Fast base cadence: we must track upstream releases deliberately, with a documented policy
  for when we rebase.
- An immutable system frustrates habits that expect to install packages into the running OS.
  Mitigation: layering, containers for workloads, and honest documentation.
- NVIDIA enablement needs a per-kernel driver build pipeline in our infrastructure.
- Base-image trust: we must pin by digest and re-verify on every rebase.
- RPM-family tooling constrains parts of `packaging/`.

## Consequences

- `docs/UPDATES.md` and ADR-0004 assume deployments and digest-addressed images.
- `build/` is organised around image definitions, not around a package-set list.
- `core/base` owns the `/etc` policy and the identity files; components may not write outside
  their declared paths at runtime.
- `packaging/system` covers image content; application delivery is separate (ADR-0003).
- Server and User images must both be produced from the same base digest in one build run.

## Decision gate — Phase 1 boot experiment

Accept this ADR only when all of the following are demonstrated and recorded in
`core/STATUS.md` and `build/STATUS.md`.

| # | Criterion | State (2026-09-12) |
|---|---|---|
| 1 | A Core image builds from a committed definition | **Met.** `./dev image core`; `bootc container lint` passes. Built from a git archive of HEAD, not yet from a fresh clone (the repository is private and the build host has no credentials). |
| 2 | It boots unattended in the Proxmox lab on `x86_64` | **Met.** `CORE-001`: a disk image built by `./dev disk core` boots VM 102 over UEFI (Secure Boot off) and survives a reboot. |
| 3 | Network, users and `octl system info` work, reporting the image digest | **Mostly met.** DHCP works, SSH login works, `octl system info` reports the deployed digest from `/run/openctl/deployment`. Users still come from the disk-build customisation rather than the image definition (`CORE-002`). |
| 4 | A second image deploys and the system rolls back to the first | Not started (`CORE-003`). |
| 5 | Secure Boot demonstrated, or the gap documented with a plan | Gap documented (`docs/SECURITY.md` section 2). The test VM boots UEFI with Secure Boot off, confirmed on hardware-equivalent firmware in the lab. |
| 6 | The same definition produces an `arm64` image | Not started; no ARM64 hardware in the lab (`docs/ARM.md`). |

What building and booting taught us about this base:

- Replacing the base identity means the image must declare its own install defaults, because
  tooling can no longer infer them from the base distribution's `os-release`. That is a real
  cost of an independent identity, and it is cheap: one file in the image.
- The build is a container build, so the whole definition is a reviewable, diffable file, and
  the base is pinned by digest. That was the main argument for this option and it holds.
- Boot-time identity needs deliberate work: `bootc status` is root-only, so the system now
  publishes its identity at boot for unprivileged readers, and the hostname had to be set
  where this systemd actually reads it (`/etc/hostname`). Both are small, and both would have
  been invisible without booting the thing.

Tasks: `BUILD-001`, `CORE-001` … `CORE-003`, `PROX-001`.

## Migration

None; this is the first decision. If the gate fails, the fallback is openSUSE MicroOS, and
the work to redo is confined to `build/images/`, `packaging/system/` and `core/base` — which
is precisely why no component outside those may assume the base distribution's identity.

## Related Components

`core`, `core.base`, `core.boot`, `core.update`, `build`, `packaging`, `platform`, `server`
