# Context — `build`

Image, rootfs and ISO build definitions.

Read in this order:

1. `/AGENTS.md`
2. `/docs/BUILDING.md`
3. `/build/AGENTS.md`
4. `/build/STATUS.md`
5. `/build/TASKS.md`

Decisions that constrain the build:

- ADR-0001 — base distribution and image model (the build's whole shape)
- ADR-0004 — update architecture, which requires digest-addressed images
- ADR-0006 — shared-core model: Core must build with no edition content

Neighbours:

- `packaging` — what content exists to put in an image
- `platform` — architecture-specific inputs
- `infrastructure.proxmox` — the machines builds and tests run on

You do not need `desktop/`, `apps/` or `services/` implementation detail to work here; you
need the artifacts they produce and the content lists in `packaging/`.
