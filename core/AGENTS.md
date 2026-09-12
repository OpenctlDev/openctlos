# Component — `core`

OpenctlOS Core: the shared foundation both editions are built from.

Path: `core` · Edition: `core` · Status: `architecture-only` · Task prefix: `CORE`

Read `/AGENTS.md` first. This file adds rules for everything under `core/`.

## Owns

- The definition of what Core contains, and the boundary between Core and the editions.
- Coordination between core subsystems: `boot`, `base`, `hardware`, `networking`,
  `security`, `accounts`, `update`, `recovery`, `cli`.
- The edition profile mechanism (`core/base/profiles/`) that expresses the few differences
  between User and Server without forking Core.

## Does not own

- The desktop session, shell or system applications (`desktop/`, `apps/`).
- Server roles and server-only services (`server/`).
- Image assembly (`build/`) or package definitions (`packaging/`).

## The rule that matters most

**Core must build and boot with no `desktop/`, `apps/` or `server/` content present**
(ADR-0006). This is a build-time test, not a convention. A Core component may never depend
on a `user`-scoped component; `./dev doctor` fails the build if one does.

If both editions need something, it lives here exactly once. If only the desktop needs it,
it does not belong here at all.

## Subsystems

| Path | Component | Owns |
|---|---|---|
| `core/boot` | `core.boot` | Bootloader, boot entries, measured boot, boot branding |
| `core/base` | `core.base` | Init, filesystem layout, identity, audio, status aggregator |
| `core/hardware` | `core.hardware` | Detection, firmware, GPU enablement, power and thermal |
| `core/networking` | `core.networking` | Connectivity, DNS, VPN, firewall defaults |
| `core/security` | `core.security` | Secure Boot, TPM, encryption, MAC policy, credential store |
| `core/accounts` | `core.accounts` | Local users, guest sessions, PAM, session lifecycle |
| `core/update` | `core.update` | Transactional updates, verification, rollback |
| `core/recovery` | `core.recovery` | Recovery environment and its actions |
| `core/cli` | `core.cli` | `octl` |

Work inside one subsystem. Read its `CONTEXT.md`, not this whole directory.

## Interfaces Core provides

`system-status`, `network-status`, `audio-status`, `battery-status`, `session-api`,
`update-service`, plus the credential store and sandbox policy from `core.security`.

Everything a shell surface or an application needs from Core comes through one of those
contracts. A component outside Core that reads a Core implementation detail is a defect.

## Architecture constraints

- No Core component may assume a graphical session exists.
- No Core component may require network access to complete its primary function.
- Edition-specific behaviour goes in a declared edition profile, never in scattered
  conditionals.
- Base-distribution specifics stay in `core/base` and `build/`, so that ADR-0001's fallback
  stays affordable.

## Commands

```bash
./dev build core
./dev test core
./dev image core
./dev context core.update
```

## Before you finish

Checklist in `/AGENTS.md` section 13. Update this component's `STATUS.md` and the
subsystem's own `STATUS.md`, and say plainly whether Core still boots without the editions.
