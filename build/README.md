# build

How an OpenctlOS image comes into existence: definitions in, signed digest-addressed image
out.

```text
pinned base image
    + core content            = OpenctlOS Core
        + desktop and apps    = OpenctlOS User
        + server content      = OpenctlOS Server
```

Each of those is a committed definition, built the same way on a developer machine, in the
lab, and in CI.

## Layout

```text
scripts/     entry points ./dev calls
images/      image definitions per edition and architecture
rootfs/      root filesystem composition inputs
iso/         installation media definitions
toolchains/  pinned toolchains and cross-build configuration
```

## The two rules that matter

1. Nothing enters an image except through a definition in this repository.
2. The same definition and inputs produce the same image digest, or the deviation is written
   down in `STATUS.md`.

## Commands

```bash
./dev image core
./dev image user --arch arm64
./dev iso server
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them.

## Deeper documentation

`/docs/BUILDING.md` for the model, `AGENTS.md` for the rules, ADR-0001 for why the image
model is what it is.
