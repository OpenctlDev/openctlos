# OpenctlOS Recovery

Last reviewed: 2026-09-12
Implementation: `core/recovery`. Related decision: ADR-0004.

---

## 1. Principle

Recovery exists to get the user back to a working system with the least possible data loss.
Every recovery action states, before it runs, exactly what it will keep and what it will
remove. Destructive actions require explicit confirmation and are never the default.

## 2. Entry points

- Automatically, after repeated boot failure (the bootloader falls back, then offers recovery).
- Manually, from the bootloader menu.
- From a running system: `octl system recovery` or Settings → System → Recovery.
- From installation media, when the on-disk recovery environment is itself damaged.

The recovery environment is a separate, minimal deployment that does not depend on the main
system being intact. It is updated with the system but kept independently bootable.

## 3. Actions

| Action | What it does | Data impact |
|---|---|---|
| Repair Startup | Re-runs boot configuration, re-generates boot entries, checks filesystems | None |
| Rollback Update | Boots the previous known-good deployment and makes it default | None |
| Restore Snapshot | Restores a system snapshot taken before an update or a user-requested point | System state only; user data preserved unless explicitly selected |
| Reset OpenctlOS | Reinstalls the current image and resets system configuration | Keeps `/home` by default; offers full erase |
| Reinstall OpenctlOS | Fetches and installs a fresh image | Keeps `/home` by default; offers full erase |
| Terminal | A shell with the core tooling and `octl` | User-driven |
| Disk Utility | Inspect, check, unlock, and repair disks and encrypted volumes | User-driven |
| Network Recovery | Bring up networking to fetch an image or reach the update server | None |

## 4. Encryption

The recovery environment must be able to unlock LUKS2 volumes with either the TPM policy or
the recovery passphrase. If the boot chain changed, TPM unlock will correctly fail; recovery
then asks for the passphrase and explains why.

Recovery never disables encryption silently, and never writes an unlocked key to disk.

## 5. User edition vs Server edition

- **User:** graphical, using the design system, with plain-language explanations.
- **Server:** text-mode, the same actions, driven by menu or by `octl` non-interactively so
  that it can be used over serial or IPMI.

Both use the same underlying implementation; only the front end differs.

## 6. Diagnostics

Recovery can produce a diagnostic bundle: boot logs, deployment history, health-check
results, disk and encryption state. The bundle is written to removable media or to the user's
home directory, is inspectable as plain text, and is never uploaded automatically.

## 7. Open questions

- Snapshot retention policy and disk-space budget for the snapshot store.
- Whether the recovery environment ships a full networking stack (Wi-Fi with WPA-Enterprise
  is expensive) or only wired and simple Wi-Fi.
- Remote recovery for headless servers beyond serial: scope and security model.

---

## Related

- `docs/UPDATES.md` — automatic rollback before recovery is needed
- `docs/SECURITY.md` — encryption, key handling, boot chain
- `core/recovery/` — implementation and status
