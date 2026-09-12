# Changelog

All notable changes to OpenctlOS are recorded here. Component-level detail belongs in each
component's own `CHANGELOG.md`; this file records repository- and product-level changes.

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning: see [docs/RELEASES.md](docs/RELEASES.md).

## [Unreleased]

### Added

- Repository foundation: root `AGENTS.md`, `README.md`, `STATUS.md`, `ROADMAP.md`,
  `CONTRIBUTING.md`.
- Component documentation hierarchy (`AGENTS.md`, `CONTEXT.md`, `README.md`, `STATUS.md`,
  `TASKS.md`, `component.yaml`) across core, desktop, apps, services, server, installer,
  packaging, platform, build, infrastructure, tests and tools.
- Machine-readable component registry `components.yaml` and the component index
  `docs/COMPONENTS.md`.
- Cross-component contracts under `docs/contracts/`.
- Architecture Decision Records ADR-0001 … ADR-0006, all in `Proposed` state.
- `./dev` developer entry point: `setup`, `components`, `component`, `context`
  (`--bundle`), `build`, `test`, `lint`, `doctor`.
- `tools/validate_repo.py` documentation and registry validator, wired into CI.
- Task infrastructure under `.tasks/` with stable task IDs.
- Proxmox development lab audited read-only (`PROX-001`): capacity, storage, networks and
  the existing VM inventory recorded in `infrastructure/proxmox/`.
- Lab build host `openctlos-build-x86` (VM 101) and `infrastructure/proxmox/scripts/lab.py`
  for reaching the node and our guests.
- OpenctlOS Core image definition (`build/images/core/`) and `./dev image core`
  (`BUILD-001`): Fedora bootc base pinned by digest, Openctl identity, in-image build record.
- `octl system info` with `--json` (`core/cli/src/octl`) and its tests.
- Bootable disk images (`./dev disk core`) via bootc-image-builder, and a guard that refuses
  to build a disk from an image that does not match the sources.
- `core/base/src/openctl-identity`: publishes system identity at boot to
  `/run/openctl/deployment`, readable without root.
- **OpenctlOS Core boots** (`CORE-001`): unattended on x86_64 in the lab, reporting its
  edition, version, architecture and deployed digest, and surviving a reboot.
