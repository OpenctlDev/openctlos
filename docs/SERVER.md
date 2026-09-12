# OpenctlOS Server Edition

Last reviewed: 2026-09-12
Implementation: `server/`. Shared foundation: `core/`.

---

## 1. Position

OpenctlOS Server is the same Core as the User edition, with server content added and no
desktop content present. It is terminal-first, remotely managed, and fully usable offline.

## 2. Hard rules

1. No dependency on any `desktop/` or `apps/` component, directly or transitively. CI
   enforces this by building the Server image with desktop content absent.
2. No graphical session, no display server, no desktop portals in the image.
3. Every management action is possible over SSH and scriptable non-interactively.
4. The machine works with no Openctl Account, no telemetry, and no internet access.
5. The same update and rollback mechanism as the User edition, with unattended options.

## 3. Scope

| Area | Included |
|---|---|
| Access | Console, serial console, SSH with key authentication |
| Networking | Static and DHCP configuration, bonding/VLAN where the base supports it, DNS, firewall |
| Storage | Local filesystems, encrypted volumes, mount management, basic RAID configuration |
| Containers | A rootless-capable OCI runtime for workloads, with systemd-managed units |
| GPU workloads | Driver enablement as a declared image layer, for compute rather than display |
| Management | `octl` for system, packages, hardware, network, updates and recovery |
| Identity | Local accounts by default; optional Openctl Account for device identity only |

## 4. Footprint targets

| Metric | Target |
|---|---|
| Idle memory with SSH and update service | Under 400 MB |
| Idle CPU | Effectively zero: no polling loops, no desktop timers |
| Image size | Small enough to deploy over a slow link; measured and tracked in `server/STATUS.md` |
| Boot to SSH | Under 20 s on the reference VM profile |

## 5. Roles

`server/roles/` holds declarative role definitions applied on top of the base Server image:

```text
container-host     OCI runtime, networking, storage layout for workloads
storage            filesystem and share configuration
edge               minimal footprint, remote management, constrained networking
build              build-host role used by our own infrastructure
```

A role is a definition, never a manual procedure. Applying a role must be idempotent and
reversible, and must be visible in `octl system info`.

## 6. Installation

- Interactive text installer for a single machine.
- Unattended installation from a signed configuration file, for fleets.
- Both paths produce the same result and share the installer implementation.

## 7. Open questions

- Which OCI runtime, and whether it is part of Core or Server-only content.
- Whether cluster-level management is in scope for 1.0 or stays single-machine.
- Remote recovery beyond serial for headless machines (`docs/RECOVERY.md`).

---

## Related

- `server/AGENTS.md` — working rules
- `docs/UPDATES.md`, `docs/RECOVERY.md`, `docs/PACKAGING.md`
- ADR-0006 — shared-core model
