# Contract — Battery Status

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Report power source, battery state and power-profile capability, so indicators and power
settings behave identically everywhere and degrade correctly on machines with no battery.

## Provider

`core.hardware`

## Consumers

`core` system-status aggregator, `desktop.shell.control-center`, `apps.settings`,
`desktop.shell.lockscreen`, `core.cli`.

## Transport

D-Bus `org.openctl.Power1`, system bus.

## API / schema

`core/hardware/contracts/org.openctl.Power1.xml`

```text
Properties
  OnBattery        b
  Batteries        a{sv}[]
  Profile          s        performance|balanced|power-saver
  AvailableProfiles as
  ThermalState     s        normal|warm|hot|critical
  LidPresent       b

Battery record
  id             s
  present        b
  percentage     d     0-100
  state          s     charging|discharging|full|not-charging|unknown
  timeToEmpty    x     seconds, -1 when unknown
  timeToFull     x     seconds, -1 when unknown
  health         d     0-100, -1 when unknown
  energyRate     d     watts, may be negative while charging

Methods
  SetProfile(profile: s) -> ()

Signals
  Changed()
  ProfileChanged(profile: s)
  LowBattery(level: s)     low|critical|action
```

## Errors

```text
UnknownProfile
NotPermitted      caller lacks the power-admin action
Unavailable       power service not running
```

## Versioning

`org.openctl.Power1`. New profiles may appear only in `AvailableProfiles`; consumers must not
hard-code the profile list.

## Security model

Read-only for the session. `SetProfile` requires the active session or the power-admin polkit
action. No user-identifying data is exposed.

## Compatibility guarantees

- A machine with no battery reports `Batteries` empty and `OnBattery` false; it never
  fabricates a battery.
- `-1` means unknown for every time and health field; consumers must handle it rather than
  showing a nonsense value.
- `LowBattery` thresholds are policy owned by `core.hardware`, not by indicators.

## Tests

`/tests/integration/contracts/battery-status/`
