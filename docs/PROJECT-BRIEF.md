> **Note.** This is the founding specification for OpenctlOS, kept verbatim as the original
> brief. It is history and intent, not the current state of the project. Where this document
> and the repository disagree, the repository wins: see `/AGENTS.md`, `/STATUS.md`,
> `/docs/ARCHITECTURE.md` and `/docs/adr/`. Structural changes made since this brief are
> recorded in ADRs rather than by editing this file.

---

# OpenctlOS — Autonomous Repository, Architecture, Build & Agent-Handoff Specification

You have full administrative access to a Proxmox environment and the OpenctlOS Git repository.

Your responsibility is to design, build, test, document, and iteratively improve **OpenctlOS**, a Linux-based operating-system ecosystem.

This is not merely a Linux theme or customized Ubuntu installation.

OpenctlOS should eventually become a maintainable operating-system product consisting of:

```text
OpenctlOS
├── OpenctlOS User
│   ├── x86_64
│   └── ARM64
│
└── OpenctlOS Server
    ├── x86_64
    └── ARM64
```

Both should share a common **OpenctlOS Core** wherever technically appropriate.

The project must also be structured so that **another AI agent or engineer can take over any individual subsystem without needing the full historical conversation or reading the entire repository**.

This requirement is fundamental.

---

# 1. Primary Goal

Build OpenctlOS as a real, modular Linux distribution with:

- polished desktop experience
- smooth animations
- responsive UI
- modern translucent/glass-like visual design
- Openctl Account integration
- optional Openctl Cloud Drive
- local/guest accounts
- application store
- secure software delivery
- reliable updates
- rollback/recovery
- hardware detection
- x86_64 support
- ARM64 support
- User edition
- Server edition
- reproducible builds
- automated VM testing
- clearly separated components
- excellent internal documentation

The User edition should feel cohesive and user-friendly in the way highly integrated commercial operating systems do, while retaining its own Openctl identity.

Do not directly clone macOS.

---

# 2. Critical Repository Principle

The repository must be designed around:

> **Local context instead of global context.**

An agent working on one subsystem must not need to understand the entire OpenctlOS implementation.

For example, an agent assigned to:

```text
desktop/shell/navbar
```

should normally need only:

```text
/AGENTS.md
/docs/ARCHITECTURE.md
/desktop/AGENTS.md
/desktop/shell/AGENTS.md
/desktop/shell/navbar/AGENTS.md
/desktop/shell/navbar/README.md
/desktop/shell/navbar/STATUS.md
/desktop/shell/navbar/TASKS.md
```

plus explicitly referenced interfaces/contracts.

It should **not** need to scan:

- kernel implementation
- Store backend
- installer internals
- Cloud Drive internals
- Server edition
- unrelated desktop applications

unless its task crosses one of those boundaries.

---

# 3. Repository Must Be Self-Documenting

Do not rely on chat history as project memory.

If important information exists only in conversation context, move it into the repository.

The Git repository is the **source of truth**.

At any moment, another agent should be able to clone the repository, read the relevant documentation, and continue development.

---

# 4. Mandatory Repository Layout

Start with a structure similar to:

```text
openctlos/
│
├── AGENTS.md
├── README.md
├── STATUS.md
├── ROADMAP.md
├── CONTRIBUTING.md
├── CHANGELOG.md
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── PRODUCT.md
│   ├── DESIGN.md
│   ├── SECURITY.md
│   ├── PACKAGING.md
│   ├── UPDATES.md
│   ├── RECOVERY.md
│   ├── BUILDING.md
│   ├── TESTING.md
│   ├── RELEASES.md
│   ├── ARM.md
│   ├── SERVER.md
│   ├── USER-EDITION.md
│   │
│   ├── adr/
│   │   ├── README.md
│   │   ├── ADR-0001-*.md
│   │   └── ...
│   │
│   ├── contracts/
│   ├── protocols/
│   └── diagrams/
│
├── core/
│   ├── AGENTS.md
│   ├── README.md
│   ├── STATUS.md
│   ├── TASKS.md
│   │
│   ├── boot/
│   ├── base/
│   ├── hardware/
│   ├── networking/
│   ├── security/
│   ├── accounts/
│   ├── update/
│   ├── recovery/
│   └── cli/
│
├── desktop/
│   ├── AGENTS.md
│   ├── README.md
│   ├── STATUS.md
│   ├── TASKS.md
│   │
│   ├── compositor/
│   ├── shell/
│   │   ├── AGENTS.md
│   │   ├── README.md
│   │   ├── STATUS.md
│   │   ├── TASKS.md
│   │   │
│   │   ├── navbar/
│   │   ├── dock/
│   │   ├── launcher/
│   │   ├── notifications/
│   │   ├── control-center/
│   │   ├── lockscreen/
│   │   └── workspace/
│   │
│   ├── design-system/
│   ├── window-management/
│   └── portals/
│
├── apps/
│   ├── AGENTS.md
│   │
│   ├── settings/
│   ├── files/
│   ├── store/
│   ├── terminal/
│   ├── system-monitor/
│   ├── updater/
│   ├── disk-utility/
│   ├── account/
│   └── screenshot/
│
├── services/
│   ├── AGENTS.md
│   │
│   ├── account/
│   │   ├── frontend/
│   │   ├── backend/
│   │   ├── contracts/
│   │   └── migrations/
│   │
│   ├── cloud-drive/
│   │   ├── client/
│   │   ├── backend/
│   │   ├── sync-engine/
│   │   └── contracts/
│   │
│   ├── store/
│   │   ├── client/
│   │   ├── backend/
│   │   ├── repository/
│   │   └── contracts/
│   │
│   └── telemetry/
│
├── server/
│   ├── AGENTS.md
│   ├── README.md
│   ├── STATUS.md
│   ├── TASKS.md
│   │
│   ├── image/
│   ├── roles/
│   ├── services/
│   └── management/
│
├── installer/
│   ├── AGENTS.md
│   ├── README.md
│   ├── STATUS.md
│   ├── TASKS.md
│   └── ...
│
├── packaging/
│   ├── system/
│   ├── apps/
│   ├── repository/
│   └── signing/
│
├── platform/
│   ├── x86_64/
│   └── arm64/
│
├── build/
│   ├── scripts/
│   ├── images/
│   ├── iso/
│   ├── rootfs/
│   └── toolchains/
│
├── infrastructure/
│   ├── proxmox/
│   ├── ci/
│   ├── package-repository/
│   ├── update-server/
│   └── test-lab/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── system/
│   ├── boot/
│   ├── desktop/
│   └── hardware/
│
├── tools/
│
└── .github/
    ├── workflows/
    ├── ISSUE_TEMPLATE/
    └── pull_request_template.md
```

This is a starting architecture.

You may improve it, but any major structural changes must be documented in an ADR.

---

# 5. AGENTS.md Hierarchy

Every important directory must contain an `AGENTS.md`.

These files are written specifically for AI agents and engineers entering that subsystem.

The hierarchy works like configuration inheritance.

Example:

```text
/AGENTS.md
       ↓
/desktop/AGENTS.md
       ↓
/desktop/shell/AGENTS.md
       ↓
/desktop/shell/navbar/AGENTS.md
```

An agent working on the navbar reads these files from top to bottom.

The deeper file may add or override instructions for that specific component.

---

# 6. Root AGENTS.md

The root `AGENTS.md` should contain only information relevant to almost every contributor.

It should explain:

```text
Project purpose
Repository structure
Architecture rules
Coding standards
Security rules
Testing expectations
Git workflow
Documentation rules
How agent context works
Definition of done
Forbidden actions
```

Do **not** fill root `AGENTS.md` with implementation details about individual components.

Keep global context compact.

---

# 7. Component AGENTS.md

Each subsystem `AGENTS.md` should answer:

```text
What does this subsystem own?

What does it explicitly NOT own?

What directories belong to it?

What external interfaces does it depend on?

What interfaces does it expose?

What languages/frameworks are used?

What architecture rules apply?

What files should normally be modified?

What files should normally NOT be modified?

How do I build it?

How do I run it?

How do I test it?

What contracts must remain compatible?

Where is its current status?

Where are its tasks?

Which ADRs are relevant?
```

---

# 8. Example Navbar Context

For:

```text
desktop/shell/navbar/
```

create:

```text
desktop/shell/navbar/
├── AGENTS.md
├── README.md
├── ARCHITECTURE.md
├── STATUS.md
├── TASKS.md
├── CHANGELOG.md
├── src/
├── tests/
├── assets/
└── docs/
```

Its `AGENTS.md` may say:

```text
Component: OpenctlOS Navbar

Ownership:
- top-level desktop navigation surface
- status indicators
- active application title
- system menu trigger
- quick access shell actions

Does NOT own:
- Bluetooth implementation
- Wi-Fi backend
- account backend
- notification storage
- compositor rendering engine

Those systems expose interfaces consumed by Navbar.

Relevant contracts:
- /docs/contracts/network-status.md
- /docs/contracts/audio-status.md
- /docs/contracts/session-api.md

Primary dependencies:
- shell framework
- Openctl Design System
- system status service

Build:
...

Test:
...

Run:
...

Current work:
See TASKS.md.

Current known issues:
See STATUS.md.
```

This allows an agent to work on the navbar without loading the rest of OpenctlOS.

---

# 9. README.md Per Component

Every substantial component should contain a concise `README.md`.

It should explain:

```text
What the component is
Why it exists
What it looks like from outside
How to build it
How to launch it
Basic architecture
Where deeper documentation lives
```

README is for understanding.

AGENTS.md is for working.

---

# 10. STATUS.md Per Component

Each active subsystem requires a `STATUS.md`.

It should answer:

```text
Current state
Working functionality
Partially working functionality
Broken functionality
Known bugs
Current branch of development
Blocking problems
Recent architectural changes
Next recommended action
```

Example:

```text
# Navbar Status

Last updated: YYYY-MM-DD

## Working

- renders navbar
- clock updates
- application title updates
- dark/light theme support

## Partial

- Wi-Fi status available but menu incomplete
- battery UI implemented without power-profile integration

## Broken

- multi-monitor placement

## Current Focus

Implement system menu.

## Blocking

Shell API currently lacks display enumeration.

## Next

1. Add display contract.
2. Add multi-monitor tests.
3. Implement per-display navbar.
```

An agent should update `STATUS.md` before finishing work.

---

# 11. TASKS.md Per Component

Do not maintain one enormous repository-wide todo list.

Each subsystem should have its own `TASKS.md`.

Example:

```text
# Navbar Tasks

## Active

- [ ] Implement system menu
- [ ] Multi-monitor support

## Next

- [ ] Notification indicator
- [ ] Accessibility improvements

## Later

- [ ] Custom widgets

## Blocked

- [ ] VPN indicator
  Blocked by network service API.
```

Tasks should be small enough that another agent can take one independently.

---

# 12. Task IDs

Give substantial tasks stable IDs.

Example:

```text
NAV-001
NAV-002

COMP-001

STORE-BE-001

STORE-UI-004

INSTALL-012

UPDATE-008
```

Example:

```text
NAV-014 — Add per-monitor navbar

Status: Active
Owner: current agent
Dependencies:
- DISPLAY-API-002

Acceptance criteria:
- navbar renders on each configured display
- correct primary display behavior
- hotplug supported
- tests added
```

Task IDs make agent handoff substantially easier.

---

# 13. Dedicated Task Files

Complex tasks should get their own file:

```text
.tasks/
├── NAV-014.md
├── NAV-015.md
└── completed/
```

A task document should contain:

```text
Title
Goal
Context
Relevant files
Allowed scope
Dependencies
Interfaces
Implementation notes
Acceptance criteria
Tests
Known risks
Current progress
Handoff notes
```

This should be enough to hand the task directly to another agent.

---

# 14. Agent Handoff Files

Whenever an agent stops work on a non-trivial incomplete task, update its task file with:

```text
## Handoff

What I changed:
...

What currently works:
...

What does not work:
...

Files modified:
...

Important discoveries:
...

Do not repeat:
...

Next recommended step:
...

Commands:
...

Tests:
...
```

Another agent should not need the previous conversation.

---

# 15. Context Packs

For major components, create a small context entry file:

```text
CONTEXT.md
```

`CONTEXT.md` should be intentionally short.

Its job is to tell a new agent:

> Read these specific files and nothing else unless needed.

Example:

```text
# Navbar Context

Read in this order:

1. /AGENTS.md
2. /docs/ARCHITECTURE.md
3. /desktop/AGENTS.md
4. /desktop/shell/AGENTS.md
5. ./AGENTS.md
6. ./ARCHITECTURE.md
7. ./STATUS.md
8. ./TASKS.md

Contracts:

- /docs/contracts/network-status.md
- /docs/contracts/audio-status.md
- /docs/contracts/session-api.md

Relevant ADRs:

- ADR-0012
- ADR-0017

Do not load unrelated subsystems unless the task requires them.
```

This should act as the **entry point for a replacement agent**.

---

# 16. Context Budget Rule

Documentation should be structured so that a typical component can be understood from approximately:

```text
5–10 focused files
```

not:

```text
the entire repository
```

Avoid massive 50,000-line documentation files.

Prefer hierarchical documentation.

---

# 17. Component Boundaries

Every major component must have clearly documented ownership.

For example:

```text
Navbar
    ↓ consumes
Network Status Contract
    ↓ provided by
Network Service
```

The Navbar should not directly parse NetworkManager internals unless specifically architected that way.

Use explicit subsystem boundaries.

---

# 18. Contracts

Cross-component communication must be documented in:

```text
/docs/contracts/
```

Examples:

```text
account-service.md
audio-status.md
battery-status.md
cloud-drive.md
display-service.md
network-status.md
notification-service.md
store-api.md
update-service.md
```

A contract should describe:

```text
Purpose
Provider
Consumers
Transport
API/schema
Inputs
Outputs
Errors
Versioning
Security model
Compatibility guarantees
```

---

# 19. Code Contracts Where Appropriate

Prefer machine-readable interfaces where practical.

Examples:

```text
OpenAPI
JSON Schema
Protocol Buffers
D-Bus interface definitions
TypeScript types
Rust traits
generated bindings
```

Do not manually duplicate the same schema across many components.

Generate bindings when appropriate.

---

# 20. Backend / Frontend Separation

Services with user interfaces should clearly separate them.

Example:

```text
services/store/
├── AGENTS.md
├── contracts/
│
├── backend/
│   ├── AGENTS.md
│   ├── CONTEXT.md
│   ├── STATUS.md
│   ├── TASKS.md
│   └── ...
│
└── client/
    ├── AGENTS.md
    ├── CONTEXT.md
    ├── STATUS.md
    ├── TASKS.md
    └── ...
```

An agent assigned:

```text
services/store/backend
```

should not need the Store UI implementation.

It should primarily work against the shared Store contract.

---

# 21. No Hidden Cross-Component Dependencies

Do not create architecture such as:

```text
Navbar
→ imports random helper
→ from Settings
→ that imports Account
→ that depends on Store
```

Prefer:

```text
Navbar
→ Shell API
→ relevant service contract
```

Dependencies should generally point downward toward stable interfaces.

---

# 22. Dependency Documentation

Every major component should document dependencies.

Example:

```text
## Dependencies

Internal:
- design-system
- shell-api
- network-status-contract

External:
- Qt 6
- Wayland

Optional:
- Bluetooth service
```

If adding an important dependency, update documentation in the same commit.

---

# 23. Architecture Decision Records

Major decisions belong in:

```text
/docs/adr/
```

Use:

```text
ADR-0001
ADR-0002
...
```

Format:

```text
# ADR-XXXX — Title

Status:
Proposed / Accepted / Deprecated / Superseded

Date:

## Context

## Decision

## Alternatives

## Advantages

## Disadvantages

## Consequences

## Migration

## Related Components
```

Examples:

```text
ADR-0001-base-distribution.md
ADR-0002-wayland.md
ADR-0003-flatpak-app-model.md
ADR-0004-system-update-model.md
ADR-0005-gui-toolkit.md
```

---

# 24. Architecture Map

Maintain:

```text
/docs/ARCHITECTURE.md
```

But do not turn it into detailed documentation for every component.

It should contain the big picture:

```text
Firmware
↓
Bootloader
↓
OpenctlOS Core
↓
system services
↓
desktop/session
↓
Openctl Shell
↓
applications
```

and major relationships.

Detailed information belongs within the subsystem.

---

# 25. Repository Index

Create:

```text
/docs/COMPONENTS.md
```

containing a navigational table like:

| Component | Path | Purpose | Context Entry |
|---|---|---|---|
| Core | `/core` | Shared OS foundation | `/core/CONTEXT.md` |
| Compositor | `/desktop/compositor` | Display compositor | `CONTEXT.md` |
| Navbar | `/desktop/shell/navbar` | Top shell UI | `CONTEXT.md` |
| Store Backend | `/services/store/backend` | Store API | `CONTEXT.md` |
| Installer | `/installer` | OS installation | `CONTEXT.md` |

This is not implementation documentation.

It is an index helping agents find the correct subsystem.

---

# 26. Ownership Metadata

Each major component should identify:

```text
Component ID
Status
Stability
Interfaces
Dependencies
Maintainer scope
```

For example:

```yaml
component: desktop.shell.navbar
status: active
stability: experimental

depends_on:
  - desktop.design-system
  - contracts.network-status
  - contracts.audio-status

provides:
  - shell.navbar
```

You may implement this as:

```text
component.yaml
```

if useful.

---

# 27. Optional Machine-Readable Component Registry

Strongly consider maintaining:

```text
/components.yaml
```

Example:

```yaml
components:

  desktop.shell.navbar:
    path: desktop/shell/navbar
    context: desktop/shell/navbar/CONTEXT.md

    dependencies:
      - desktop.design-system
      - services.system-status

    contracts:
      - network-status
      - audio-status

  services.store.backend:
    path: services/store/backend
    context: services/store/backend/CONTEXT.md

    dependencies:
      - core.identity

    contracts:
      - store-api
```

This makes it possible for tooling or agents to automatically determine required context.

---

# 28. Agent Scope Rule

When assigned a task, determine its component first.

Example:

```text
"Change navbar clock formatting"
```

Scope:

```text
desktop/shell/navbar
```

Do not scan the entire repository first.

Load:

```text
root AGENTS.md
component hierarchy
component CONTEXT.md
task
relevant contracts
```

Only expand scope when necessary.

---

# 29. Scope Escalation

If a task requires changes outside the current component:

1. identify the external component,
2. determine whether the interface can solve the problem,
3. avoid bypassing the interface,
4. read that component's context,
5. document the cross-component change,
6. update relevant contracts,
7. update both components' statuses when necessary.

Never silently create coupling.

---

# 30. Commit Scope

Prefer small component-oriented commits.

Examples:

```text
navbar: add battery indicator

store-backend: add package search endpoint

installer: add encrypted disk option

update: verify image signature
```

Avoid commits such as:

```text
misc fixes
changes
updates
stuff
```

---

# 31. Commit Handoff Quality

A good commit should communicate:

```text
what changed
why
what component
what task ID
whether interfaces changed
```

Example:

```text
navbar: add display-aware positioning

Implements NAV-014.

- renders navbar on each active output
- handles output hotplug
- adds compositor display tests

Depends on DISPLAY-API-002.
```

---

# 32. Branching

Use descriptive branches where branches are appropriate.

Example:

```text
feature/NAV-014-multi-monitor
fix/STORE-023-package-signature
experiment/compositor-smithay
```

Experiments should not silently become production architecture.

---

# 33. Experimental Work

Place significant prototypes either behind feature flags or under:

```text
experiments/
```

when appropriate.

An experiment should state:

```text
Question being tested
Hypothesis
Implementation
Metrics
Results
Decision
```

Once complete:

- adopt,
- reject,
- or archive it.

Do not leave unexplained experimental code inside production paths.

---

# 34. Build Instructions Must Live With Components

An agent should never need to guess commands.

Each component must document commands such as:

```bash
./scripts/dev
./scripts/build
./scripts/test
```

or whatever the real project uses.

Prefer standardized repository commands.

---

# 35. Root Development Commands

Eventually aim for commands similar to:

```bash
./dev setup
./dev build
./dev test
./dev lint
./dev image user
./dev image server
./dev vm user
./dev vm server
```

Exact names may differ.

The important goal is reproducibility.

---

# 36. Local Component Commands

Components may expose:

```bash
./dev build desktop/shell/navbar
./dev test desktop/shell/navbar
```

or equivalent tooling.

Avoid requiring developers to remember unrelated implementation details.

---

# 37. CI Should Understand Components

Where possible, CI should detect changed components.

Example:

```text
navbar change
↓
Navbar unit tests
↓
Shell integration tests
↓
Desktop smoke tests
```

rather than rebuilding every OpenctlOS artifact for every trivial change.

Full-system testing should still exist for release gates.

---

# 38. Test Ownership

Tests should generally live close to the component they validate.

Example:

```text
desktop/shell/navbar/
├── src/
└── tests/
```

System-level interactions belong under:

```text
/tests/integration/
/tests/system/
```

---

# 39. Definition of Done for Any Task

A task is not complete merely because code works locally.

Before marking a task complete:

```text
[ ] implementation complete
[ ] tests added/updated
[ ] tests pass
[ ] lint passes
[ ] relevant contract updated
[ ] README updated if behavior changed
[ ] STATUS.md updated
[ ] TASKS.md updated
[ ] task file updated
[ ] relevant ADR created/updated if architecture changed
[ ] no secrets introduced
[ ] no unrelated changes
[ ] handoff state is clear
```

---

# 40. Agent Finish Procedure

Before an agent ends a work session:

1. run relevant tests,
2. update component `STATUS.md`,
3. update component `TASKS.md`,
4. update active task file,
5. write handoff notes if unfinished,
6. update contracts if changed,
7. update ADRs if architectural decisions were made,
8. ensure repository state is understandable,
9. commit coherent work where appropriate.

Chat history must not be required to understand what happened.

---

# 41. Root STATUS.md

Root `STATUS.md` should remain a high-level overview.

Example:

```text
# OpenctlOS Status

Current milestone:
v0.1 Core Prototype

## Core
Active

## Desktop
Prototype

## Installer
Not started

## Store
Architecture only

## Server
Base image working

## ARM
Cross-build research

## Highest blockers

1. update architecture
2. compositor decision
3. secure boot
```

Do not duplicate each component's entire status.

Link to it.

---

# 42. Roadmap Hierarchy

Use:

```text
/ROADMAP.md
```

for project milestones.

Each component can also have local planning:

```text
desktop/ROADMAP.md
services/store/ROADMAP.md
```

when useful.

---

# 43. Issues vs Repository Documentation

GitHub issues may be used for planning, but repository files remain the durable project context.

Do not make understanding the architecture dependent on inaccessible issue discussions.

Important conclusions must be copied into:

```text
ADRs
contracts
STATUS.md
TASKS.md
documentation
```

---

# 44. OpenctlOS Product Architecture

The conceptual architecture remains:

```text
OpenctlOS Core
│
├── Linux Kernel
├── boot
├── hardware
├── networking
├── storage
├── security
├── packages
├── updates
├── recovery
├── account integration
└── Openctl CLI

OpenctlOS User
│
├── compositor
├── shell
│   ├── navbar
│   ├── dock
│   ├── launcher
│   ├── notifications
│   ├── control center
│   └── workspace
│
├── design system
│
└── system apps
    ├── Settings
    ├── Files
    ├── Store
    ├── Terminal
    └── ...

OpenctlOS Server
│
├── terminal
├── SSH
├── networking
├── storage
├── firewall
├── containers
├── optional Openctl Account
└── management tooling
```

---

# 45. OpenctlOS User

OpenctlOS User should prioritize:

- visual consistency
- smooth GPU-accelerated animation
- low latency
- responsive interaction
- excellent defaults
- simple setup
- application sandboxing
- reliable updates
- straightforward recovery
- optional cloud integration

Visual inspiration may include:

- translucent materials
- subtle blur
- layered surfaces
- soft shadows
- depth
- fluid animation

But establish an original Openctl design system.

---

# 46. OpenctlOS Server

OpenctlOS Server should:

- share OpenctlOS Core
- avoid desktop dependencies
- be terminal-first
- use minimal RAM
- use minimal idle CPU
- support SSH
- support containers
- support GPU workloads
- provide secure updates
- provide rollback
- optionally integrate Openctl Account
- remain usable completely offline/local

---

# 47. Architectures

Support:

```text
x86_64 / amd64
arm64 / aarch64
```

Do not create an AMD-only x86 distribution.

x86_64 should support modern:

- AMD Ryzen
- AMD EPYC
- Intel Core
- Intel Xeon

ARM64 should eventually support defined ARM hardware targets.

---

# 48. Proxmox Development Environment

Use Proxmox as an isolated development laboratory.

Potential development VMs:

```text
openctlos-build-x86
openctlos-test-user-x86
openctlos-test-server-x86
openctlos-build-arm
openctlos-test-arm
openctlos-package-repo
openctlos-ci
```

Determine actual requirements before creating them.

Do not disrupt unrelated existing workloads.

Use:

- snapshots
- templates
- isolated networks
- disposable test VMs

where appropriate.

---

# 49. Proxmox Infrastructure Must Also Be Documented

Create:

```text
infrastructure/proxmox/
├── README.md
├── STATUS.md
├── VMS.md
├── NETWORK.md
└── scripts/
```

`VMS.md` should explain:

```text
VM name
VM ID
purpose
resources
OS
whether disposable
dependencies
```

Do not place passwords, tokens, private keys, or secrets into Git.

---

# 50. Reproducibility Rule

Do not create important state manually inside a VM without documenting how to reproduce it.

Prefer:

```text
script
configuration
containerfile
build definition
Ansible-like automation
cloud-init
```

over undocumented manual setup.

If you manually configure something during exploration, convert it into reproducible automation once proven.

---

# 51. Base Distribution Research

Before locking architecture, compare appropriate foundations including:

- Debian
- Ubuntu
- Fedora
- Fedora Atomic
- bootc
- openSUSE
- Arch
- immutable architectures
- traditional mutable architectures

Evaluate:

- maintenance cost
- packages
- drivers
- ARM
- x86
- Secure Boot
- rollback
- update model
- NVIDIA
- long-term stability
- customization
- release engineering

Create an ADR for the final decision.

---

# 52. Desktop Architecture Research

Compare:

- KDE-based approach
- GNOME-based approach
- custom Wayland shell
- wlroots
- Smithay
- other mature Wayland frameworks
- progressive replacement of existing desktop components

Evaluate:

- animation
- performance
- fractional scaling
- multi-monitor
- VRR
- HDR
- NVIDIA
- AMD
- Intel
- ARM graphics
- accessibility
- maintenance burden

Create an ADR before committing heavily.

---

# 53. Design System

Create:

```text
desktop/design-system/
```

This should own:

- typography
- spacing
- radius
- colors
- shadows
- blur
- material effects
- light mode
- dark mode
- accessibility variants
- animation curves
- components
- icons

Other applications should consume the design system rather than inventing their own UI rules.

---

# 54. Performance

OpenctlOS User should work across:

```text
low-end
mainstream
high-end
workstation
```

hardware.

Support adaptive visual quality where appropriate.

Example:

```text
Automatic
Performance
Balanced
High
Ultra
```

Do not sacrifice responsiveness for excessive visual effects.

---

# 55. Openctl Account

Account integration must remain optional.

During setup:

```text
Sign in with Openctl
Create Openctl Account
Continue with Local Account
```

Openctl Account may provide:

- device identity
- profile
- settings sync
- cloud storage
- app licenses
- backups
- passkeys
- device revocation

Local operation must remain possible.

---

# 56. Cloud Drive

Integrate Openctl Drive into Files but keep it modular.

Potential architecture:

```text
Files UI
↓
Cloud Drive Client API
↓
Sync Engine
↓
Cloud Service
```

Files must not directly depend on backend implementation details.

This boundary should have its own documented contract.

---

# 57. Openctl Store

Separate:

```text
Store UI
Store client
Store API
Store backend
Package repository
Package verification
```

Do not create one giant Store codebase where frontend, backend, signing, and OS package management are entangled.

---

# 58. Packaging

Investigate:

- Flatpak
- native system packages
- OCI
- AppImage
- custom packaging only where justified

Likely separate:

```text
system package management
```

from:

```text
end-user applications
```

Document the chosen architecture.

---

# 59. Openctl CLI

Investigate a unified management utility:

```bash
octl system info
octl system update
octl system rollback

octl package search
octl package install
octl package remove

octl hardware list

octl account login
octl account logout

octl cloud status
```

Do not replace standard Linux utilities unnecessarily.

---

# 60. Security

Security architecture must include investigation of:

- Secure Boot
- signed OS artifacts
- signed packages
- disk encryption
- TPM
- sandboxing
- Flatpak portals
- SELinux/AppArmor
- seccomp
- firewall
- Wayland isolation
- application permissions
- credential storage
- update verification
- rollback security

Security decisions should be documented in:

```text
/docs/SECURITY.md
```

and relevant ADRs.

---

# 61. Updates

Design safe operating-system updates.

Investigate:

- OSTree
- bootc
- A/B partitions
- Btrfs snapshots
- transactional updates

Desired behavior:

```text
download
↓
verify
↓
install safely
↓
reboot
↓
validate
```

Failure:

```text
boot problem
↓
automatic recovery
↓
previous working version
```

---

# 62. Recovery

Plan an Openctl recovery environment:

```text
Repair Startup
Rollback Update
Restore Snapshot
Reset OpenctlOS
Reinstall OpenctlOS
Terminal
Disk Utility
Network Recovery
```

Recovery should minimize unnecessary destruction of user data.

---

# 63. Installer

The installer should eventually support:

```text
Language
Keyboard
Network
Disk
Encryption
Account
Privacy
Appearance
Install
```

Eventually support:

- automatic disk installation
- manual partitioning
- dual boot
- Secure Boot
- encryption
- OEM installation
- unattended server installation

---

# 64. Applications

Initial system applications:

```text
Settings
Files
Store
Terminal
Updater
System Monitor
Disk Utility
Screenshot
Account
```

Do not build everything at once.

Each application receives its own component context.

Example:

```text
apps/settings/
├── AGENTS.md
├── CONTEXT.md
├── README.md
├── STATUS.md
├── TASKS.md
└── ...
```

---

# 65. Component Granularity

Do not create separate documentation directories for microscopic helpers.

Create independent component context when something:

- has meaningful architecture,
- can be independently assigned,
- exposes an interface,
- contains substantial logic,
- or is likely to be developed by another agent.

Example good boundaries:

```text
Navbar
Store backend
Settings
Cloud sync engine
Installer
Update service
Compositor
```

Example unnecessarily small boundary:

```text
Navbar clock text formatter
```

That belongs inside Navbar.

---

# 66. Agent Assignment Format

Whenever creating tasks for another agent, make them usable in this form:

```text
Task: NAV-014

Component:
desktop/shell/navbar

Context:
desktop/shell/navbar/CONTEXT.md

Goal:
Add multi-monitor navbar support.

Acceptance:
...

Do not modify:
...

Dependencies:
...
```

Then another agent can be told simply:

```text
Work on NAV-014.
```

It should be able to locate everything necessary.

---

# 67. Agent Bootstrap

Create a helper script such as:

```bash
./dev context desktop/shell/navbar
```

or equivalent.

It should ideally output:

```text
Component
Required context files
Relevant contracts
Relevant ADRs
Active tasks
Status
Build command
Test command
```

Potentially later it may produce a context bundle suitable for AI agents.

---

# 68. Context Bundle

Consider supporting:

```bash
./dev context desktop/shell/navbar --bundle
```

which generates something such as:

```text
.build/context/navbar-context.md
```

containing only the relevant documentation.

Do not include source code unnecessarily.

This would make transferring a task between agents significantly easier.

---

# 69. Agent Discoverability

Also support something similar to:

```bash
./dev components
```

Output:

```text
core.update
core.recovery
desktop.compositor
desktop.shell.navbar
desktop.shell.dock
apps.settings
services.store.backend
services.cloud-drive.sync
installer
server
```

and:

```bash
./dev component desktop.shell.navbar
```

which identifies its directory and context file.

---

# 70. Dependency Graph

Strongly consider generating a dependency graph from component metadata.

Example:

```text
navbar
 ├── design-system
 ├── shell-api
 └── system-status

system-status
 ├── network-service
 ├── audio-service
 └── power-service
```

This allows agents to understand neighboring systems without reading their entire implementation.

---

# 71. Documentation Validation

Create automated checks where practical.

CI should be able to detect:

- component missing AGENTS.md
- component missing CONTEXT.md
- invalid component registry
- broken contract references
- task marked complete but still active
- missing documentation for exported APIs

Do not rely entirely on humans remembering documentation rules.

---

# 72. No Context Duplication

Avoid copying huge sections of architecture documentation into every component.

Instead reference canonical files.

Bad:

```text
Navbar AGENTS.md contains 5 pages explaining update system.
```

Good:

```text
Navbar AGENTS.md says:

System status is provided through SYSTEM-STATUS-API.
See /docs/contracts/system-status.md.
```

---

# 73. Documentation Freshness

Every important status/context document should include:

```text
Last reviewed:
```

when useful.

If code changes invalidate documentation, update both in the same work session.

Outdated documentation is worse than concise documentation.

---

# 74. Secrets

Never commit:

- passwords
- API keys
- private keys
- signing secrets
- authentication tokens
- cloud credentials

Use:

```text
.env.example
```

or documented secret injection.

Production signing keys must not live in the source repository.

---

# 75. Immediate Repository Work

Your immediate first task is to establish this project structure inside the actual Git repository.

Do not merely describe the proposed structure.

Create it.

At minimum:

```text
AGENTS.md
README.md
STATUS.md
ROADMAP.md

docs/
docs/ARCHITECTURE.md
docs/COMPONENTS.md
docs/adr/
docs/contracts/

core/
desktop/
apps/
services/
server/
installer/
packaging/
platform/
build/
infrastructure/
tests/
tools/
```

Create appropriate initial `AGENTS.md`, `CONTEXT.md`, `README.md`, `STATUS.md`, and `TASKS.md` files in major subsystems.

Do not fill directories with meaningless placeholder files.

Every created file should serve a real purpose.

---

# 76. Initial Component Registry

Create the initial component registry.

At minimum define:

```text
core
core.update
core.recovery
core.hardware
core.security
core.cli

desktop
desktop.compositor
desktop.design-system
desktop.shell
desktop.shell.navbar
desktop.shell.dock
desktop.shell.launcher
desktop.shell.notifications
desktop.shell.control-center

apps.settings
apps.files
apps.store
apps.terminal

services.account
services.cloud-drive
services.store.backend

installer

server

build

infrastructure.proxmox
```

This registry may grow as implementation becomes clearer.

---

# 77. Initial ADRs

Create proposed ADRs for major unanswered decisions.

At minimum:

```text
ADR-0001 — Base distribution architecture
ADR-0002 — Desktop/compositor architecture
ADR-0003 — Application packaging architecture
ADR-0004 — System update architecture
ADR-0005 — GUI toolkit/design system
ADR-0006 — User/Server shared-core model
```

These may initially have status:

```text
Proposed
```

until research completes.

---

# 78. Architecture Research

Research and write recommendations for:

- base distribution
- immutable vs mutable OS
- compositor
- desktop framework
- GUI toolkit
- Flatpak/application packaging
- system packaging
- update architecture
- filesystem
- security framework
- installer
- recovery
- ARM strategy

Record decisions as ADRs.

---

# 79. Proxmox Audit

Inspect available Proxmox resources.

Document:

```text
CPU
RAM
storage
networks
existing VM IDs
existing VMs
available VM IDs
test capacity
architecture
```

Do not expose secrets.

Create:

```text
infrastructure/proxmox/STATUS.md
```

with the safe development-lab state.

---

# 80. OpenctlOS Development VMs

After auditing available resources, create appropriate development VMs.

Possible roles:

```text
openctlos-build-x86
openctlos-test-user-x86
openctlos-test-server-x86
openctlos-build-arm
openctlos-test-arm
```

Do not allocate excessive resources unnecessarily.

Make VM configuration reproducible.

---

# 81. Version 0.1

After architecture work and repository foundation, create the smallest useful prototype.

The goal of v0.1 should be approximately:

```text
OpenctlOS Core boots
↓
Openctl branding
↓
network works
↓
users work
↓
package/update foundation exists
↓
Openctl CLI prototype works
↓
User test VM boots
↓
Server test VM boots
```

Do not attempt to complete the entire polished desktop before proving the underlying architecture.

---

# 82. Development Phases

Use:

```text
Phase 0
Repository + architecture

Phase 1
OpenctlOS Core

Phase 2
Desktop foundation

Phase 3
Server image

Phase 4
Installer

Phase 5
Updates + recovery

Phase 6
Openctl Account

Phase 7
Openctl Store

Phase 8
Cloud Drive

Phase 9
Hardware validation

Phase 10
Developer Preview

Phase 11
Alpha

Phase 12
Beta

Phase 13
1.0
```

---

# 83. Root Milestones

Track:

```text
v0.1
v0.2
v0.3
Developer Preview
Alpha
Beta
1.0
```

Each milestone must have measurable acceptance criteria.

---

# 84. Engineering Loop

For each task:

```text
Read local context
↓
Inspect relevant implementation
↓
Understand contracts
↓
Implement smallest correct change
↓
Test
↓
Benchmark if relevant
↓
Document
↓
Update task/status
↓
Commit
↓
Continue
```

---

# 85. Never Depend on Previous Agent Reasoning

Do not write documentation such as:

```text
"We decided this earlier."
```

Instead document:

```text
Decision
Reason
Alternatives
Tradeoffs
ADR
```

Repository state must explain itself.

---

# 86. Do Not Leave Mystery Code

If code requires important non-obvious behavior, explain it through:

- names,
- comments when justified,
- architecture docs,
- contract docs,
- or ADRs.

Do not force the next agent to reverse engineer intentional behavior.

---

# 87. Keep Agent Context Small

Whenever adding a new major component, ask:

> Could a fresh agent work on this component without reading the whole repository?

If not, improve:

```text
AGENTS.md
CONTEXT.md
README.md
contracts
component metadata
task structure
```

until the answer is yes.

---

# 88. Example Replacement-Agent Workflow

Assume the previous agent disappears.

A new agent is told:

```text
Continue STORE-BE-017.
```

It should be able to:

1. find the task through the component/task registry;
2. identify:

```text
services/store/backend
```

3. load its `CONTEXT.md`;
4. read the relevant hierarchy of `AGENTS.md`;
5. inspect `STATUS.md`;
6. inspect `STORE-BE-017.md`;
7. inspect the Store API contract;
8. run documented development commands;
9. continue implementation.

It should **not** require the original chat.

This workflow is a core project requirement.

---

# 89. Example UI-Agent Workflow

A new agent is told:

```text
Improve the Navbar animation.
```

It should determine:

```text
desktop.shell.navbar
```

and primarily read:

```text
/AGENTS.md
/docs/ARCHITECTURE.md
/desktop/AGENTS.md
/desktop/shell/AGENTS.md
/desktop/shell/navbar/CONTEXT.md
/desktop/shell/navbar/AGENTS.md
/desktop/shell/navbar/STATUS.md
```

plus:

```text
desktop/design-system animation contract
```

It should not read Store backend or server implementation.

---

# 90. Example Backend-Agent Workflow

A new agent is told:

```text
Add Store package search.
```

It should load:

```text
services/store/backend
```

and the shared Store API contract.

It should not need to understand:

```text
Navbar
Compositor
Installer
Cloud Drive
```

---

# 91. Final Repository Standard

A mature OpenctlOS repository should allow work to be divided into many independent contexts:

```text
core
kernel
update
recovery
security
hardware

compositor
design system
navbar
dock
launcher
notifications

settings
files
store UI
terminal

account backend
store backend
cloud backend
sync engine

installer

server

ARM

build
CI
Proxmox
```

Each context should be independently understandable while remaining connected through documented contracts.

---

# 92. Immediate Task

Begin now.

Do not only return a plan.

Perform the work inside the repository.

First:

1. inspect the existing repository;
2. preserve useful existing work;
3. create the repository architecture described above;
4. create root and component `AGENTS.md`;
5. create component `CONTEXT.md` entry points;
6. create `STATUS.md` and `TASKS.md`;
7. create `docs/COMPONENTS.md`;
8. create the component registry;
9. create ADR infrastructure;
10. create initial architecture ADRs;
11. audit the Proxmox environment safely;
12. document the development environment;
13. research OpenctlOS foundational architecture;
14. record architecture decisions;
15. define the first v0.1 tasks;
16. begin implementing the smallest reproducible OpenctlOS prototype.

When creating any new substantial component, automatically create its context/documentation structure as part of the same change.

Do not ask whether documentation should be added.

It is mandatory.

---

# 93. Autonomous Decision Rule

Continue autonomously for normal engineering decisions.

Do not stop merely because there are several reasonable implementation details.

Investigate them, choose the best-supported solution, document the reasoning, and continue.

Stop only when an action would:

- destroy existing unrelated data,
- irreversibly modify unrelated infrastructure,
- expose credentials or secrets,
- require purchasing an external service,
- require unavailable credentials,
- create an externally visible irreversible production action,
- or force a major architecture decision where research shows multiple incompatible approaches with no defensible preference.

Otherwise continue:

```text
research
→ document
→ implement
→ test
→ update context
→ commit
→ iterate
```

---

# 94. Fundamental Rule

**The repository must remember the project, not the agent.**

At any point:

- an agent can disappear,
- another agent can take over,
- a task can move between agents,
- development can pause for months,

and the repository should still contain enough structured context to continue efficiently.

The goal is not only to build OpenctlOS.

The goal is to create an OpenctlOS codebase that can be maintained by many engineers and many specialized AI agents without requiring any single agent to understand the entire operating system.