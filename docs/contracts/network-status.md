# Contract — Network Status

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Report connectivity state and allow connection management, without exposing the underlying
network stack to consumers.

## Provider

`core.networking`

## Consumers

`core` system-status aggregator, `apps.settings`, `desktop.shell.control-center`, `core.cli`
(`octl network ...`), `installer`.

## Transport

D-Bus `org.openctl.Network1`, system bus.

## API / schema

`core/networking/contracts/org.openctl.Network1.xml`

```text
Properties
  Connectivity   s        none|portal|limited|full
  Primary        a{sv}    active connection summary
  Devices        a{sv}[]  per-device state
  Metered        b

Connection summary
  type       s   ethernet|wifi|wwan|vpn|bridge
  name       s   user-visible name; SSID for wifi
  state      s   disconnected|connecting|connected|failed
  ipv4       s   may be empty
  ipv6       s   may be empty
  signal     u   0-100, wifi and wwan only
  security   s   open|wep|wpa2|wpa3|enterprise, wifi only
  vpnActive  b

Methods
  ListAccessPoints(device: s) -> (a{sv}[])
  Connect(device: s, target: s, secrets: a{sv}) -> (o)   returns a request handle
  Disconnect(device: s) -> ()
  Forget(profileId: s) -> ()
  SetMetered(profileId: s, metered: b) -> ()

Signals
  StateChanged()
  ConnectionFailed(device: s, reason: s)
  SecretsRequired(handle: o, kind: s)
```

## Inputs

Connection requests with secrets supplied out of band through `SecretsRequired`, so that
credentials never appear in a property or a signal payload.

## Outputs

Connectivity state, device and connection state, access point lists, failure reasons.

## Errors

```text
UnknownDevice
InvalidSecrets
NotPermitted        caller lacks the network-admin polkit action
Busy                another request is in progress for this device
Unavailable         network service not running
```

## Versioning

`org.openctl.Network1`. Adding a device type or a state value is additive; consumers must
treat unknown enum values as `unknown` and keep working.

## Security model

- Read-only properties are available to the session.
- Mutating methods require a polkit authorisation; the Server edition can grant it to
  administrators non-interactively for automation.
- Secrets are never returned by any method, never logged, and are stored by the credential
  store in `core.security`.
- Saved-network lists are not exposed through `system-status`.

## Compatibility guarantees

- `Connectivity` values are stable; new values will not be introduced within version 1.
- A device that disappears is removed from `Devices` and generates `StateChanged`.

## Tests

`/tests/integration/contracts/network-status/`
