# OpenctlOS Product Definition

Last reviewed: 2026-09-12

---

## 1. What OpenctlOS is

A Linux operating-system product in two editions built from one core:

- **OpenctlOS User** — a cohesive desktop system with its own shell, design language and
  application delivery. It should feel integrated in the way commercial operating systems
  do, while keeping an Openctl identity.
- **OpenctlOS Server** — a terminal-first system for headless machines, sharing the same
  core, update model and management CLI.

## 2. Who it is for

| Audience | Edition | Needs |
|---|---|---|
| People who want a polished Linux desktop that does not need maintenance | User | Good defaults, safe updates, easy recovery, an app store |
| Developers on mixed hardware | User | Performance, terminal, containers, sane package story |
| Self-hosters and small infrastructure operators | Server | Minimal footprint, SSH, containers, rollback, offline operation |
| Fleet operators | Both | Identical core, one CLI, signed updates, reproducible images |

## 3. Product principles

1. **Local first.** Every online feature — Account, Cloud Drive, Store sign-in, telemetry —
   is optional. A machine that never touches the network is a fully supported configuration.
2. **Recoverable by default.** A failed update must never require reinstalling. Rollback is
   a product feature, not a rescue procedure.
3. **Predictable.** The same image definition produces the same image. What the user sees
   in the Store is what the repository signed.
4. **Responsive over decorative.** Effects are adaptive; interaction latency wins over
   visual maximalism on weak hardware.
5. **Honest about state.** The system tells the user what it is doing, what failed, and what
   it will do next. No silent failure, no fake progress.
6. **One identity.** Shell, apps, installer and recovery share the design system. Nothing
   looks bolted on.
7. **Own design language.** Inspiration from layered, translucent interfaces is welcome;
   copying another vendor's design is not.

## 4. Editions in one table

| Aspect | User | Server |
|---|---|---|
| Session | Wayland compositor + Openctl Shell | Text console + SSH |
| Idle footprint target | Comfortable on 8 GB / 4 threads | Usable on 1 GB / 1 vCPU |
| Applications | Sandboxed apps from the Store | Container workloads, system packages |
| Account | Optional sign-in during setup | Optional, off by default |
| Updates | Same transactional model, user-facing UI | Same model, CLI and automation |
| Recovery | Graphical recovery environment | Text recovery environment |

## 5. Feature commitments for 1.0

- Guided installation with full-disk encryption.
- Transactional updates with verification and automatic rollback.
- Recovery environment: repair, rollback, restore, reset, reinstall, terminal, disk utility.
- Hardware detection covering current AMD/Intel graphics, common NVIDIA configurations,
  Wi-Fi, Bluetooth, audio, printers.
- Openctl Store with signed applications and a documented publishing path.
- Openctl Account: device identity, settings sync, passkeys, device revocation — all optional.
- Cloud Drive integrated into Files, and removable without breaking Files.
- Accessibility: keyboard navigation, screen-reader path, contrast and reduced-motion modes.
- `octl` covering system info, update, rollback, packages, hardware, account and cloud state.
- Both architectures, both editions, from one build pipeline.

## 6. Explicit non-goals

- Not a macOS, Windows or GNOME clone.
- Not a general-purpose "install anything from anywhere" distribution; delivery is curated
  and signed.
- Not a replacement for standard Linux tooling. `octl` wraps and coordinates; it does not
  hide `ip`, `systemctl` or `podman`.
- Not a telemetry-funded product. Telemetry, if it ships, is opt-in and inspectable.
- Not a per-device vertical integration story: no dependency on Openctl-branded hardware.

## 7. Success measures

| Measure | Target |
|---|---|
| Failed-update recovery without user action | 100% of health-check failures roll back automatically |
| First-boot to usable desktop | Under 60 s on a 2020-class laptop |
| Shell interaction latency | Under 16 ms frame time at the "Balanced" quality level |
| Reproducibility | Two builds of the same definition yield the same image digest |
| Agent handoff | A new agent can continue any active task from repository files alone |

The last measure is a product requirement, not an internal convenience: see `AGENTS.md`.
