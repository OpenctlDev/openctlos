# Architecture Decision Records

An ADR records a decision that is expensive to reverse: something that shapes the product,
constrains other components, or would otherwise be re-argued from memory.

## When to write one

Write an ADR when a change:

- picks a base technology (distribution, compositor, toolkit, packaging, update mechanism),
- changes a contract in a way consumers must adapt to,
- changes the repository structure defined in the root `AGENTS.md`,
- promotes an experiment into a production path,
- or resolves a question that previously had no defensible answer.

Do not write an ADR for ordinary implementation choices. Those belong in the component's own
documentation.

## Numbering and status

Files are `ADR-XXXX-short-title.md`, numbered sequentially, never renumbered.

```text
Proposed      written, not yet binding; implementation against it must be an experiment
Accepted      binding; components may depend on it
Deprecated    no longer recommended, not yet replaced
Superseded    replaced by a later ADR, which must be named
```

An ADR is never deleted or rewritten after acceptance. To change a decision, write a new ADR
that supersedes it and update the old one's status line.

## Format

```text
# ADR-XXXX — Title

Status:
Date:
Deciders:
Supersedes / Superseded by:

## Context
## Decision
## Alternatives
## Advantages
## Disadvantages
## Consequences
## Migration
## Related Components
```

An ADR must be readable on its own. State the situation and the evidence rather than
referring to a conversation.

## Index

| ADR | Title | Status |
|---|---|---|
| [ADR-0001](ADR-0001-base-distribution.md) | Base distribution and image model | Proposed |
| [ADR-0002](ADR-0002-desktop-compositor.md) | Desktop and compositor architecture | Proposed |
| [ADR-0003](ADR-0003-application-packaging.md) | Application packaging | Proposed |
| [ADR-0004](ADR-0004-update-architecture.md) | System update architecture | Proposed |
| [ADR-0005](ADR-0005-gui-toolkit.md) | GUI toolkit and design system implementation | Proposed |
| [ADR-0006](ADR-0006-shared-core-model.md) | User/Server shared-core model | Proposed |

Every ADR above is `Proposed`. Until an ADR is accepted, work that depends on it belongs in
`experiments/` or behind a feature flag.
