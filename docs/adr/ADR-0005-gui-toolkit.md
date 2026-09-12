# ADR-0005 — GUI toolkit and design system implementation

Status: **Proposed**
Date: 2026-09-12
Deciders: OpenctlOS architecture
Supersedes: none

---

## Context

The shell surfaces, the system applications, the installer and the recovery environment must
look like one product. That requires one toolkit for our own code and one implementation of
the design language, plus a way for third-party applications written in other toolkits to
look reasonable without being forced to adopt ours.

Requirements: GPU-accelerated scene rendering with interruptible animation, first-class
Wayland and layer-shell support, fractional scaling, accessibility support, good performance
on low-end and ARM hardware, and a declarative UI language that keeps shell work fast.

## Decision

- **Qt 6 with QML** for the Openctl Shell, the system applications, the installer's graphical
  front end and the graphical recovery environment.
- The **design system is implemented once** in `desktop/design-system` as:
  - `tokens/` — colours, typography, spacing, radius, materials, motion curves, exported as
    JSON so non-QML consumers can read the same values,
  - a QML module of components built on those tokens,
  - an icon set on one grid,
  - documentation of usage rules (`docs/DESIGN.md` is the intent; the module is the source
    of values).
- No component hard-codes a colour, radius, blur or duration. Values come from tokens.
- Third-party applications are not required to use our toolkit. We ship a GTK theme mapping
  generated from the same tokens so that common applications look native enough, and we
  document the tokens for anyone who wants closer integration.
- Web technology is not used for shell surfaces or system applications.

## Alternatives

| Option | Animation and performance | Layer-shell | Cross-toolkit theming | Verdict |
|---|---|---|---|---|
| **Qt 6 + QML** (chosen) | Scene graph, declarative animation, good on ARM | Available through established bindings | We generate a GTK mapping from our tokens | Chosen |
| GTK 4 + libadwaita | Good | Available | Strong for GTK apps, weaker for Qt apps | Viable; rejected because libadwaita's design opinions fight an independent design language |
| Web stack (Electron-class) per surface | Poor for shell surfaces: memory, latency, input | Not native | Irrelevant | Rejected |
| Custom immediate-mode UI | Total control | We implement everything | None | Rejected: accessibility and input-method support alone would dominate the schedule |
| Mixed toolkits per application | Varies | Varies | Impossible to keep consistent | Rejected: it is the failure mode this ADR exists to prevent |

## Advantages

- One declarative language for every surface we own, which keeps shell iteration fast.
- The scene graph gives interruptible, GPU-accelerated animation, which `docs/DESIGN.md`
  requires.
- Tokens exported as JSON let the installer, recovery, documentation and the GTK mapping
  share exactly one set of values.
- Qt runs well on ARM and on weak GPUs, which matters for the low-end target.

## Disadvantages

- Qt licensing and packaging must be handled deliberately for a distributed product.
- Qt accessibility on Wayland needs verification early, not at beta.
- A GTK theme mapping is approximate; some applications will still look foreign.
- QML performance requires discipline: property bindings and JavaScript in hot paths are easy
  ways to lose the frame budget.

## Consequences

- `desktop/design-system` is a required dependency of every shell surface and system app, and
  is the only component allowed to define visual values.
- Shell components declare `desktop.design-system` in their `component.yaml`.
- A design-system change that alters a token is reviewed as an interface change, because
  every consumer inherits it.
- Performance tests measure QML frame timing at each adaptive quality level
  (`docs/TESTING.md`).
- The installer and recovery reuse the same components, so "installer look" never diverges.

## Decision gate

Accept when a layer-shell QML surface on the ADR-0002 compositor meets the frame-timing gate
on the low-end reference target, and a screen reader can navigate it.

Tasks: `DS-001` … `DS-003`, `NAV-001`.

## Migration

None. Replacing the toolkit later would mean rewriting every surface, which is why this
decision is gated on a measured prototype rather than on preference.

## Related Components

`desktop.design-system`, `desktop.shell` and all shell surfaces, `apps.*`, `installer`,
`core.recovery`
