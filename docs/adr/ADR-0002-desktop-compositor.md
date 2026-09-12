# ADR-0002 — Desktop and compositor architecture

Status: **Proposed**
Date: 2026-09-12
Deciders: OpenctlOS architecture
Supersedes: none

---

## Context

The User edition needs a Wayland session with smooth animation, fractional scaling, reliable
multi-monitor behaviour, VRR, a credible HDR path, and working NVIDIA support — plus an
Openctl-specific shell (navbar, dock, launcher, notifications, control center, lockscreen,
workspaces) that looks like our product rather than someone else's desktop.

Writing a compositor is the most expensive single decision available to us. A modern
compositor is not a rendering loop: it is colour management, input methods, tablets, touch,
accessibility, session management, screen capture, drag and drop, XWayland, fractional
scaling, explicit sync, per-output timing, and a decade of protocol edge cases. Every hour
spent there is an hour not spent on the product.

At the same time, adopting an existing desktop wholesale gives us someone else's shell, and
"OpenctlOS" becomes a theme — explicitly rejected in `docs/PRODUCT.md`.

## Decision

**Adopt a mature existing Wayland compositor and build the Openctl Shell as a separate
layer-shell client on top of it.**

Concretely:

- The compositor is a maintained upstream compositor that implements `wlr-layer-shell`, and
  ships fractional scaling, VRR, explicit sync and a working HDR path. KWin (Plasma 6) is the
  reference choice; wlroots-based compositors are the alternative family.
- The Openctl Shell (`desktop/shell/*`) is a Wayland client using `wlr-layer-shell` for its
  surfaces. It is not a plugin of the compositor's own shell.
- Everything the shell needs from the compositor beyond standard protocols is expressed in
  the **shell API contract** (`docs/contracts/shell-api.md`) and the **display service
  contract** (`docs/contracts/display-service.md`). Shell surfaces never call
  compositor-internal APIs.
- The compositor's own desktop shell, panels and default applications are not shipped.
- Swapping the compositor must require changes only in `desktop/compositor` and the
  implementations behind those two contracts.

## Alternatives

| Option | Product identity | Cost | Risk |
|---|---|---|---|
| **Existing compositor + own layer-shell client** (chosen) | Ours: every visible surface is our code | Medium | Upstream protocol churn; some behaviour we do not control |
| Fork an existing desktop and re-skin it | Weak — it stays recognisably theirs | Low initially, high later | Fork maintenance grows without bound; explicitly rejected by the product definition |
| Write a compositor on a compositor toolkit (wlroots or Smithay) | Total | Very high | Years of protocol work before feature parity; a small team cannot keep up with colour management, input, accessibility |
| Extend a compositor that has no layer-shell and use its extension system | Ours in appearance only | Medium | We inherit their extension model and their release cadence as a hard dependency |

## Advantages

- Upstream carries the expensive, unglamorous work: input, protocols, scaling, HDR, drivers.
- Our differentiators — shell surfaces, motion, materials, workflow — are exactly what we
  write ourselves.
- `wlr-layer-shell` is an established protocol, so the shell is portable between compositors
  in the same family.
- We can evaluate a second compositor later without rewriting shell surfaces, because the
  boundary is a contract.

## Disadvantages

- We do not control the compositor's release cadence or regressions.
- Some behaviour (window animations, tiling policy) partly lives upstream, so
  `desktop/window-management` must be explicit about what we can and cannot influence.
- Layer-shell support and quality vary between compositors, which constrains the choice set.
- The visual result depends on upstream rendering details we may need to work around.

## Consequences

- `desktop/compositor` owns the session, the compositor configuration, and the
  implementations of the shell-api and display-service contracts. It is the only component
  allowed to know which compositor is in use.
- `desktop/shell/*` components are ordinary Wayland clients. Any shell code that imports a
  compositor-specific symbol is a defect.
- A compositor-specific patch must be a maintained patch in `desktop/compositor/patches/`
  with a stated upstreaming plan — not a fork.
- Accessibility and screen capture flow through portals (`desktop/portals`), not through
  private shell interfaces.
- `experiments/compositor-*` is where any own-compositor investigation lives, with metrics,
  and it may not become a production path without superseding this ADR.

## Decision gate

Accept when, on the Core image from ADR-0001:

1. A session starts with the candidate compositor and no upstream shell present.
2. A minimal layer-shell surface renders on every output and survives hotplug.
3. Fractional scaling, VRR and multi-monitor behave correctly on the reference targets.
4. Frame timing at `Balanced` quality meets the gate in `docs/TESTING.md` on the low-end
   reference target.
5. NVIDIA behaves acceptably on one tested configuration.
6. The shell-api and display-service contracts are written and implemented.

Tasks: `COMP-001` … `COMP-004`, `NAV-001`.

## Migration

None yet. If the gate fails for the reference choice, re-run it against a wlroots-based
compositor; the shell code should not need to change, and that is itself a test of this
decision.

## Related Components

`desktop.compositor`, `desktop.shell`, `desktop.shell.navbar`, `desktop.window-management`,
`desktop.portals`, `desktop.design-system`
