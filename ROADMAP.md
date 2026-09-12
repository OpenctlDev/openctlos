# OpenctlOS Roadmap

Last reviewed: 2026-09-12

Milestones are gated by measurable acceptance criteria, not by calendar dates. A milestone
is reached when every criterion is demonstrably true in CI or in a documented test-lab run.

---

## Phases

| Phase | Name | Output |
|---|---|---|
| 0 | Repository + architecture | Structure, contracts, ADRs, component registry, tooling |
| 1 | OpenctlOS Core | Core image boots on x86_64 with network, users, `octl` prototype |
| 2 | Desktop foundation | Compositor session + design system + navbar on the Core image |
| 3 | Server image | Server edition image, SSH, containers, no desktop dependencies |
| 4 | Installer | Guided install to disk with encryption |
| 5 | Updates + recovery | Transactional update, automatic rollback, recovery environment |
| 6 | Openctl Account | Optional sign-in, device identity, settings sync |
| 7 | Openctl Store | Store API, repository, client, signed application delivery |
| 8 | Cloud Drive | Sync engine and Files integration |
| 9 | Hardware validation | Reference hardware matrix, ARM64 targets, GPU matrix |
| 10 | Developer Preview | Externally installable image with documented limitations |
| 11 | Alpha | Feature-complete User and Server editions |
| 12 | Beta | Stability, performance and accessibility gates |
| 13 | 1.0 | Supported release with update guarantees |

---

## v0.1 — Core Prototype

Acceptance criteria:

- [ ] ADR-0001 accepted with a boot experiment as evidence.
- [ ] `./dev image core` produces a reproducible x86_64 image from a committed definition.
      (Builds from a committed definition: done. Reproducible: `BUILD-002`.)
- [x] The image boots unattended in the Proxmox test lab. (2026-09-12, VM 102.)
- [x] Openctl identity is present at boot: `/etc/os-release`, hostname, login banner.
      (Bootloader and splash branding are not done.)
- [ ] Network comes up by DHCP (done); a static configuration path is documented (`CORE-002`).
- [ ] A non-root user is created; `sudo` works; SSH login works on the Server variant.
- [x] `octl system info` prints edition, version, architecture and image digest.
- [ ] Package and update foundations exist: the image records its source digest and can be
      re-deployed to the previous digest manually.
- [ ] A User test VM and a Server test VM both boot from the same Core.
- [ ] `./dev doctor` passes: every registered component has its context documents.

Not in v0.1: desktop shell, installer, Store, Account, Cloud Drive, automatic rollback.

## v0.2 — Desktop Foundation

- [ ] ADR-0002 accepted.
- [ ] A graphical session starts on the Core image with the chosen compositor.
- [ ] The design system ships tokens plus a component library consumable by the shell.
- [ ] Navbar renders, updates its clock, shows the active application title, and reacts to
      light/dark theme changes.
- [ ] Frame timing measured on a low-end reference target and recorded in
      `desktop/STATUS.md`.

## v0.3 — Server + Update Spine

- [ ] Server image with SSH, firewall, containers, and no desktop packages.
- [ ] Signed image updates verified before deployment.
- [ ] Automatic rollback on a failed health check, demonstrated in the test lab.
- [ ] Recovery entry point reachable from the bootloader.

## Developer Preview

- [ ] Installer completes an automatic-disk installation with encryption.
- [ ] Store client can install at least one signed application from an Openctl repository.
- [ ] ARM64 image builds from the same definitions and boots on one reference target.
- [ ] Documented hardware support matrix and known-issues list.

## Alpha → Beta → 1.0

Criteria are defined when the preceding milestone is reached, and are recorded here rather
than in conversation. Themes: Alpha completes features; Beta fixes stability, performance,
accessibility and localisation; 1.0 adds update and support guarantees.

---

## Component roadmaps

Components may keep their own `ROADMAP.md` when their sequencing is non-obvious
(for example `desktop/`, `services/store/`). Those files must not contradict this one.
