# OpenctlOS User Edition

Last reviewed: 2026-09-12
Implementation: `desktop/`, `apps/`. Shared foundation: `core/`.

---

## 1. Position

OpenctlOS User is Core plus a graphical session: a Wayland compositor, the Openctl Shell, the
design system, and the system applications. It is meant to feel like one product rather than
an assembly of parts.

## 2. Composition

```text
core/                      boot, base, hardware, network, security, accounts, update, recovery, octl
desktop/compositor         Wayland session, outputs, input, rendering
desktop/shell              navbar, dock, launcher, notifications, control center, lockscreen, workspace
desktop/design-system      tokens, materials, motion, components, icons
desktop/window-management  placement, workspaces, window animation policy
desktop/portals            sandboxed application access to the shell and the system
apps/                      Settings, Files, Store, Terminal, Updater, System Monitor, Disk Utility, Account, Screenshot
```

## 3. Experience commitments

- Consistent: one design system across shell, applications, installer and recovery.
- Responsive: interaction latency is prioritised over visual effects; quality adapts to
  hardware (`docs/DESIGN.md` section 6).
- Predictable: no surprise reboots, no silent background changes, no dark patterns in setup.
- Recoverable: the user can always get back to a working system without external media.
- Optional cloud: Account and Cloud Drive add value but are never required.

## 4. Setup flow

```text
Language → Keyboard → Network → Account → Privacy → Appearance → Done
```

The Account step offers three equal choices: sign in with Openctl, create an Openctl Account,
or continue with a local account. The local path must never be visually demoted or hidden
behind an extra screen.

The Privacy step states plainly what leaves the machine (nothing, by default).

## 5. Hardware range

| Class | Expectation |
|---|---|
| Low-end (4 threads, integrated graphics, 8 GB) | Usable at `Performance` or `Balanced` quality |
| Mainstream laptop/desktop | `Balanced` or `High` |
| High-end / workstation | `Ultra`, multi-monitor, high refresh rate |

Fractional scaling, multi-monitor, VRR and HDR are goals of the compositor decision
(ADR-0002) and are tracked in `desktop/STATUS.md`.

## 6. Applications

System applications ship inside the image because they must work before any repository is
reachable. Everything else arrives sandboxed through the Store (`docs/PACKAGING.md`).

## 7. Open questions

- Which system applications are essential for the Developer Preview versus deferrable.
- Whether the file manager owns cloud sync UI, or Cloud Drive provides a shared surface.
- Session restore scope: which applications restore state after a reboot.

---

## Related

- `desktop/AGENTS.md`, `apps/AGENTS.md`
- `docs/DESIGN.md`, `docs/ARCHITECTURE.md`
- ADR-0002, ADR-0005
