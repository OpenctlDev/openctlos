# Contract — Display Service

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Enumerate outputs and their properties, and apply display configuration, without any consumer
knowing which compositor is in use.

## Provider

`desktop.compositor`

## Consumers

`desktop.shell.*` (per-output surfaces), `apps.settings` (display settings), `core.cli`
(`octl display list`), `installer` (first-boot display setup).

## Transport

D-Bus `org.openctl.Display1`, session bus.

## API / schema

`desktop/compositor/contracts/org.openctl.Display1.xml`

```text
Properties
  Outputs  a{sv}[]   array of output records

Output record
  id            s    stable identifier derived from connector + EDID
  connector     s    e.g. DP-1
  make          s
  model         s
  serial        s    may be empty
  enabled       b
  primary       b
  position      (ii) logical x, y
  mode          (uud) width, height, refresh in Hz
  modes         (uud)[]
  scale         d    fractional allowed
  transform     s    normal|90|180|270|flipped*
  vrr           s    off|on|automatic
  hdr           s    off|on  (unsupported outputs always report off)
  colorProfile  s    profile identifier, may be empty
  physicalSize  (uu) millimetres

Methods
  Configure(config: a{sv}) -> ()     apply an atomic configuration to all outputs
  Test(config: a{sv}) -> (b, s)      validate without applying
  Identify() -> ()                   show an identifying overlay on each output

Signals
  OutputsChanged()                   hotplug, mode change, or applied configuration
```

## Inputs

A complete desired configuration. Partial configuration is rejected: callers read the current
state, modify it, and submit the whole set, which makes concurrent edits detectable.

## Outputs

The current output set and change notifications.

## Errors

```text
InvalidConfiguration   unsupported mode, overlapping or non-contiguous layout
Conflict               state changed since the caller read it
NotPermitted           caller may not configure displays
Unavailable            no compositor session
```

## Versioning

`org.openctl.Display1`. New optional fields in an output record are additive; consumers must
ignore fields they do not know. Removing a field or changing its meaning means `Display2`.

## Security model

Session-scoped. Only clients in the active graphical session may call `Configure`. Sandboxed
applications have read access only through a portal, never to `Configure`.

## Compatibility guarantees

- `id` is stable across reboots and cable changes for the same physical display.
- Reading `Outputs`, modifying, and calling `Configure` is always a valid pattern.
- `Test` never applies anything.

## Tests

`/tests/integration/contracts/display-service/` — including hotplug, mixed-scale multi-monitor
and rejected-configuration cases.
