# Contract — Notification Service

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Deliver notifications from applications and system services to the user, with history, do not
disturb, and per-application policy.

## Provider

`desktop.shell.notifications`

## Consumers

Any application (including sandboxed ones, through the portal), `core.update`,
`services.store.client`, `services.cloud-drive.client`, `core.hardware` (low battery).

## Transport

`org.freedesktop.Notifications` for compatibility with existing applications, plus
`org.openctl.Notifications1` for Openctl-specific capabilities. Sandboxed applications reach
both through `desktop/portals`.

## API / schema

`desktop/shell/notifications/contracts/org.openctl.Notifications1.xml`

```text
Methods
  Notify(appId: s, replacesId: u, summary: s, body: s, actions: as,
         hints: a{sv}, timeout: i) -> (u id)
  Close(id: u) -> ()
  GetHistory(limit: u) -> (a{sv}[])
  SetDoNotDisturb(enabled: b, until: x) -> ()
  SetAppPolicy(appId: s, policy: a{sv}) -> ()

Hints understood
  urgency         u   0 low, 1 normal, 2 critical
  category        s   e.g. device, transfer.complete, update.available
  image-path      s
  transient       b   not stored in history
  progress        d   0.0-1.0 for ongoing operations
  privacy         s   public|sensitive   sensitive bodies are hidden on the lockscreen

Signals
  ActionInvoked(id: u, actionKey: s)
  Closed(id: u, reason: u)      1 expired, 2 dismissed, 3 closed by caller, 4 undefined
  DoNotDisturbChanged(enabled: b)
```

## Errors

```text
InvalidNotification    missing summary, or malformed actions
RateLimited            an application exceeded its budget; the notification is dropped
NotPermitted           sandboxed caller without a notification grant
```

## Versioning

The freedesktop interface follows its own specification and must stay compatible.
`org.openctl.Notifications1` is additive within version 1.

## Security model

- `summary`, `body` and action labels are untrusted application text. They are rendered as
  plain text with no markup interpretation and no embedded links unless the hint declares an
  action.
- Critical urgency does not bypass do not disturb by itself; only a system-owned category may,
  and that list lives in the provider.
- `privacy: sensitive` content is hidden on the lockscreen, showing only the application name.
- Per-application rate limits prevent a runaway application from flooding the session.

## Compatibility guarantees

- A notification with no actions and no hints always works.
- History is per user and is cleared on logout only if the user asked for that in Settings.
- An unknown hint is ignored, never an error.

## Tests

`/tests/integration/contracts/notification-service/`
