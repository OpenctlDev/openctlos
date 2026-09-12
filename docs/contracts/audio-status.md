# Contract — Audio Status

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Expose audio devices, volume and mute state, and per-application streams, so that shell
surfaces and Settings do not depend on the audio server's own API.

## Provider

`core.base` audio stack integration (`core/base/audio/`).

## Consumers

`core` system-status aggregator, `desktop.shell.control-center`, `apps.settings`, `core.cli`.

## Transport

D-Bus `org.openctl.Audio1`, session bus.

## API / schema

`core/base/contracts/org.openctl.Audio1.xml`

```text
Properties
  DefaultSink     a{sv}    id, name, volume (0.0-1.5), muted, port, icon
  DefaultSource   a{sv}    same shape
  Sinks           a{sv}[]
  Sources         a{sv}[]
  Streams         a{sv}[]  id, appId, name, volume, muted, sinkId

Methods
  SetVolume(target: s, volume: d) -> ()
  SetMuted(target: s, muted: b) -> ()
  SetDefault(kind: s, id: s) -> ()      kind: sink|source
  SetStreamSink(streamId: s, sinkId: s) -> ()

Signals
  Changed(section: s)
  DeviceAdded(id: s)
  DeviceRemoved(id: s)
```

Volume is linear 0.0–1.5; anything above 1.0 is amplification and must be shown as such.

## Errors

```text
UnknownTarget
InvalidVolume       outside 0.0-1.5
NotPermitted        sandboxed caller without an audio-control grant
Unavailable         audio stack not running
```

## Versioning

`org.openctl.Audio1`. Adding fields to a device record is additive.

## Security model

Session-scoped. Sandboxed applications may control their own streams only; global device
control requires the shell session or an explicit portal grant. Stream names come from
applications and are untrusted text: consumers must render them as plain text, never as markup.

## Compatibility guarantees

- `volume` is always linear, never a dB value or a percentage string.
- Removing a device always emits `DeviceRemoved` before it disappears from the list.

## Tests

`/tests/integration/contracts/audio-status/`
