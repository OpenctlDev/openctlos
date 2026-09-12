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
| Phase 1 | OpenctlOS Core boots | **Boots on x86_64 in the lab** |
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
| Core | Boots and identifies itself | [core/STATUS.md](core/STATUS.md) |
| Desktop | Architecture only | [desktop/STATUS.md](desktop/STATUS.md) |
| Apps | Architecture only | [apps/STATUS.md](apps/STATUS.md) |
| Services | Contracts drafted | [services/STATUS.md](services/STATUS.md) |
| Server | Architecture only | [server/STATUS.md](server/STATUS.md) |
| Installer | Not started | [installer/STATUS.md](installer/STATUS.md) |
| Packaging | Policy drafted | [packaging/STATUS.md](packaging/STATUS.md) |
| Build system | `./dev image core` and `./dev disk core` work | [build/STATUS.md](build/STATUS.md) |
| ARM64 | Research, no hardware in the lab | [docs/ARM.md](docs/ARM.md) |
| Infrastructure (Proxmox) | Audited, blocked on host memory | [infrastructure/proxmox/STATUS.md](infrastructure/proxmox/STATUS.md) |
| CI | Documentation validation only | [.github/workflows/](.github/workflows/) |

---

## Highest blockers

1. **ADR-0001 (base distribution) is unaccepted**, but two of its six criteria are now met by
   evidence: the Core image builds from a committed definition, and it boots unattended in
   the lab and reports its own identity. Rollback between deployments (`CORE-003`) and an
   arm64 image remain open.
2. **ADR-0002 (compositor/desktop architecture) is unaccepted.** Shell work beyond the
   design system is blocked on it.
3. **Builds are not reproducible** (`BUILD-002`): the build date is injected into the image,
   so two builds of one commit produce different digests. Until that is fixed, a digest
   identifies an artifact but does not prove what produced it.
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

1. `CORE-003` — stage a second image and roll back to the first. That is the last large
   piece of evidence ADR-0001 needs before it can be accepted.
2. `BUILD-002` — reproducible builds.
3. `CORE-002` — network and users from the image definition rather than from the disk-build
   customisation.
