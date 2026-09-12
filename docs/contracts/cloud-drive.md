# Contract — Cloud Drive

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Let the file manager and other clients present cloud files and sync state without depending on
the sync implementation or the backend protocol.

## Provider

`services.cloud-drive.sync-engine` (on-device). The engine in turn speaks to
`services.cloud-drive.backend`, which is not visible to consumers.

## Consumers

`apps.files`, `desktop.shell.control-center` (sync indicator), `apps.settings`, `core.cli`
(`octl cloud ...`).

## Transport

D-Bus `org.openctl.CloudDrive1`, session bus, plus a filesystem presentation for the synced
tree.

## API / schema

`services/cloud-drive/contracts/org.openctl.CloudDrive1.xml`

```text
Properties
  Enabled        b
  AccountLinked  b
  State          s      idle|syncing|paused|error|offline
  Root           s      local path of the synced tree
  Quota          a{sv}  usedBytes, totalBytes
  Progress       a{sv}  filesRemaining, bytesRemaining, currentFile
  Conflicts      a{sv}[] path, localModified, remoteModified, resolution

Methods
  Enable(enabled: b) -> ()
  Pause(paused: b) -> ()
  SyncNow() -> ()
  SetSelectiveSync(paths: as, mode: s) -> ()     mode: online-only|always-local
  PinPath(path: s, pinned: b) -> ()
  ResolveConflict(path: s, resolution: s) -> ()  keep-local|keep-remote|keep-both
  GetFileStatus(path: s) -> (a{sv})              state, pinned, lastSynced, shared

Signals
  StateChanged(state: s)
  FileStatusChanged(path: s)
  ConflictDetected(path: s)
  QuotaExceeded()
```

## Inputs

User intent: enable, pause, selective sync, pinning, conflict resolution.

## Outputs

Sync state, per-file status for overlay icons, quota, conflicts.

## Errors

```text
NotLinked           no Openctl Account is linked
QuotaExceeded
PathNotInRoot       the path is outside the synced tree
ConflictUnresolved
Unavailable         the sync engine is not running
```

## Versioning

`org.openctl.CloudDrive1`. Additive within version 1.

## Security model

- The engine holds the account authorisation; consumers never see tokens.
- Files are encrypted in transit; at-rest encryption policy is decided with the backend design
  and recorded here when it is.
- `apps.files` must work normally when Cloud Drive is absent, disabled, or unreachable; the
  cloud surface is additive UI, never a dependency of the file manager's core function.
- Online-only placeholders must never silently download large files on a metered connection.

## Compatibility guarantees

- `GetFileStatus` is safe to call for any path and returns `unknown` outside the root rather
  than an error.
- Removing Cloud Drive leaves local files intact; the user is told exactly what stays on disk.
- Conflicts are never resolved silently; `keep-both` is always available.

## Tests

`/tests/integration/contracts/cloud-drive/` — including offline, quota-exceeded and
conflict paths, and a Files test with the engine absent.
