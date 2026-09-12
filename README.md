# OpenctlOS

*The lightweight OS for all.*

A modular Linux-based operating-system product built from one shared core into two editions,
on two architectures.

```text
OpenctlOS
├── OpenctlOS User      (x86_64, arm64)   desktop edition
└── OpenctlOS Server    (x86_64, arm64)   terminal-first edition
        └── shared OpenctlOS Core
```

Status: **Phase 0 — repository and architecture foundation.** No bootable image exists yet.
See [STATUS.md](STATUS.md) for the honest current state and [ROADMAP.md](ROADMAP.md) for
where it is going.

---

## What this is

- A real distribution with its own core, update model, packaging policy and release
  engineering — not a theme or a re-skin.
- A desktop edition with a custom Openctl Shell and design system, built for smooth,
  GPU-accelerated, responsive interaction across low-end to workstation hardware.
- A server edition sharing the same core, with no desktop dependencies, usable fully offline.
- Optional Openctl Account and Openctl Cloud Drive integration. Local-only operation is
  always a first-class path.

## What this is not

- Not a macOS clone.
- Not a single monolithic codebase. Components are separated by documented contracts.
- Not dependent on any one person's or agent's memory. See [AGENTS.md](AGENTS.md).

---

## Repository map

| Area | Path | Purpose |
|---|---|---|
| Agent rules | [AGENTS.md](AGENTS.md) | How to work in this repository |
| Component index | [docs/COMPONENTS.md](docs/COMPONENTS.md) | Find the right subsystem |
| Architecture | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | The big picture |
| Decisions | [docs/adr/](docs/adr/) | Architecture Decision Records |
| Contracts | [docs/contracts/](docs/contracts/) | Cross-component interfaces |
| Registry | [components.yaml](components.yaml) | Machine-readable component list |

Source areas: `core/`, `desktop/`, `apps/`, `services/`, `server/`, `installer/`,
`packaging/`, `platform/`, `build/`, `infrastructure/`, `tests/`, `tools/`.

---

## Getting started

```bash
./dev setup          # check host prerequisites
./dev components     # list every component and its id
./dev context desktop.shell.navbar
```

`./dev context <component>` prints exactly what to read to work on that component. That is
the intended entry point for both engineers and AI agents.

Build and test commands are documented per component and wired through `./dev`:

```bash
./dev build <component>
./dev test  <component>
./dev lint
./dev doctor          # validate repository documentation and registry
```

Image and VM commands (`./dev image user`, `./dev vm server`) land in Phase 1; see
[docs/BUILDING.md](docs/BUILDING.md).

---

## Documentation

| Document | Contents |
|---|---|
| [docs/PRODUCT.md](docs/PRODUCT.md) | What the product is, for whom, and its principles |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Layers, editions, component relationships |
| [docs/DESIGN.md](docs/DESIGN.md) | The Openctl design language |
| [docs/SECURITY.md](docs/SECURITY.md) | Boot, signing, sandboxing, credentials, updates |
| [docs/PACKAGING.md](docs/PACKAGING.md) | System packages vs applications |
| [docs/UPDATES.md](docs/UPDATES.md) | Transactional update and rollback model |
| [docs/RECOVERY.md](docs/RECOVERY.md) | The Openctl recovery environment |
| [docs/BUILDING.md](docs/BUILDING.md) | How images are produced |
| [docs/TESTING.md](docs/TESTING.md) | Test tiers and gates |
| [docs/RELEASES.md](docs/RELEASES.md) | Channels, versioning, release process |
| [docs/ARM.md](docs/ARM.md) | ARM64 strategy |
| [docs/SERVER.md](docs/SERVER.md) | Server edition |
| [docs/USER-EDITION.md](docs/USER-EDITION.md) | User (desktop) edition |
| [docs/PROJECT-BRIEF.md](docs/PROJECT-BRIEF.md) | The founding specification, kept for intent and history |

---

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md). The short version:
work inside one component, go through contracts, update `STATUS.md` and `TASKS.md`, and
leave the repository able to explain itself without you.

## Licence

Not yet selected. Tracked as an open decision in [STATUS.md](STATUS.md); it will be recorded
as an ADR before the first public release artifact.
