# Component — `core.update`

Transactional image updates: verification, staging, health checks, rollback.

Path: `core/update` · Edition: `core` · Status: `architecture-only` · Task prefix: `UPDATE`

Read first: `/AGENTS.md`, `/core/AGENTS.md`, `/docs/UPDATES.md`, ADR-0004.

## Owns

- The update state machine (`idle → checking → downloading → verifying → staged →
  pending-reboot → applying → validating → committed | failed | rolled-back`).
- Artifact download, signature verification and digest verification.
- Deployment staging and the request to switch the default boot entry.
- Post-boot health checks (`core/update/health/`) and automatic rollback.
- Update channels, automatic-update policy, and the offline artifact path.
- The `update-service` contract.

## Does not own

- Boot entries themselves — `core.boot` owns them; this component asks.
- Signing keys and signing infrastructure — `packaging/signing` and `docs/SECURITY.md`.
- Any user interface — `apps/updater` and `octl` are clients of the contract.
- The recovery environment — `core.recovery` handles what rollback cannot.

## Non-negotiable rules

1. **Verify before staging.** An artifact that fails signature or digest verification is
   discarded. There is no code path that stages unverified content, including the offline
   path and development builds.
2. **Never mutate the running system.** A new deployment is written alongside it.
3. **Always keep a rollback target** until the new deployment is committed.
4. **Report the phase.** Every failure names the phase it happened in. A failure with no
   phase is a defect, not a log-formatting issue.
5. **Do not reboot on your own** outside an explicitly configured window.
6. **A twice-failed deployment is not offered again** without an explicit override.

## Interfaces

Provides: `docs/contracts/update-service.md`
(`core/update/contracts/org.openctl.Update1.xml`).

Consumes: boot-entry management from `core.boot`, key material and verification primitives
from `core.security`.

Clients: `apps.updater`, `core.cli`, `apps.settings`, `core.recovery`, and the system-status
aggregator (state and pending version only).

## Health checks

A check lives in `core/update/health/` and is a small, fast, deterministic program that
returns pass or fail with a reason. Rules: no network dependency unless the machine has a
configured network; no check that can hang; every check runs within the boot deadline; a new
check must state its false-positive risk in its own file.

## Testing

- Unit tests for the state machine, including every invalid transition.
- Contract tests in `/tests/integration/contracts/update-service/`.
- A system test that deliberately breaks a deployment and requires unattended rollback. This
  test is a release gate, not an optional extra.

## Commands

```bash
./dev build core.update
./dev test core.update
./dev context core.update
```

## Before you finish

Checklist in `/AGENTS.md` section 13, plus: state the effect of your change on the rollback
guarantee in `STATUS.md`, even when the effect is none.
