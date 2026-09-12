# BUILD-001 — Core image builds from a committed definition

Status:        Not started
Component:     build
Context:       build/CONTEXT.md
Owner:         unassigned
Dependencies:  PROX-001 (build host sizing), PROX-003 (build host)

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

Not started.

## Handoff

Nothing to hand off yet.
