# OpenctlOS Architecture

Last reviewed: 2026-09-12

This is the big picture only. Detailed design lives inside each component. If you find
yourself writing component implementation detail here, it belongs in that component instead.

---

## 1. Layers

```text
firmware (UEFI / U-Boot)
    ↓
bootloader + measured boot
    ↓
OpenctlOS Core          kernel, base system, hardware, networking, security, update, recovery
    ↓
system services         account, store, cloud-drive, telemetry (all optional except store client)
    ↓
session layer           User: compositor + session; Server: multi-user terminal + SSH
    ↓
Openctl Shell           navbar, dock, launcher, notifications, control center, lockscreen, workspace
    ↓
applications            system apps (in image) and sandboxed user apps (from the Store)
```

Every arrow crossing a layer boundary is a documented contract in `docs/contracts/`.

---

## 2. Editions

```text
                   OpenctlOS Core
                   (one definition, two architectures)
                    /                      \
       OpenctlOS User                    OpenctlOS Server
   compositor, shell, design            terminal-first, SSH, containers,
   system, system apps, portals         storage, firewall, management
```

Rules:

- Core must build and boot with no desktop content present.
- The User edition is Core plus desktop layers. It adds, never forks.
- The Server edition must not acquire a dependency on any `desktop/` or `apps/` component.
- Shared functionality that both editions need lives in `core/`, exactly once.

See ADR-0006 for the shared-core model.

---

## 3. Component graph (target shape)

```text
desktop.shell.navbar
 ├── desktop.design-system
 ├── contracts/shell-api          (provided by desktop.shell)
 └── contracts/system-status      (provided by core services)

contracts/system-status
 ├── contracts/network-status     (core.networking)
 ├── contracts/audio-status       (core.base audio stack)
 ├── contracts/battery-status     (core.hardware)
 └── contracts/display-service    (desktop.compositor)

apps.store  ──▶ contracts/store-api ──▶ services.store.backend ──▶ services.store.repository
apps.files  ──▶ contracts/cloud-drive ──▶ services.cloud-drive.sync-engine
apps.updater ──▶ contracts/update-service ──▶ core.update
octl (core.cli) ──▶ contracts/update-service, store-api, account-service, display-service
```

Dependencies point downward toward stable interfaces. A shell surface never talks to a
backend implementation directly, and applications never depend on each other.

`components.yaml` is the machine-readable version of this graph; `./dev components --graph`
prints it.

---

## 4. Core subsystems

| Subsystem | Path | Owns |
|---|---|---|
| Boot | `core/boot` | Bootloader configuration, boot entries, measured boot, boot branding |
| Base | `core/base` | Init, filesystem layout, locale/time, base packages, `os-release` identity |
| Hardware | `core/hardware` | Device detection, firmware, GPU enablement, power profiles |
| Networking | `core/networking` | Connectivity, DNS, VPN plumbing, network status provider |
| Security | `core/security` | Secure Boot, TPM, disk encryption, MAC policy, sandboxing policy |
| Accounts | `core/accounts` | Local users, groups, guest sessions, PAM, credential storage |
| Update | `core/update` | Transactional image updates, verification, staging, rollback |
| Recovery | `core/recovery` | Recovery environment, repair, rollback, restore, reinstall |
| CLI | `core/cli` | `octl`, the unified management utility for both editions |

---

## 5. Desktop subsystems

| Subsystem | Path | Owns |
|---|---|---|
| Compositor | `desktop/compositor` | Wayland session, outputs, input routing, rendering, protocols |
| Shell | `desktop/shell` | The Openctl Shell surfaces and the shell API they share |
| Design system | `desktop/design-system` | Tokens, materials, motion curves, component library, icons |
| Window management | `desktop/window-management` | Placement, tiling, workspaces policy, window animations |
| Portals | `desktop/portals` | XDG portal implementations that expose the shell to sandboxed apps |

The shell is a client of the compositor through standard Wayland protocols plus the shell
API. Replacing the compositor must not require rewriting shell surfaces; that is the point
of the boundary.

---

## 6. Services

Each service separates client, backend and contract:

```text
services/<name>/
├── contracts/      the wire contract, mirrored/referenced from docs/contracts/
├── backend/        server-side implementation
├── client/         on-device client library/daemon
└── ...             service-specific parts (sync engine, repository, migrations)
```

An agent assigned to a backend works against the contract, not against the UI.

Account, Cloud Drive and telemetry are optional at runtime. The OS must be fully functional
with all three absent or refused.

---

## 7. Build and delivery

```text
component sources
    ↓ ./dev build
component artifacts
    ↓ packaging/
system content + applications
    ↓ build/ (image definitions, per architecture)
Core image → User image, Server image
    ↓ packaging/signing
signed, digest-addressed artifacts
    ↓ infrastructure/update-server
devices (core.update verifies before deployment)
```

Images are produced from committed definitions only. Anything configured by hand in a VM
must be converted into a definition before it is relied upon (see `docs/BUILDING.md`).

---

## 8. Architectures

`x86_64` and `arm64` are peers. Architecture-specific content is confined to `platform/`;
components elsewhere must not branch on architecture beyond what the build system provides.
x86_64 targets modern AMD (Ryzen, EPYC) and Intel (Core, Xeon) alike. See `docs/ARM.md`.

---

## 9. Where decisions live

| Question | Record |
|---|---|
| Base distribution and image model | ADR-0001 |
| Compositor and desktop architecture | ADR-0002 |
| Application packaging | ADR-0003 |
| System update architecture | ADR-0004 |
| GUI toolkit and design system | ADR-0005 |
| User/Server shared-core model | ADR-0006 |

All six are currently `Proposed`. Implementation that depends on an unaccepted ADR must be
scoped as an experiment until the ADR is accepted.
