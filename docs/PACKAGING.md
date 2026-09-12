# OpenctlOS Packaging

Last reviewed: 2026-09-12
Governing decision: ADR-0003 (Proposed).

---

## 1. Two separate problems

OpenctlOS deliberately splits delivery into two mechanisms that never mix:

| | System content | Applications |
|---|---|---|
| What | Kernel, drivers, base system, core services, shell, system apps | Third-party and optional Openctl applications |
| Unit | The OS image itself (content-addressed) | Sandboxed application bundles |
| Installed by | `core/update`, transactionally, activated on reboot | Store client, per user, no reboot |
| Trust | Openctl image signing key | Application publisher signature + repository signature |
| Rollback | Previous deployment | Previous application version |

Consequence: adding an application can never break the boot path, and updating the OS can
never silently change an application.

## 2. System content

- The image is built from committed definitions in `build/` plus content from `packaging/system/`.
- No package is installed on a device by hand. If a device needs different content, it needs
  a different image or a documented layer.
- Local hardware enablement (for example a proprietary GPU driver) is applied as a declared
  layer on top of the base image, recorded in the deployment so that `octl system info` can
  report it.
- Filesystem discipline: system directories are managed by the image; `/etc` carries only
  declared configuration; user data lives under `/var` and `/home` and survives every update.

## 3. Applications

- Sandboxed application bundles are the default distribution format for end-user
  applications, with portals as the only escape hatch (`docs/SECURITY.md` section 5).
- System applications shipped by Openctl (Settings, Files, Terminal, ...) are part of the
  image, not Store applications, because they must work before any repository is reachable.
- Openctl operates its own application repository. Federation with an existing public
  repository is allowed if ADR-0003 accepts it; the trust rules below still apply.

## 4. Repository and trust

```text
publisher → build → signature → repository index (signed) → client verification → install
```

- Every artifact carries a publisher signature; every index is signed by the repository.
- The client verifies the index signature, then the artifact signature, then the digest,
  before anything is written to disk.
- Downgrade protection: a client refuses an index older than the one it already trusts.
- Mirrors are untrusted transport. A mirror cannot alter what is installable.
- Repository layout and metadata format: `services/store/repository/` and
  `docs/contracts/store-api.md`.

## 5. Versioning

- Applications use their upstream versions; the repository records them verbatim.
- System images use the release scheme in `docs/RELEASES.md` and are addressed by digest.
- A device reports both: `octl system info` shows the image digest, `octl package list`
  shows the application versions.

## 6. What we do not do

- No unsandboxed third-party packages installed into the system image.
- No package format invented for its own sake. A custom format needs an ADR that states what
  existing formats cannot do.
- No "curl | sh" installation path in documentation.
- No unsigned repository, ever, including development ones — development repositories use
  development keys and are labelled as untrusted.

## 7. Open questions

- Whether Openctl ships a build service for third-party publishers, or accepts pre-built
  signed bundles only.
- Runtime/SDK versioning policy for application bundles, and how long old runtimes are kept.
- Whether server workloads use application bundles at all, or containers exclusively
  (`docs/SERVER.md`).

---

## Related

- `docs/UPDATES.md` — how system content reaches a device
- `docs/SECURITY.md` — signing, custody, sandbox policy
- `services/store/` — Store API, backend, client, repository
- `packaging/` — package definitions, repository layout, signing tooling
