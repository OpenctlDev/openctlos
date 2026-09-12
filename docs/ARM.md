# OpenctlOS on ARM64

Last reviewed: 2026-09-12
Status: research. No ARM64 image exists yet.

---

## 1. Position

`arm64` (aarch64) is a peer architecture, not a port. Image definitions, packaging and
component sources are shared with `x86_64`; only `platform/arm64/` differs.

## 2. Why it is harder than x86_64

| Problem | Consequence |
|---|---|
| No single firmware standard | Boot differs per board; UEFI+ACPI targets are cheap, device-tree targets are expensive |
| Per-board device trees | Each target needs its own enablement and its own test device |
| Vendor kernels | Some boards need out-of-tree kernels, which conflicts with a single kernel policy |
| Verified boot varies | Secure Boot equivalence is per-platform, not universal |
| GPU stack fragmentation | Mali, Adreno, Apple, Nvidia Tegra and server GPUs behave very differently |
| Build throughput | Emulated builds on x86_64 hosts are slow enough to distort iteration |

## 3. Target tiering

| Tier | Definition | Commitment |
|---|---|---|
| Tier 1 | SystemReady-class UEFI + ACPI, mainline kernel, tested in the lab every night | Images published, regressions block a release |
| Tier 2 | Device-tree board with mainline support, tested before milestones | Images published, regressions are known issues |
| Tier 3 | Community board, definitions accepted, not tested by us | No published image |

Concrete targets are chosen when hardware is available; until then the tier definitions and
the requirement "at least one Tier 1 target boots" stand as the planning constraint.

## 4. Policy

- One kernel policy across architectures. A board needing an out-of-tree vendor kernel is
  Tier 3 until mainline support exists.
- Firmware blobs are packaged, never dropped into an image by hand.
- `platform/arm64/` holds bootloader configuration, device trees, firmware packaging and
  per-target notes. Nothing outside `platform/` may branch on architecture beyond the flags
  the build system provides.
- The Server edition is the first ARM64 target: fewer graphics dependencies, and it maps to
  real ARM server and single-board use.

## 5. Build strategy

**Measured constraint (2026-09-12):** the development lab is a single x86_64 node
(`infrastructure/proxmox/STATUS.md`). There is no ARM64 hardware, so every ARM64 build today
would be emulated, and no Tier 1 target can be tested in the lab. Acquiring one ARM64 machine
is the cheapest way to unblock this, and until then ARM64 stays research.

Preferred: native ARM64 build hosts (a VM on ARM hardware, or an ARM builder in the lab).
Fallback: emulation on x86_64 for definition-level work, accepted only where build time stays
tolerable. The choice per stage is recorded in `build/STATUS.md`.

## 6. Acceptance criteria for "ARM64 supported"

- [ ] Core image builds from the shared definitions for `arm64`.
- [ ] It boots unattended on one Tier 1 target and in an emulated UEFI VM.
- [ ] Networking, users, and `octl system info` work identically to x86_64.
- [ ] The update path applies and rolls back on ARM64.
- [ ] The User edition starts a graphical session on one tested GPU.
- [ ] Nightly CI covers the Tier 1 target.

---

## Related

- `platform/arm64/` — implementation
- `docs/BUILDING.md` — cross-architecture builds
- ADR-0001 — base distribution, which constrains ARM64 options
