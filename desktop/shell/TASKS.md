# Tasks — `desktop.shell`

Task ids use the prefix `SHELL`. Surfaces use their own prefixes.

## Active

- [ ] none

## Next

- [ ] `SHELL-001` Write `contracts/surfaces.yaml`: every surface, its layer, anchor,
      exclusive zone and keyboard mode, with conflict rules
- [ ] `SHELL-002` Shell runtime: surface lifecycle, restart on crash, session integration
- [ ] `SHELL-003` Implement `org.openctl.Shell1` with contract tests for every property

## Later

- [ ] `SHELL-004` Quality level propagation and its effect on surface rendering
- [ ] `SHELL-005` Accessibility announcements (`Announce`) and focus handling across surfaces
- [ ] `SHELL-006` Per-output surface instances and hotplug behaviour, shared by all surfaces
- [ ] `SHELL-007` Shell startup performance budget and measurement

## Blocked

- [ ] `SHELL-002` and later need a session to run in: blocked on `COMP-001`.
- [ ] Anything visual is blocked on `DS-001` (tokens), because hard-coded values are not
      allowed even temporarily.
