# Contract — Session API

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Session lifecycle: who is logged in, locking and unlocking, switching users, and the
inhibition of idle, sleep and shutdown. The lockscreen, the shell and Settings all depend on
one definition of these transitions.

## Provider

`core.accounts` (session and seat management) together with `desktop.compositor` (which owns
the visual session).

## Consumers

`desktop.shell.lockscreen`, `desktop.shell` (session menu), `apps.settings`, `apps.account`,
`core.cli`, `core.update` (to request a reboot politely).

## Transport

D-Bus `org.openctl.Session1`, system bus.

## API / schema

`core/accounts/contracts/org.openctl.Session1.xml`

```text
Properties
  User          a{sv}   uid, name, displayName, avatarPath, isGuest, isAdmin
  State         s       active|locked|idle|switching
  IdleSince     x       seconds since epoch, -1 when not idle
  CanSwitchUser b
  CanSuspend    b
  CanHibernate  b
  Inhibitors    a{sv}[] who, what, why

Methods
  Lock() -> ()
  Unlock(credential: a{sv}) -> (b)
  SwitchUser() -> ()
  Logout(force: b) -> ()
  Suspend() -> ()
  Hibernate() -> ()
  Reboot(reason: s) -> ()
  PowerOff(reason: s) -> ()
  Inhibit(what: s, who: s, why: s) -> (h)     returns a file descriptor; closing it releases

Signals
  StateChanged(state: s)
  UnlockFailed(reason: s)
  PrepareForSleep(starting: b)
  PrepareForShutdown(starting: b)
```

## Errors

```text
InvalidCredential
TooManyAttempts        rate limited; the delay is reported in the error message
NotPermitted
Inhibited              a blocking inhibitor prevented the action, and is named
Unavailable
```

## Versioning

`org.openctl.Session1`. Additive changes only within version 1.

## Security model

- `Unlock` is the only path that accepts credentials, and it never returns them or logs them.
  Failures are rate-limited by the provider, not by the caller.
- The lockscreen must not be able to read the credential store; it passes credentials through
  to the provider.
- `Reboot` and `PowerOff` respect inhibitors unless `force` is used by an administrator.
- Guest sessions cannot switch users or administer the system.

## Compatibility guarantees

- `State` transitions are always signalled; a consumer never has to poll.
- An inhibitor is released when its file descriptor is closed, including on process death, so
  a crashed application cannot block sleep forever.

## Tests

`/tests/integration/contracts/session-api/`
