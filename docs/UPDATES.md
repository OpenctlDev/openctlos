# OpenctlOS Update Architecture

Last reviewed: 2026-09-12
Governing decision: ADR-0004 (Proposed). Implementation: `core/update`, `apps/updater`, `octl`.

---

## 1. Requirements

1. An update never leaves a device unbootable.
2. An update is atomic from the user's perspective: it either applies on the next boot or it
   does not apply at all.
3. Artifacts are verified before they can become bootable.
4. Rollback to the previous known-good deployment is always available, without media.
5. Failure recovers automatically; the user is told what happened.
6. The same mechanism serves User and Server editions, interactively or unattended.

## 2. Model

The running system is a deployment of a content-addressed image. Updating means fetching a
new image, verifying it, staging it as a second deployment, and switching the default boot
entry. The previous deployment stays on disk.

```text
check → download → verify signature + digest → stage deployment → set boot entry
      → reboot → health check → commit  (or) → automatic rollback
```

Nothing in the running system is mutated in place. User data (`/home`, `/var`) and declared
configuration (`/etc`) are carried across deployments.

## 3. States

```text
idle → checking → downloading → verifying → staged → pending-reboot
staged → applying (on boot) → validating → committed
validating → failed → rolled-back → idle
```

`core/update` exposes these states over `docs/contracts/update-service.md`. The updater
application and `octl system update` are both clients of that contract; neither reimplements
the logic.

## 4. Health checks and rollback

After booting a new deployment the system runs a health check before committing:

- the boot itself completed to the expected target,
- the network stack came up (or the machine has no configured network),
- the session layer started (User edition) or SSH is accepting connections (Server edition),
- no core service is in a failed state,
- an edition-specific check list under `core/update/health/`.

If a check fails, or the boot fails before reaching the check, the bootloader falls back to
the previous deployment and the system records the failure. The user sees what failed and
which version they are now running. A deployment that failed twice is not offered again
without an explicit override.

## 5. Channels

| Channel | Audience | Cadence |
|---|---|---|
| `dev` | Internal builds from `main` | Continuous, unsigned-by-production-keys, self-identifying as untrusted |
| `preview` | Developer Preview users | Weekly |
| `stable` | Everyone else | Per release, plus expedited security updates |

Channel switching is explicit and is recorded in the deployment metadata. Moving to an older
channel is an explicit downgrade and may require a reinstall; this is stated in the UI.

## 6. User experience

- Updates download in the background on unmetered connections, subject to the user's setting.
- Nothing reboots without consent on the User edition. The Server edition supports unattended
  reboot windows configured through `octl`.
- The updater shows: what the update contains, its size, whether a reboot is needed, and what
  the rollback path is.
- Failure messages name the failing stage, not a numeric code alone.

## 7. Server specifics

- `octl system update --unattended --window "Sun 03:00-05:00"` for maintenance windows.
- Fleet operation: a device can be pinned to a specific image digest.
- Offline update: a signed artifact can be supplied from local media and is verified with the
  same key path as a network artifact.

## 8. Open questions

- How long previous deployments are retained (disk-space policy), and whether the policy
  differs by edition.
- Delta transfer strategy for large images on slow links.
- Whether hardware-enablement layers are updated with the base image or independently.

---

## Related

- `docs/RECOVERY.md` — what happens when rollback is not enough
- `docs/SECURITY.md` — signing and verification
- `docs/contracts/update-service.md` — the interface
- `core/update/` — implementation and status
