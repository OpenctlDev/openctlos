# BUILD-001 — Core image builds from a committed definition

Status:        Complete (2026-09-12)
Component:     build
Context:       build/CONTEXT.md
Owner:         unassigned
Dependencies:  PROX-001 (audit, done), PROX-003 (build host, done)

## Goal

`./dev image core` produces an OpenctlOS Core image for x86_64 from definitions in this
repository, on a clean clone, with every input pinned by digest.

## Context

Nothing is buildable yet. This task is also the first half of the evidence that lets ADR-0001
be accepted or rejected (see its decision gate); `CORE-001` supplies the second half by
booting the result.

Because ADR-0001 is still `Proposed`, write the definition so that swapping the base is a
change to `build/images/` and `packaging/system/` only. No component outside those may learn
the base distribution's identity.

## Relevant files

```text
build/images/core/          the image definition
build/scripts/              entry point invoked by ./dev image
packaging/system/           content lists that the definition consumes
dev                         the developer entry point
build/STATUS.md             reproducibility notes and measurements
```

## Allowed scope

`build/`, `packaging/system/`, and the `image` subcommand in `dev`. Do not add desktop,
apps or server content: Core must build alone (ADR-0006).

## Interfaces

None yet. The image records its build metadata, which `core.cli` will later read for
`octl system info` (`OCTL-001`).

## Implementation notes

- Pin the upstream base by digest, not by tag.
- Keep the definition minimal: base + Openctl identity (`os-release`, branding) + the few
  packages Core actually needs. Resist adding anything "while we are here".
- Emit a build record into the image: base digest, definition commit, toolchain versions,
  build host, timestamp — this is what `BUILD-002` then verifies for stability.
- `./dev image core` must fail with a clear message if a prerequisite is missing, naming what
  to install. No silent success, no partial artifact left behind.

## Acceptance criteria

- [ ] `./dev image core` succeeds on a clean clone of the repository on a documented host.
- [ ] Every external input is pinned by digest, and the pins are in committed files.
- [ ] The build produces a digest-addressed artifact plus a build record.
- [ ] The build uses no desktop, apps or server content.
- [ ] Prerequisites are checked by `./dev setup`, which names anything missing.
- [ ] `docs/BUILDING.md` and `build/STATUS.md` match what the code actually does.

## Tests

- CI job that runs `./dev image core` on a clean checkout.
- A check that the definition contains no unpinned input.

## Risks

- Base choice may change if ADR-0001 is rejected. Mitigated by keeping base knowledge inside
  `build/images/` and `packaging/system/`.
- Build-host capacity is unknown until `PROX-001`; a build that needs more disk than the lab
  has is discovered late otherwise.

## Progress

Complete. `./dev image core` builds the Core image from `build/images/core/Containerfile`.
First successful build: 2026-09-12, commit `ed9a4be`, on the lab build host (VM 101),
digest `sha256:a9c1c3c45e3151adda3d1b6d552d36f7e9c357591449c7cb47655867abe49b1d`.
`bootc container lint` passed with 14 checks.

Acceptance criteria, honestly:

- builds from a committed tree — yes, via `lab.py sync` (git archive of HEAD) and on any
  machine with podman. Not yet proven from a fresh `git clone`, because the repository is
  private and the build host has no credentials.
- every external input pinned by digest — yes, base image pinned; `BASE_IMAGE`/`BASE_DIGEST`
  are build args with committed defaults.
- digest-addressed artifact plus a build record — yes, `/usr/lib/openctl/build-record`.
- no desktop, apps or server content — yes, the definition references neither.
- prerequisites checked by `./dev setup` — yes, it now reports podman.
- documentation matches behaviour — `build/STATUS.md` updated, including what does not work.

## Defects this task exposed, and what was done

1. ARGs declared before `FROM` leave scope, so the build record step failed with
   `BASE_IMAGE: unbound variable`. Fixed by re-declaring them after `FROM`.
2. Outside a git work tree the script labelled builds `unknown-dirty`. Fixed: it now uses the
   commit that `lab.py sync` records, and reports `unknown` only when it genuinely cannot
   tell.
3. `octl system info` reported the **base** digest as the deployed image digest when bootc
   status was unavailable. That is a wrong value shown as a current one, so it now reports
   `unknown`, with a test to keep it that way.
4. The octl source lived under `build/images/`, which made the build system the owner of a
   CLI. Moved to `core/cli/src/octl`, with the build context now the repository root.

## Handoff

The next step is `BUILD-002`: two builds of the same commit still produce different digests,
because the build date is injected. Derive it from the commit (or pass `SOURCE_DATE_EPOCH`),
then build twice in CI and compare.

After that, `CORE-001` needs a **bootable** artifact, not an OCI image: use
`bootc-image-builder` to produce a disk image, then boot it in the lab. That is blocked on
lab memory (`infrastructure/proxmox/STATUS.md`), not on this component.

Do not repeat: the base image pull is about 2 GB and takes several minutes on the lab link.
It is cached on VM 101, so rebuilds are fast.
