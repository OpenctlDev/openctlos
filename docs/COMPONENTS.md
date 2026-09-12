<!-- Generated from /components.yaml by tools/scaffold_component.py. Do not edit by hand. -->

# Component Index

Every registered component, its directory, and its context entry point. This is a
navigational index, not documentation: read a component's `CONTEXT.md` to work on it.

`./dev components` prints the same list; `./dev context <id>` prints the reading list for one
component; `./dev context <id> --bundle` writes it to a single file.

| Component | Path | Purpose | Edition | Status | Entry |
|---|---|---|---|---|---|
| `core` | [`core`](../core) | Shared OS foundation for both editions. | core | architecture-only | [context](../core/CONTEXT.md) |
| `core.boot` | [`core/boot`](../core/boot) | Bootloader configuration, boot entries, measured boot and boot branding. | core | planned | [context](../core/boot/CONTEXT.md) |
| `core.base` | [`core/base`](../core/base) | Init, filesystem layout, system identity, audio stack and the status aggregator. | core | planned | [context](../core/base/CONTEXT.md) |
| `core.hardware` | [`core/hardware`](../core/hardware) | Device detection, firmware, GPU enablement, power profiles and thermal state. | core | planned | [context](../core/hardware/CONTEXT.md) |
| `core.networking` | [`core/networking`](../core/networking) | Connectivity, DNS, VPN plumbing and the network status provider. | core | planned | [context](../core/networking/CONTEXT.md) |
| `core.security` | [`core/security`](../core/security) | Secure Boot, TPM, disk encryption, MAC policy, sandbox policy and credential storage. | core | planned | [context](../core/security/CONTEXT.md) |
| `core.accounts` | [`core/accounts`](../core/accounts) | Local users, groups, guest sessions, PAM and session lifecycle. | core | planned | [context](../core/accounts/CONTEXT.md) |
| `core.update` | [`core/update`](../core/update) | Transactional image updates, verification, staging, health checks and rollback. | core | architecture-only | [context](../core/update/CONTEXT.md) |
| `core.recovery` | [`core/recovery`](../core/recovery) | Recovery environment - repair, rollback, restore, reset, reinstall, diagnostics. | core | planned | [context](../core/recovery/CONTEXT.md) |
| `core.cli` | [`core/cli`](../core/cli) | octl, the unified management CLI for both editions. | core | architecture-only | [context](../core/cli/CONTEXT.md) |
| `desktop` | [`desktop`](../desktop) | OpenctlOS User desktop layer - compositor, shell, design system, window management, portals. | user | architecture-only | [context](../desktop/CONTEXT.md) |
| `desktop.compositor` | [`desktop/compositor`](../desktop/compositor) | Wayland session - outputs, input routing, rendering, protocols, display configuration. | user | architecture-only | [context](../desktop/compositor/CONTEXT.md) |
| `desktop.design-system` | [`desktop/design-system`](../desktop/design-system) | The single source of visual values - tokens, materials, motion, components, icons. | user | architecture-only | [context](../desktop/design-system/CONTEXT.md) |
| `desktop.shell` | [`desktop/shell`](../desktop/shell) | The Openctl Shell runtime and the shell API its surfaces share. | user | architecture-only | [context](../desktop/shell/CONTEXT.md) |
| `desktop.shell.navbar` | [`desktop/shell/navbar`](../desktop/shell/navbar) | Top navigation surface - status indicators, active application, system menu trigger. | user | architecture-only | [context](../desktop/shell/navbar/CONTEXT.md) |
| `desktop.shell.dock` | [`desktop/shell/dock`](../desktop/shell/dock) | Application launch and window switching surface. | user | planned | [context](../desktop/shell/dock/CONTEXT.md) |
| `desktop.shell.launcher` | [`desktop/shell/launcher`](../desktop/shell/launcher) | Application launcher and system-wide search surface. | user | planned | [context](../desktop/shell/launcher/CONTEXT.md) |
| `desktop.shell.notifications` | [`desktop/shell/notifications`](../desktop/shell/notifications) | Notification delivery, history, do-not-disturb and per-application policy. | user | planned | [context](../desktop/shell/notifications/CONTEXT.md) |
| `desktop.shell.control-center` | [`desktop/shell/control-center`](../desktop/shell/control-center) | Quick settings panel for network, audio, display, power and sync state. | user | planned | [context](../desktop/shell/control-center/CONTEXT.md) |
| `desktop.shell.lockscreen` | [`desktop/shell/lockscreen`](../desktop/shell/lockscreen) | Lock and unlock surface, including privacy rules for on-screen content. | user | planned | [context](../desktop/shell/lockscreen/CONTEXT.md) |
| `desktop.shell.workspace` | [`desktop/shell/workspace`](../desktop/shell/workspace) | Workspace overview and switching surface. | user | planned | [context](../desktop/shell/workspace/CONTEXT.md) |
| `desktop.window-management` | [`desktop/window-management`](../desktop/window-management) | Window placement, tiling, workspace model and window animation policy. | user | planned | [context](../desktop/window-management/CONTEXT.md) |
| `desktop.portals` | [`desktop/portals`](../desktop/portals) | XDG portal implementations - the only sanctioned path out of the application sandbox. | user | planned | [context](../desktop/portals/CONTEXT.md) |
| `apps` | [`apps`](../apps) | System applications that ship inside the image. | user | architecture-only | [context](../apps/CONTEXT.md) |
| `apps.settings` | [`apps/settings`](../apps/settings) | System settings application. | user | architecture-only | [context](../apps/settings/CONTEXT.md) |
| `apps.files` | [`apps/files`](../apps/files) | File manager, including the Cloud Drive surface when it is present. | user | planned | [context](../apps/files/CONTEXT.md) |
| `apps.store` | [`apps/store`](../apps/store) | Store user interface. | user | planned | [context](../apps/store/CONTEXT.md) |
| `apps.terminal` | [`apps/terminal`](../apps/terminal) | Terminal emulator. | user | planned | [context](../apps/terminal/CONTEXT.md) |
| `apps.updater` | [`apps/updater`](../apps/updater) | Update user interface. | user | planned | [context](../apps/updater/CONTEXT.md) |
| `apps.system-monitor` | [`apps/system-monitor`](../apps/system-monitor) | Process, resource and sensor monitor. | user | planned | [context](../apps/system-monitor/CONTEXT.md) |
| `apps.disk-utility` | [`apps/disk-utility`](../apps/disk-utility) | Disk and volume management application. | user | planned | [context](../apps/disk-utility/CONTEXT.md) |
| `apps.account` | [`apps/account`](../apps/account) | Openctl Account application - sign-in, devices, sync state. | user | planned | [context](../apps/account/CONTEXT.md) |
| `apps.screenshot` | [`apps/screenshot`](../apps/screenshot) | Screenshot and screen recording tool. | user | planned | [context](../apps/screenshot/CONTEXT.md) |
| `services` | [`services`](../services) | Optional online services - account, cloud drive, store, telemetry. | core | architecture-only | [context](../services/CONTEXT.md) |
| `services.account` | [`services/account`](../services/account) | Openctl Account - identity, sign-in, devices, entitlements, encrypted settings sync. | core | architecture-only | [context](../services/account/CONTEXT.md) |
| `services.cloud-drive` | [`services/cloud-drive`](../services/cloud-drive) | Openctl Cloud Drive - client, backend and sync engine. | core | planned | [context](../services/cloud-drive/CONTEXT.md) |
| `services.cloud-drive.sync-engine` | [`services/cloud-drive/sync-engine`](../services/cloud-drive/sync-engine) | On-device sync engine - placeholders, conflict handling, selective sync. | core | planned | [context](../services/cloud-drive/sync-engine/CONTEXT.md) |
| `services.store` | [`services/store`](../services/store) | Openctl Store - the split between UI, client, API, backend and repository. | core | architecture-only | [context](../services/store/CONTEXT.md) |
| `services.store.backend` | [`services/store/backend`](../services/store/backend) | Store API service - catalogue, search, metadata, entitlements, index signing hand-off. | core | architecture-only | [context](../services/store/backend/CONTEXT.md) |
| `services.store.client` | [`services/store/client`](../services/store/client) | On-device store client - verification, installation, updates of applications. | core | planned | [context](../services/store/client/CONTEXT.md) |
| `services.store.repository` | [`services/store/repository`](../services/store/repository) | Application repository - layout, index generation, artifact hosting, mirrors. | core | planned | [context](../services/store/repository/CONTEXT.md) |
| `services.telemetry` | [`services/telemetry`](../services/telemetry) | Opt-in diagnostics. Off by default, inspectable, never required. | core | planned | [context](../services/telemetry/CONTEXT.md) |
| `server` | [`server`](../server) | OpenctlOS Server edition - image, roles, services and management. | server | architecture-only | [context](../server/CONTEXT.md) |
| `installer.ui` | [`installer/ui`](../installer/ui) | Graphical front end for the installer, used by the User edition. | user | planned | [context](../installer/ui/CONTEXT.md) |
| `core.recovery.ui` | [`core/recovery/ui`](../core/recovery/ui) | Graphical front end for the recovery environment, used by the User edition. | user | planned | [context](../core/recovery/ui/CONTEXT.md) |
| `installer` | [`installer`](../installer) | OS installer - guided, unattended and OEM installation for both editions. | core | planned | [context](../installer/CONTEXT.md) |
| `packaging` | [`packaging`](../packaging) | System content definitions, application manifests, repository layout and signing policy. | core | architecture-only | [context](../packaging/CONTEXT.md) |
| `platform` | [`platform`](../platform) | Architecture-specific support for x86_64 and arm64. | core | planned | [context](../platform/CONTEXT.md) |
| `build` | [`build`](../build) | Image, rootfs and ISO build system, plus toolchains. | core | architecture-only | [context](../build/CONTEXT.md) |
| `infrastructure` | [`infrastructure`](../infrastructure) | Development and delivery infrastructure - lab, CI, package repository, update server. | infra | architecture-only | [context](../infrastructure/CONTEXT.md) |
| `infrastructure.proxmox` | [`infrastructure/proxmox`](../infrastructure/proxmox) | The Proxmox development lab - hosts, VMs, networks and their reproducible definitions. | infra | architecture-only | [context](../infrastructure/proxmox/CONTEXT.md) |
| `tests` | [`tests`](../tests) | Cross-component integration, system, boot, desktop and hardware suites. | core | architecture-only | [context](../tests/CONTEXT.md) |
| `tools` | [`tools`](../tools) | Repository tooling - registry validation, context bundles, doc scaffolding. | core | active | [context](../tools/CONTEXT.md) |

## Editions

```text
core    shared by both editions (ADR-0006)
user    OpenctlOS User only; never a dependency of core or server
server  OpenctlOS Server only
infra   development and delivery infrastructure, not shipped
```

## Status vocabulary

```text
planned             boundary and ownership decided, nothing implemented
architecture-only   interfaces and design documented, nothing implemented
active              implementation in progress
```

`./dev doctor` fails if this file is out of date with the registry.
