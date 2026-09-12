# Contract — System Status

Status: Draft
Last reviewed: 2026-09-12

## Purpose

One aggregated, read-mostly view of system state for shell surfaces, so that a surface such as
the navbar does not talk to five different subsystems or parse their internals.

## Provider

`core` status aggregator (implemented in `core/base/status/`), which consumes the
network-status, audio-status and battery-status contracts and the display service.

## Consumers

`desktop.shell.navbar`, `desktop.shell.control-center`, `desktop.shell.lockscreen`,
`apps.system-monitor` (summary only), `core.cli`.

## Transport

D-Bus `org.openctl.SystemStatus1`, system bus with session-scoped filtering.

## API / schema

`core/base/contracts/org.openctl.SystemStatus1.xml`

```text
Properties
  Network   a{sv}   see network-status contract (summary projection)
  Audio     a{sv}   see audio-status contract
  Battery   a{sv}   see battery-status contract; absent on desktops
  Power     a{sv}   profile: performance|balanced|power-saver, thermal: normal|warm|hot
  Storage   a{sv}   per-mount free space for mounts flagged user-visible
  Updates   a{sv}   see update-service contract (state + pending version only)
  Time      a{sv}   timezone, ntpSynchronised
  Identity  a{sv}   edition, version, imageDigest, architecture, hostname

Signals
  Changed(section: s)     one of the property names above
```

Each section mirrors a projection of its owning contract. The aggregator adds no semantics of
its own; if a value is missing upstream, the section reports `available: false` rather than a
fabricated value.

## Inputs

None from consumers. This contract is read-only: actions belong to the owning contract (for
example changing the network goes to `network-status`'s provider, not here).

## Outputs

Current state per section, plus change signals.

## Errors

```text
UnknownSection
Unavailable        aggregator not running
```

A consumer that cannot reach the aggregator renders its indicators in an explicit unknown
state. It must never display stale values as if they were current.

## Versioning

`org.openctl.SystemStatus1`. Sections may be added. Fields inside a section follow the
versioning of the owning contract.

## Security model

Read-only and non-sensitive by construction: no credentials, no SSIDs of saved-but-not-active
networks, no account identifiers. Anything sensitive stays in the owning service behind its
own authorisation.

## Compatibility guarantees

- A section that is not applicable to the hardware is absent, not zero-valued.
- `available: false` is always a valid value for any section.
- Polling is never required; `Changed` fires for every meaningful transition.

## Tests

`/tests/integration/contracts/system-status/`
