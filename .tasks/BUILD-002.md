# BUILD-002 — Two builds of one commit produce one image digest

Status:        Active
Component:     build
Context:       build/CONTEXT.md
Owner:         unassigned
Dependencies:  BUILD-001 (done)

## Goal

`./dev image core` is deterministic: the same commit gives the same image digest on any
clone, on the lab host and in CI, so an image digest proves which inputs it was built from
(ADR-0004 addresses updates by digest).

## Context

Before this task, two builds of one commit always differed. The known cause was the build
date injected into the record, but a sandbox experiment on 2026-10-03 showed that fixing the
date alone still gave different digests. All of the following varied:

1. the build date in the record (wall clock);
2. the image creation time, history times and file mtimes in every layer (buildah stamps the
   wall clock, and COPY keeps the checkout's mtimes);
3. file modes from the host umask (COPY keeps source permissions: 0664 under umask 0002);
4. cached layers, which keep the history time of the build that first wrote them;
5. the abbreviated commit hash, whose length depends on the repository it was computed in;
6. `aarch64` vs `arm64` for one architecture;
7. the podman version, which buildah writes into the image (now recorded as `builder=`).

The unpinned `bootc-image-builder:latest` in `build-disk.sh` is a separate input. It does not
affect the OCI digest, but it breaks rule 2 and runs privileged.

## Relevant files

```text
build/scripts/build-image.sh            build entry point, record values, --verify-reproducible
build/images/core/Containerfile         COPY --chmod, builder= in the record
build/scripts/build-disk.sh             full commit in the stale-image check, builder pin
infrastructure/proxmox/scripts/lab.py   sync writes the full commit and the commit time
.github/workflows/image.yml             CI double build
docs/BUILDING.md                        section 3a, reproducibility
```

## Allowed scope

`build/`, the `sync` command in `lab.py`, the image workflow and `docs/BUILDING.md`.

## Interfaces

The build record (`/usr/lib/openctl/build-record`, read by `core.cli`) gains `builder=`.
`source_commit` is now the full hash, and `build_date` is the source commit's time. No key was
renamed or removed, so `octl system info` needs no change.

## Implementation notes

- `SOURCE_DATE_EPOCH` = `git log -1 --format=%ct`; outside git it comes from
  `.openctl-source-epoch`, written by `lab.py sync`. It feeds `podman build --timestamp`.
- Every build is `--no-cache`. The layers this definition adds are small and the base is not
  re-pulled, so this costs seconds.
- `--verify-reproducible` builds twice and compares `.Digest`. Comparing the local manifest
  digest is enough. A pushed digest also depends on compression, which follows the podman
  version.

## Acceptance criteria

- [x] With podman 4.9.3, one commit builds to one digest from a fresh clone, a clone under
      umask 0002 and a `git archive` tree with marker files. Verified on a stand-in Alpine
      base on 2026-10-03.
- [ ] `./dev image core --verify-reproducible` passes on the real Fedora bootc base (CI job
      `image / core-reproducible`, and once on the lab host).
- [ ] `BUILDER_DIGEST` in `build/scripts/build-disk.sh` holds a recorded digest.

## Tests

`./dev image core --verify-reproducible` is the test. CI runs it whenever `build/`, `core/` or
`dev` changes.

## Risks

- `bootc container lint` could write files into its layer. This was not observable in the
  sandbox. If CI shows a difference, compare the two images' last layers.
- Two hosts with different podman versions will not match. That is expected and recorded,
  not a defect.

## Progress

- 2026-10-03: implemented all of the above and verified it on the stand-in base. quay.io
  cannot be reached from that sandbox, so the real base is proven in CI or on the lab host.

## Handoff

Next concrete steps:

1. Read the result of the `image` workflow on the BUILD-002 pull request. If it passes, tick
   the second criterion.
2. On the lab host, run `./dev disk core` once. It prints the `bootc-image-builder` digest it
   resolved. Commit that digest as `BUILDER_DIGEST`, then move this file to `completed/`.
