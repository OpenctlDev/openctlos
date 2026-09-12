# Contracts

A contract is the documented interface between two components. Crossing a component boundary
without a contract is forbidden (root `AGENTS.md`, section 5).

## Required sections

Every contract file states:

```text
Purpose
Provider
Consumers
Transport
API / schema
Inputs
Outputs
Errors
Versioning
Security model
Compatibility guarantees
Status
```

## Rules

1. **One provider.** Exactly one component implements a contract. Consumers may be many.
2. **Machine-readable where practical.** D-Bus introspection XML, OpenAPI, JSON Schema or
   protobuf lives next to the provider and is referenced here. Do not hand-copy a schema into
   several components; generate bindings.
3. **Additive change is cheap, breaking change is an ADR.** Adding an optional field or a new
   method is a minor revision. Removing or reinterpreting anything requires a new interface
   version and an ADR.
4. **Contract tests decide disputes.** If a provider and a consumer disagree, the test in
   `/tests/integration/contracts/<name>/` is authoritative.
5. **Absence is a valid state.** Every consumer must behave correctly when the provider is not
   running, not installed, or refused by the user. Optional services (Account, Cloud Drive,
   telemetry) make this common, not exceptional.
6. **No leaking implementation.** A contract must not expose the provider's internal library,
   file layout, or upstream project identity. That is what makes the provider replaceable.

## Index

| Contract | Provider | Main consumers |
|---|---|---|
| [shell-api](shell-api.md) | `desktop.shell` | shell surfaces |
| [display-service](display-service.md) | `desktop.compositor` | shell surfaces, Settings, `octl` |
| [session-api](session-api.md) | `core.accounts` + `desktop.compositor` | lockscreen, shell, Settings |
| [system-status](system-status.md) | `core` status aggregator | navbar, control center, `octl` |
| [network-status](network-status.md) | `core.networking` | system-status, Settings, `octl` |
| [audio-status](audio-status.md) | `core.base` audio stack | system-status, control center |
| [battery-status](battery-status.md) | `core.hardware` | system-status, control center, Settings |
| [notification-service](notification-service.md) | `desktop.shell.notifications` | applications, system services |
| [update-service](update-service.md) | `core.update` | `apps.updater`, `core.cli`, Settings |
| [store-api](store-api.md) | `services.store.backend` | `services.store.client`, `apps.store`, `core.cli` |
| [account-service](account-service.md) | `services.account.backend` | `apps.account`, Settings, installer, `core.cli` |
| [cloud-drive](cloud-drive.md) | `services.cloud-drive.sync-engine` | `apps.files`, control center, `core.cli` |

## Status vocabulary

```text
Draft       being designed; no implementation may be relied upon
Provisional implemented, may still change without a version bump
Stable      breaking changes require a new version and an ADR
```

Every contract in this directory is currently `Draft`.
