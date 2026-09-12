# Context — `core`

OpenctlOS Core: the shared foundation for the User and Server editions.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/core/AGENTS.md`
4. `/core/STATUS.md`
5. `/core/TASKS.md`

Then the subsystem you are actually working on:

```text
core/boot  core/base  core/hardware  core/networking  core/security
core/accounts  core/update  core/recovery  core/cli
```

Each has its own `CONTEXT.md`. Read that one instead of this directory.

Contracts Core provides:

- `/docs/contracts/system-status.md`
- `/docs/contracts/network-status.md`
- `/docs/contracts/audio-status.md`
- `/docs/contracts/battery-status.md`
- `/docs/contracts/session-api.md`
- `/docs/contracts/update-service.md`

Relevant ADRs:

- ADR-0001 — base distribution and image model
- ADR-0004 — update architecture
- ADR-0006 — shared-core model

Do not read `desktop/`, `apps/` or `server/` for Core work. If you think you need them, the
boundary is wrong, and that is the finding to report.
