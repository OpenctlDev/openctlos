# core.update

The update service. It fetches a new system image, verifies it, stages it as a second
deployment, switches the boot entry, checks the system's health after the reboot, and either
commits the new deployment or rolls back to the previous one.

## Why it exists as its own component

Updating is the highest-risk thing an operating system does to itself. Isolating it means
the logic has one owner, one contract, one test suite, and no user interface mixed into it.
`apps/updater`, `octl` and Settings are all thin clients of the same service, so a fix
benefits every front end and the Server edition at once.

## From the outside

```text
org.openctl.Update1   state, progress, current/available/previous versions,
                      check, download, apply, rollback, pin, channel, offline apply
```

Full interface: `/docs/contracts/update-service.md`.

## Guarantees

- Nothing unverified is ever staged.
- A rollback target exists until the new deployment is committed.
- A failed health check rolls back without user action, and the reason is recorded.

## Deeper documentation

- `/docs/UPDATES.md` — the model
- `/docs/adr/ADR-0004-update-architecture.md` — the decision and its alternatives
- `AGENTS.md` — how to work here, including the rules that must not be broken
