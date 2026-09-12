# desktop

Everything that makes OpenctlOS User a desktop: the Wayland session, the Openctl Shell, the
design system all surfaces share, window management, and the portals that let sandboxed
applications reach the system safely.

## Shape

```text
core (contracts)
   ↓
compositor            session, outputs, input, display configuration
   ↓ shell-api, display-service
shell                 navbar, dock, launcher, notifications, control center, lockscreen, workspace
   ↓ tokens, components
design-system         the only place visual values are defined
```

`window-management` sets placement and workspace policy; `portals` exposes a controlled
subset of all of it to sandboxed applications.

## Principles

- The compositor is an implementation detail behind two contracts (ADR-0002).
- Every visual value comes from the design system (ADR-0005).
- Interaction latency beats visual effects: quality adapts, layout does not.
- Accessibility is part of done, not a later milestone.

## Where to start

`CONTEXT.md`, then the subsystem's own `CONTEXT.md`. `/docs/DESIGN.md` explains the intent
behind what you will be building.
