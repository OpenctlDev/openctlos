# OpenctlOS — Root Agent Instructions

Read this file before doing any work in this repository. It contains only the rules that
apply to almost every contributor. Component-specific rules live in the `AGENTS.md` of the
component you are working on.

Last reviewed: 2026-09-12

---

## 1. Project Purpose

OpenctlOS is a modular Linux-based operating-system product with two editions built on one
shared core:

```text
OpenctlOS Core        shared foundation (boot, base, hardware, network, security, update, recovery, CLI)
OpenctlOS User        desktop edition (compositor, Openctl Shell, design system, system apps)
OpenctlOS Server      terminal-first edition (SSH, containers, storage, management)
```

Both editions target `x86_64` and `arm64`.

OpenctlOS is not a theme or a re-skinned Ubuntu. It is an independently maintained product
with its own design system, update model, packaging policy and release engineering.

Do not clone macOS. Take inspiration from modern layered, translucent interfaces, but the
Openctl design language is our own (see `docs/DESIGN.md`).

---

## 2. The Fundamental Rule

> **The repository must remember the project, not the agent.**

Chat history is never project memory. If something important exists only in a conversation,
it does not exist. Write it into the repository: an ADR, a contract, a `STATUS.md`, a task
file.

At any moment another agent must be able to clone this repository, read 5–10 focused files,
and continue the work.

---

## 3. How Agent Context Works

Documentation is hierarchical and inherited, like configuration:

```text
/AGENTS.md
    /desktop/AGENTS.md
        /desktop/shell/AGENTS.md
            /desktop/shell/navbar/AGENTS.md
```

A deeper file adds to or overrides a shallower one for its own subtree.

To start a task:

1. Identify the component. `./dev components` lists them; `docs/COMPONENTS.md` is the index.
2. Read that component's `CONTEXT.md`. It tells you exactly which files to read.
3. Read nothing else unless the task requires it.

`./dev context <path-or-id>` prints the required reading list, contracts, ADRs, status and
build commands for a component. `./dev context <id> --bundle` writes a single context file
to `.build/context/`.

Rules:

- Do not scan the whole repository before starting a task.
- Do not read unrelated subsystems "for background".
- If you cannot work on a component from its context files alone, that is a documentation
  bug. Fix the documentation as part of your task.

---

## 4. Repository Structure

```text
docs/            architecture, product, contracts, ADRs — the canonical cross-component docs
core/            OpenctlOS Core: shared OS foundation for both editions
desktop/         OpenctlOS User: compositor, shell, design system, window management, portals
apps/            system applications (Settings, Files, Store UI, Terminal, ...)
services/        account, cloud-drive, store, telemetry — client/backend split per service
server/          OpenctlOS Server edition: images, roles, services, management
installer/       OS installer
packaging/       package definitions, repository layout, signing policy
platform/        architecture-specific support (x86_64, arm64)
build/           image/rootfs/ISO build system and toolchains
infrastructure/  Proxmox lab, CI, package repository, update server, test lab
tests/           cross-component unit/integration/system/boot/desktop/hardware tests
tools/           repository tooling (validators, generators, context builder)
experiments/     time-boxed prototypes that are not production paths
.tasks/          task files for substantial tasks (see section 8)
```

Every substantial component directory contains:

```text
AGENTS.md       how to work in it (rules, ownership, commands)
CONTEXT.md      the entry point: what to read, in what order
README.md       what it is and why it exists
STATUS.md       what works, what is broken, what is next
TASKS.md        its own task list
component.yaml  machine-readable metadata (id, status, dependencies, contracts)
```

`components.yaml` at the repository root is the machine-readable registry of all components.

---

## 5. Architecture Rules

1. **Boundaries are explicit.** A component owns what its `AGENTS.md` says it owns, and
   nothing else.
2. **Cross-component communication goes through a documented contract** in
   `docs/contracts/`. Never reach into another component's internals.
3. **Dependencies point downward** toward stable interfaces: shell → shell API → service
   contract → service. Never sideways between peer applications.
4. **No hidden coupling.** If your change creates a new dependency, document it in the
   component's `component.yaml` and `README.md` in the same commit.
5. **Prefer machine-readable interfaces**: D-Bus introspection XML, OpenAPI, JSON Schema,
   protobuf, TypeScript types, Rust traits. Generate bindings; do not hand-duplicate schemas.
6. **Core is shared.** Anything needed by both User and Server belongs in `core/`, never
   duplicated. Anything desktop-only must never become a Server dependency.
7. **Major structural changes require an ADR** in `docs/adr/`.

---

## 6. Scope Rules

Determine the component before you touch anything.

If the task requires a change outside your component:

1. Identify the external component.
2. Check whether its existing interface already solves the problem.
3. Do not bypass the interface.
4. Read that component's `CONTEXT.md`.
5. Make the cross-component change explicit in the commit message.
6. Update the affected contract and both components' `STATUS.md`.

Never silently create coupling.

---

## 7. Coding Standards

- Languages by area are declared in each component's `AGENTS.md`. Do not introduce a new
  language or major framework into a component without an ADR.
- Formatting and linting are enforced by `./dev lint`. Run it before you finish.
- Names carry intent. Comments explain *why*, not *what*.
- No dead code, no commented-out blocks, no `TODO` without a task ID.
- Do not leave mystery behaviour: if something non-obvious is intentional, explain it in a
  name, a comment, a contract, or an ADR.

---

## 8. Tasks

Each component keeps its own `TASKS.md`. There is no repository-wide mega-todo.

Substantial tasks get a stable ID (`NAV-014`, `STORE-BE-017`, `UPDATE-008`) and their own
file in `.tasks/`. A task file contains: title, goal, context, relevant files, allowed
scope, dependencies, interfaces, implementation notes, acceptance criteria, tests, risks,
current progress, handoff notes.

ID prefixes are listed in `.tasks/README.md`.

When you stop work on an unfinished task, fill in its `## Handoff` section. Another agent
must be able to continue without the previous conversation.

---

## 9. Git Workflow

Branches (when a branch is warranted):

```text
feature/NAV-014-multi-monitor
fix/STORE-023-package-signature
experiment/compositor-smithay
```

Commits are small and component-scoped. The subject line is `component: change`:

```text
navbar: add display-aware positioning

Implements NAV-014.

- renders navbar on each active output
- handles output hotplug
- adds compositor display tests

Depends on DISPLAY-API-002.
```

A commit message must communicate what changed, why, which component, which task ID, and
whether an interface changed. Never `misc fixes`, `changes`, `updates`, `stuff`.

---

## 10. Testing Expectations

- Component tests live with the component (`<component>/tests/`).
- Cross-component and full-system tests live in `/tests/`.
- Every behaviour change ships with a test, or a written reason why it cannot be tested yet.
- `./dev test <component>` must pass before a task is done.
- Release gates run the full system suite; per-change CI runs only affected components.

---

## 11. Security Rules

- **Never commit secrets**: passwords, API keys, private keys, signing keys, tokens, cloud
  credentials. `.env` is git-ignored; document required variables in `.env.example`.
- Production signing keys never live in this repository (see `docs/SECURITY.md`).
- All OS artifacts and packages must be signed, and verified before use.
- Applications are sandboxed by default; new permissions need justification in the contract.
- Security-relevant decisions go in `docs/SECURITY.md` plus an ADR.

---

## 12. Documentation Rules

- Documentation lives next to what it describes. `docs/` holds only cross-component material.
- Do not duplicate architecture text into components. Reference the canonical file.
- Status and context documents carry a `Last reviewed:` date.
- If code invalidates documentation, update both in the same work session.
- Outdated documentation is worse than short documentation.

---

## 13. Definition of Done

```text
[ ] implementation complete
[ ] tests added/updated
[ ] tests pass
[ ] lint passes
[ ] relevant contract updated
[ ] README updated if behaviour changed
[ ] STATUS.md updated
[ ] TASKS.md updated
[ ] task file updated
[ ] ADR created/updated if architecture changed
[ ] no secrets introduced
[ ] no unrelated changes
[ ] handoff state is clear
```

---

## 14. Finish Procedure

Before ending a work session:

1. run relevant tests,
2. update the component `STATUS.md`,
3. update the component `TASKS.md`,
4. update the active task file,
5. write handoff notes if the task is unfinished,
6. update contracts if they changed,
7. write or update ADRs for architectural decisions,
8. leave the repository in an understandable state,
9. commit coherent work.

---

## 15. Autonomy

Continue autonomously for normal engineering decisions. Investigate, choose the
best-supported option, document the reasoning, continue.

Stop and ask only when an action would:

- destroy existing unrelated data,
- irreversibly modify unrelated infrastructure,
- expose credentials or secrets,
- require purchasing an external service,
- require credentials that are not available,
- cause an externally visible irreversible production action,
- force a major architecture decision where research shows multiple incompatible approaches
  with no defensible preference.

---

## 16. Forbidden Actions

- Committing secrets of any kind.
- Modifying unrelated Proxmox workloads or deleting VMs you did not create.
- Bypassing a documented contract to reach another component's internals.
- Adding a placeholder file that carries no information.
- Marking a task done with failing tests or stale documentation.
- Turning an experiment into a production path without an ADR.
- Writing "we decided this earlier" instead of recording the decision.
