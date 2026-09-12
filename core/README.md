# OpenctlOS Core

The shared foundation of both OpenctlOS editions: it boots the machine, brings up hardware
and networking, manages users and sessions, secures the system, updates it transactionally,
recovers it when an update fails, and exposes all of that through `octl`.

Core is a product boundary, not a folder convention. The User and Server editions add layers
on top of it (ADR-0006); neither forks it, and neither is required for it to work.

## What is inside

```text
boot/        bootloader, boot entries, measured boot, boot branding
base/        init, filesystem layout, identity, audio, system-status aggregator
hardware/    detection, firmware, GPU enablement, power and thermal
networking/  connectivity, DNS, VPN, firewall defaults
security/    Secure Boot, TPM, encryption, MAC policy, credential store
accounts/    local users, guest sessions, PAM, session lifecycle
update/      transactional updates, verification, health checks, rollback
recovery/    recovery environment and its actions
cli/         octl
```

## What Core guarantees

- It boots and is fully usable with no desktop, no server role, and no network.
- Every capability an edition needs from it is reachable through a documented contract.
- An update either applies or does not; a failed update rolls back without user action.

## Where to start

`CONTEXT.md` in the subsystem you are working on. `core/AGENTS.md` for the rules that apply
to all of Core. `/docs/ARCHITECTURE.md` for how Core sits under the editions.
