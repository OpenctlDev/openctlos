# Component — `build`

The build system: image definitions, rootfs composition, ISO media, toolchains.

Path: `build` · Edition: `core` · Status: `architecture-only` · Task prefix: `BUILD`

Read first: `/AGENTS.md`, `/docs/BUILDING.md`, ADR-0001.

## Owns

- Image definitions per edition (`core`, `user`, `server`) and per architecture.
- The build entry points that `./dev` invokes.
- Reproducibility: pinned inputs, recorded build metadata, deterministic output.
- Toolchains and cross-build configuration.
- Installation media definitions.

## Does not own

- What conceptually belongs in an image — that is `core/`, `desktop/`, `apps/`, `server/`
  and `packaging/`.
- Signing keys (`packaging/signing`, `docs/SECURITY.md`).
- The machines that run builds (`infrastructure/`).

## Rules

1. **Definitions only.** Everything an image contains comes from a committed definition. If
   you configured something by hand to make a build work, convert it into a definition
   before you finish, or the build does not count.
2. **Pin every input**, including the upstream base image, by digest. A build that floats is
   a build that cannot be explained later.
3. **Record the build.** Base digest, component versions, toolchain versions and build host
   go into the image and are reported by `octl system info`.
4. **Core builds alone.** `./dev image core` must succeed with no desktop, apps or server
   content present (ADR-0006). This is the shared-core rule made executable.
5. **Same definition, both architectures.** Architecture differences live in `platform/`.
6. **Never silently no-op.** An unimplemented command exits non-zero and names the task that
   will implement it.
7. **Development keys are labelled.** An image signed with development keys must
   self-identify as untrusted at runtime.

## Layout

```text
build/scripts/     entry points invoked by ./dev
build/images/      image definitions per edition and architecture
build/rootfs/      root filesystem composition inputs
build/iso/         installation media definitions
build/toolchains/  pinned toolchains, cross-build configuration
```

## Reproducibility

Two builds of the same definition with the same inputs must produce the same digest. Where a
toolchain makes that impossible, the deviation and its cause are recorded in `STATUS.md` —
not left as folklore.

## Commands

```bash
./dev image core [--arch x86_64|arm64]
./dev image user
./dev image server
./dev iso user
./dev build <component>
```

## Before you finish

Checklist in `/AGENTS.md` section 13, plus: state in `STATUS.md` whether reproducibility
still holds and whether Core still builds without the editions.
