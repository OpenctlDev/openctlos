# Contract — Update Service

Status: Draft
Last reviewed: 2026-09-12
Governing decision: ADR-0004

## Purpose

Expose the transactional update state machine — check, download, verify, stage, reboot,
validate, commit or roll back — so that every front end shares one implementation.

## Provider

`core.update`

## Consumers

`apps.updater`, `core.cli` (`octl system update|rollback`), `apps.settings`,
`core` system-status aggregator, `core.recovery`.

## Transport

D-Bus `org.openctl.Update1`, system bus.

## API / schema

`core/update/contracts/org.openctl.Update1.xml`

```text
Properties
  State           s      idle|checking|downloading|verifying|staged|pending-reboot|
                         applying|validating|failed|rolled-back
  Channel         s      dev|preview|stable
  Current         a{sv}  version, imageDigest, deployedAt, committed, signedBy
  Available       a{sv}  version, imageDigest, size, releaseNotesUrl, requiresReboot
  Previous        a{sv}  the rollback target, empty when none exists
  Progress        d      0.0-1.0 for the active phase
  LastError       a{sv}  phase, code, message, timestamp
  AutomaticPolicy a{sv}  downloadOnMetered, autoReboot, rebootWindow

Methods
  Check() -> ()
  Download() -> ()
  Apply() -> ()                 stage and set the boot entry
  Cancel() -> ()                only valid while checking or downloading
  Rollback() -> ()              boot the previous deployment
  Pin(imageDigest: s) -> ()     stay on a digest; Server fleets
  SetChannel(channel: s) -> ()
  SetAutomaticPolicy(policy: a{sv}) -> ()
  ApplyOffline(path: s) -> ()   verify and stage a signed artifact from local media

Signals
  StateChanged(state: s)
  ProgressChanged(progress: d)
  Failed(phase: s, code: s, message: s)
  HealthCheckResult(passed: b, failures: as)
```

## Inputs

Explicit user or operator intent. The service never applies an update the policy did not
authorise, and never reboots on its own outside a configured window.

## Outputs

State, progress, the available and previous versions, verification results, health-check
results.

## Errors

```text
VerificationFailed     signature or digest mismatch; the artifact is discarded
InsufficientSpace      required and available bytes are both reported
NotPermitted
InvalidState           the method is not valid in the current state
NetworkUnavailable
DeploymentFailed       staging failed; the system is unchanged
```

Every error names the phase it occurred in. A generic failure with no phase is a defect.

## Versioning

`org.openctl.Update1`. The interface is deliberately mechanism-neutral so that a change of
update mechanism (ADR-0004 fallback) does not break consumers.

## Security model

- Verification happens inside the provider, before staging, and is not delegated to callers.
- `Apply`, `Rollback`, `Pin`, `SetChannel` and `SetAutomaticPolicy` require the update-admin
  polkit action; read-only properties are available to the session.
- `signedBy` reports the key identity so that a development-signed image is visibly untrusted.
- `ApplyOffline` verifies with the same key path as a network artifact; there is no
  unverified installation path.

## Compatibility guarantees

- `State` values are stable within version 1.
- `Previous` empty means rollback is unavailable, and consumers must disable the action rather
  than failing at call time.
- Health-check failures are always reported, whether or not the rollback succeeded.

## Tests

`/tests/integration/contracts/update-service/` and the deliberately broken update in
`/tests/system/`.
