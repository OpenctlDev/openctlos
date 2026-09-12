# OpenctlOS Status

Last reviewed: 2026-09-12

Current milestone: **v0.1 — Core Prototype** (Phase 0 in progress)

This file is a high-level overview only. Each component keeps its own `STATUS.md`; this one
links to them rather than duplicating them.

---

## Milestone progress

| Phase | Scope | State |
|---|---|---|
| Phase 0 | Repository + architecture foundation | In progress |
| Phase 1 | OpenctlOS Core boots | Image builds; boot not attempted |
| Phase 2 | Desktop foundation | Not started |
| Phase 3 | Server image | Not started |
| Phase 4 | Installer | Not started |
| Phase 5 | Updates + recovery | Not started |

---

## Area status

| Area | State | Detail |
|---|---|---|
| Repository structure | Established | [AGENTS.md](AGENTS.md), [components.yaml](components.yaml) |
| Architecture decisions | Proposed, not accepted | [docs/adr/](docs/adr/) ADR-0001 … ADR-0006 |
| Core | Image builds and identifies itself | [core/STATUS.md](core/STATUS.md) |
| Desktop | Architecture only | [desktop/STATUS.md](desktop/STATUS.md) |
| Apps | Architecture only | [apps/STATUS.md](apps/STATUS.md) |
| Services | Contracts drafted | [services/STATUS.md](services/STATUS.md) |
| Server | Architecture only | [server/STATUS.md](server/STATUS.md) |
| Installer | Not started | [installer/STATUS.md](installer/STATUS.md) |
| Packaging | Policy drafted | [packaging/STATUS.md](packaging/STATUS.md) |
| Build system | `./dev image core` works | [build/STATUS.md](build/STATUS.md) |
| ARM64 | Research, no hardware in the lab | [docs/ARM.md](docs/ARM.md) |
| Infrastructure (Proxmox) | Audited, blocked on host memory | [infrastructure/proxmox/STATUS.md](infrastructure/proxmox/STATUS.md) |
| CI | Documentation validation only | [.github/workflows/](.github/workflows/) |

---

## Highest blockers

1. **ADR-0001 (base distribution) is unaccepted.** Half its gate is met: a Core image builds
   from a committed definition on the Fedora bootc base, and `bootc container lint` passes.
   The other half — booting it — is blocked on lab memory, so the ADR stays `Proposed`.
2. **ADR-0002 (compositor/desktop architecture) is unaccepted.** Shell work beyond the
   design system is blocked on it.
3. **No lab capacity.** The Proxmox node was audited on 2026-09-12: 24 threads and ample
   storage, but 3.4 GB of free memory, because an unrelated pre-existing VM reserves 85 GB
   of 94 GB without ballooning. That VM is the host owner's, not ours to change. Until it is
   resolved, no build host and no test VM can exist, which blocks `BUILD-001` and therefore
   `CORE-001`. Details and sizing: `infrastructure/proxmox/STATUS.md`.
4. **No signing infrastructure.** Update and packaging work cannot be validated end to end
   until key custody is decided (`docs/SECURITY.md`).

---

## Open decisions not yet captured in an ADR

- Project licence (affects packaging and redistribution of the base).
- Trademark/branding policy for the Openctl name in derived images.
- Telemetry policy: `services/telemetry` exists as a directory with a documented
  opt-in-only stance; the concrete data schema is undecided.

---

## Next recommended action

1. Accept or reject **ADR-0001** by running the Phase 1 boot experiment
   (`BUILD-001`, then `CORE-001` … `CORE-003` in `core/TASKS.md`).
2. Resolve the lab memory constraint with the host's owner (see blocker 3). This is the
   gate on all Phase 1 work.
3. `BUILD-002` — make builds reproducible: two builds of one commit still differ, because
   the build date is injected into the image.
