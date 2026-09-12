# OpenctlOS Releases

Last reviewed: 2026-09-12

---

## 1. Versioning

```text
<major>.<minor>.<patch>   product release, e.g. 1.2.0
```

- **major** — breaking change to the update path, the packaging model, or a public contract.
- **minor** — new features, new hardware support, contract additions that stay compatible.
- **patch** — fixes and security updates only.

Pre-1.0 the product is versioned `0.x` and no compatibility is promised between minors;
each `0.x` milestone states its own acceptance criteria in `ROADMAP.md`.

Images are additionally addressed by content digest. The digest, not the version string, is
what a device reports and what an operator pins.

## 2. Channels

| Channel | Content | Signing | Audience |
|---|---|---|---|
| `dev` | Every green build of `main` | Development keys, self-identifies as untrusted | Internal |
| `preview` | Milestone builds | Production keys | Developer Preview users |
| `stable` | Releases and security updates | Production keys | Everyone |

See `docs/UPDATES.md` for channel switching behaviour.

## 3. What a release consists of

- Core, User and Server images for `x86_64` and `arm64`, each signed and digest-addressed.
- Installation media for the User and Server editions.
- A recovery environment matching the release.
- Release notes: what changed, what broke, known issues, and the rollback path.
- The build record: base digest, component versions, toolchain versions.

## 4. Release process

1. Cut a release branch from `main`.
2. Freeze: only fixes for release-blocking defects land.
3. Run the full release gate (`docs/TESTING.md` section 7) on both architectures.
4. Perform the manual recovery exercise and record the result.
5. Sign artifacts with production keys through the documented custody path.
6. Publish to the update server and the package repository.
7. Tag the release, update `CHANGELOG.md` and `STATUS.md`.
8. Watch the first 72 hours: failed-update telemetry is opt-in, so rely on reported failures
   and lab canaries; be ready to withdraw the release.

## 5. Withdrawing a release

A withdrawn release is removed from the channel index so that no new device picks it up.
Devices already on it are offered the successor; they are never force-rolled-back remotely.
The withdrawal and its reason are recorded in `CHANGELOG.md`.

## 6. Support window

Defined at 1.0. The commitment must state: how long a release receives security updates, how
long an old image stays fetchable for rollback, and the maximum supported skip distance for
an offline device catching up.

---

## Related

- `docs/UPDATES.md`, `docs/SECURITY.md`, `docs/BUILDING.md`, `docs/TESTING.md`
