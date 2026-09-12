# Context — `infrastructure.proxmox`

The development lab.

Read in this order:

1. `/AGENTS.md`
2. `/infrastructure/proxmox/AGENTS.md`
3. `/infrastructure/proxmox/STATUS.md`
4. `/infrastructure/proxmox/VMS.md`
5. `/infrastructure/proxmox/NETWORK.md`
6. `/infrastructure/proxmox/TASKS.md`

Why the lab exists:

- `/docs/BUILDING.md` — builds must be reproducible, and run somewhere
- `/docs/TESTING.md` — system, boot and desktop tiers need disposable machines

Access:

Credentials are read from a git-ignored `.env` at the repository root. Variable names are in
`.env.example`. Never print a credential into a log, a commit, or a document.

Boundaries:

Unrelated workloads run on the same host. Read `AGENTS.md` section "Hard safety rules"
before touching anything.
