# ADR-0004 — System update architecture

Status: **Proposed**
Date: 2026-09-12
Deciders: OpenctlOS architecture
Supersedes: none

---

## Context

`docs/PRODUCT.md` commits to updates that cannot leave a device unbootable, and to rollback
as a product feature rather than a rescue procedure. Both editions need the same mechanism:
interactive on the User edition, unattended and scriptable on Server.

ADR-0001 selects an image-based, digest-addressed system, which supplies the primitive we
need: more than one deployment on disk, one of them booted.

## Decision

**Transactional, image-based updates with verification before staging, and automatic rollback
after a failed health check.**

```text
check → download → verify signature + digest → stage new deployment → set boot entry
      → reboot → health check → commit  (or) → automatic rollback to previous deployment
```

Specifics:

- The running system is never mutated in place. A new deployment is written alongside it.
- Signature and digest verification happen **before** the deployment can be made bootable. An
  artifact that fails verification is discarded and reported.
- The previous deployment is retained and stays bootable; `octl system rollback` selects it.
- After booting a new deployment, a health check runs before the deployment is committed
  (`core/update/health/`). Failure, or a boot that never reaches the check, falls back to the
  previous deployment automatically, and the system records why.
- A deployment that failed twice is not offered again without an explicit override.
- `/home` and `/var` persist across deployments; `/etc` is declarative, with user-modified
  files preserved and conflicts reported.
- The mechanism is exposed through `docs/contracts/update-service.md`. `apps/updater` and
  `octl system update` are clients; neither reimplements any of the logic.
- Channels (`dev`, `preview`, `stable`) select which images a device is offered
  (`docs/RELEASES.md`).
- An offline path accepts a signed artifact from local media, verified identically.

## Alternatives

| Option | Atomic | Rollback | Verdict |
|---|---|---|---|
| **Image deployments (OSTree/bootc style)** (chosen) | Yes | Native, several previous deployments within the disk budget | Chosen; follows ADR-0001 |
| A/B partitions | Yes | One previous slot | Viable, but doubles fixed disk cost and complicates variable-size images |
| Btrfs snapshots plus transactional package updates | Yes | Native | The fallback if ADR-0001 falls back to openSUSE MicroOS |
| Package-by-package updates with a snapshot taken first | Partial | Coarse | Rejected: a half-applied package set is exactly the failure mode we must exclude |
| In-place binary patching | No | No | Rejected: unbootable-device risk |

## Advantages

- The failure mode that hurts users most, a machine that will not boot after an update, is
  structurally excluded.
- Verification before staging means a compromised mirror cannot place code on the boot path.
- Identical mechanism for both editions and both architectures.
- The update state machine stays small and testable, because the base supplies deployment
  management.

## Disadvantages

- Disk cost: at least two deployments plus staged content.
- Updates need a reboot to take effect, and the UI must not pretend otherwise.
- Health checks must be designed carefully: too strict causes false rollbacks, too loose
  defeats the purpose.
- Declarative `/etc` conflicts need a clear resolution story.

## Consequences

- `core/update` owns the state machine, verification, staging, health checks and rollback.
- `core/boot` owns boot entries and fallback behaviour, and must expose the previous
  deployment to `core/recovery`.
- `core/recovery` handles what rollback cannot (`docs/RECOVERY.md`).
- `apps/updater` and `core/cli` are contract clients only.
- Every release gate includes a deliberately broken update that must roll back unattended
  (`docs/TESTING.md`).

## Open questions

- Deployment retention policy and its disk budget, per edition.
- Delta transfer for large images on slow links.
- Whether hardware-enablement layers update with the base image or independently.

## Migration

None. If ADR-0001 falls back to a snapshot-based base, this ADR is superseded by one
describing snapshot rollback. `docs/contracts/update-service.md` is designed to survive that
change, and keeping it stable is a requirement on whoever writes that ADR.

## Related Components

`core.update`, `core.boot`, `core.recovery`, `core.cli`, `apps.updater`,
`infrastructure.update-server`, `packaging.signing`
