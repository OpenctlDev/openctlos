# ADR-0006 — User/Server shared-core model

Status: **Proposed**
Date: 2026-09-12
Deciders: OpenctlOS architecture
Supersedes: none

---

## Context

OpenctlOS ships two editions. They must share boot, hardware handling, networking, security,
accounts, updates, recovery and the management CLI, or we will maintain two operating systems
and ship two sets of bugs. At the same time the Server edition must stay small, headless and
free of desktop dependencies, and the User edition must not be constrained by server needs.

The risk to avoid is the common one: a shared core that slowly grows desktop assumptions,
until the Server image pulls in a display stack "because something needed it".

## Decision

**One Core, two additive layers, enforced by the build and by CI.**

```text
Core     = base image + core/ content            (boots, networks, updates, recovers, octl)
User     = Core + desktop/ + apps/ content
Server   = Core + server/ content
```

Rules:

1. Core must build and boot with no `desktop/`, `apps/` or `server/` content present. This is
   a build-time test, not a convention.
2. Editions add; they never fork or patch Core. A change that only one edition needs belongs
   in that edition's layer, or behind a Core interface both editions can use.
3. No Core component may depend on a `desktop.*` or `apps.*` component. CI enforces this from
   `components.yaml`.
4. Shared functionality exists exactly once. If both editions need it, it moves into Core in
   the same change that would have duplicated it.
5. Edition-specific behaviour inside a Core component is expressed through a declared edition
   profile (`core/base/profiles/`), not through scattered conditionals.
6. `octl` is Core and must work identically on both editions, with subcommands degrading
   cleanly when a subsystem is absent.

## Alternatives

| Option | Duplication | Divergence risk | Verdict |
|---|---|---|---|
| **One Core, additive edition layers** (chosen) | None | Controlled by CI checks | Chosen |
| Two independent distributions sharing packages | High | High: they drift within a release | Rejected |
| One image with the desktop disabled at runtime | None | Server carries desktop content it never uses: size, attack surface, update cost | Rejected |
| Server as a "role" applied to the User image | None | Same as above, plus the desktop becomes a Server dependency | Rejected |

## Advantages

- One update mechanism, one recovery environment, one security model, one CLI to document and
  test.
- A fix in Core reaches both editions in the same build.
- Server stays small because desktop content was never in the image to begin with.
- The boundary is testable: build Core alone, and check the dependency graph.

## Disadvantages

- Core changes are higher risk, because they affect both editions at once.
- Edition profiles add a concept that must be documented and kept small, or they become a
  configuration maze.
- Some features (recovery, installer) need two front ends over one implementation, which is
  more work than writing one.

## Consequences

- `core/` owns everything shared. `desktop/` and `apps/` are User-only. `server/` is
  Server-only.
- Every component declares its edition scope in `component.yaml` (`core`, `user`, `server`).
- CI fails a build if a `core` or `server` component depends on a `user`-scoped component.
- The recovery environment and the installer share implementations across editions, with
  separate front ends (`docs/RECOVERY.md`, `installer/`).
- An edition-specific front end is its own component with its own edition scope, even when
  it lives inside a shared component's directory: `installer.ui` and `core.recovery.ui` are
  `user`-scoped, while `installer` and `core.recovery` stay edition-neutral. This keeps the
  dependency check meaningful instead of forcing a shared component to depend on the design
  system.
- The v0.1 gate requires both a User test VM and a Server test VM booting from the same Core.

## Migration

None. If a Core component turns out to be desktop-specific, it moves to `desktop/` with an
ADR noting the correction, rather than being special-cased in Core.

## Related Components

`core` and all its subsystems, `desktop`, `apps`, `server`, `installer`, `build`
