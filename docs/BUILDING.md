# Building OpenctlOS

Last reviewed: 2026-10-03
Implementation: `build/`, `packaging/`, `platform/`. Governing decisions: ADR-0001, ADR-0004.

---

## 1. Rules

1. Images are produced from committed definitions only. A build must be runnable from a
   clean clone.
2. Nothing is configured by hand inside a VM and then depended upon. If you configure
   something during exploration, convert it into a definition before relying on it
   (see section 6).
3. The same definition and the same inputs produce the same image digest. Where a toolchain
   prevents that, the deviation is documented in `build/STATUS.md`.
4. Both architectures build from the same definitions. Architecture-specific content lives in
   `platform/<arch>/`.
5. Every build records its inputs: base image digest, component versions, source commit and
   toolchain versions. The record ships inside the image and is visible in `octl system info`.
   The build host is not part of the record: it would make the digest depend on which machine
   built the image (rule 3). The build log names the host.

## 2. Layers

```text
base image (upstream, pinned by digest)
    +  core content       (core/, packaging/system/)
    =  OpenctlOS Core
           + desktop content (desktop/, apps/)      = OpenctlOS User
           + server content  (server/)              = OpenctlOS Server
```

Core must build and boot without any desktop or server content present. That property is a
build-time test, not an aspiration.

## 3. Commands

```bash
./dev setup                 # check host prerequisites, report what is missing
./dev build <component>     # build one component's artifacts
./dev image core            # build the Core image for the host architecture
./dev image core --verify-reproducible   # build it twice from nothing; fail if digests differ
./dev image user            # build the User image
./dev image server          # build the Server image
./dev image user --arch arm64
./dev disk core             # bootable disk image (qcow2) from the built OCI image
./dev iso user              # build installation media from an image
./dev vm user               # boot the last built image in the test lab
```

Two artifacts, two purposes: `./dev image` produces the OCI image a device **updates** to,
and `./dev disk` produces what a device **boots the first time**. They are separate commands
because the disk build runs a privileged container that writes partition tables, and no
ordinary image build should need that privilege.

`./dev disk` refuses to build from an image whose recorded source commit differs from the
sources it is running against. That check exists because a failed image build once left the
previous image under the same tag, and a disk was built, published and booted from stale
content before anyone noticed.

Two podman storages: `./dev image` builds rootless, while the disk builder runs as root and
reads root's storage. `./dev disk` hands the image over (`podman save` into `sudo podman
load`) rather than forcing image builds to run as root.

Commands that are not implemented yet exit non-zero with a message naming the task that will
implement them. They are never silently no-ops.

## 3a. Reproducibility

Two builds of one commit produce one image digest, on any clone and in the lab's
`git archive` tree (`BUILD-002`). What makes that hold, and what breaks it:

| Input | How it is fixed |
|---|---|
| Wall-clock time | The build date is the commit time (`SOURCE_DATE_EPOCH`), and `podman build --timestamp` applies it to the image, its history and every file in the layers the build writes. |
| Checkout file times | Same `--timestamp`: copied files take the commit time, not the clone's. |
| Host umask | Every `COPY` in a definition states `--chmod`. A COPY without it carries the checkout's modes into the image. |
| Layer cache | `./dev image` always builds with `--no-cache`. A cached layer keeps the history time of the build that first wrote it. |
| Source commit | Recorded as the full hash. An abbreviated hash changes length between repositories. |
| Architecture name | Normalised to `x86_64` or `arm64` before it reaches the record. |
| Builder | `podman <version>` is recorded in the image as `builder=`. Builds only match on the same podman version, because buildah writes its version into the image. |

A dirty working tree is recorded as `<commit>-dirty`. Such a build makes no reproducibility
claim: two different sets of uncommitted changes get the same label.

Outside a git work tree (the lab after `lab.py sync`), the commit and its time come from
`.openctl-source-commit` and `.openctl-source-epoch`. Without a source time the build still
runs, records `build_date=unknown`, and warns that it is not reproducible.

`./dev disk` runs `bootc-image-builder` privileged, so it is pinned by digest like the base
image (`BUILDER_DIGEST` in `build/scripts/build-disk.sh`). Until that digest is recorded, the
script resolves `latest` to a digest, runs by digest, and prints a warning naming it.

The record key `build_date` keeps its name for `octl system info`, but it is the source
commit's time. It is not the moment the build ran.

## 4. Where things live

| Path | Contents |
|---|---|
| `build/scripts/` | The build entry points invoked by `./dev` |
| `build/images/` | Image definitions per edition and architecture |
| `build/rootfs/` | Root filesystem composition inputs |
| `build/iso/` | Installation media definitions |
| `build/toolchains/` | Pinned toolchains and cross-build configuration |
| `platform/x86_64/`, `platform/arm64/` | Architecture-specific content and firmware |
| `packaging/` | Package definitions, repository layout, signing tooling |

## 5. Cross-architecture builds

ARM64 images build either natively on ARM build hosts or through emulation on x86_64. The
preferred path is native, because emulated builds are slow enough to distort iteration time.
The decision per build stage is recorded in `docs/ARM.md` and in `build/STATUS.md`.

## 6. From manual experiment to definition

Allowed workflow:

```text
explore in a disposable VM → capture what you did → write the definition →
rebuild from the definition → verify in a fresh VM → delete the exploration VM
```

Not allowed: a test machine that works because of undocumented manual steps. If a build
artifact cannot be reproduced from the repository, it does not exist for release purposes.

## 6a. Install defaults belong to us

The image replaces the base distribution's identity with Openctl identity, so nothing
downstream can infer defaults from the base any more. They are declared in the image at
`/usr/lib/bootc/install/`, which is also what `bootc install` reads on real hardware. The
root filesystem is currently xfs; the reasoning is in that file, and changing it is an ADR.

## 7. Signing during development

Development builds are signed with clearly-labelled development keys and self-identify as
untrusted. Production keys never touch a developer machine or this repository
(`docs/SECURITY.md` section 7).

## 8. CI

CI builds only what changed, using the component registry to map changed paths to components
and their dependents. Release gates build every image for every architecture and run the full
test suite (`docs/TESTING.md`).

---

## Related

- `build/AGENTS.md` — working rules for the build system
- `infrastructure/proxmox/` — the machines that run builds and tests
- `docs/RELEASES.md` — what happens to an image after it is built
