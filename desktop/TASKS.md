# Tasks — `desktop`

Task ids use the prefix `DESK` for layer-wide work. Subsystems use `COMP`, `DS`, `SHELL`,
`NAV`, `DOCK`, `LAUNCH`, `NOTIF`, `CC`, `LOCK`, `WS`, `WM`, `PORTAL`.

## Active

- [ ] none

## Next

- [ ] `DESK-001` Define the desktop session startup order and who owns each step
- [ ] `DESK-002` Specify adaptive quality: how the level is chosen, propagated and tested
- [ ] `DESK-003` Write the desktop accessibility checklist that every surface must pass

## Later

- [ ] `DESK-004` Multi-monitor behaviour policy across surfaces (which surface appears where)
- [ ] `DESK-005` Session restore scope for the User edition
- [ ] `DESK-006` Desktop performance budget per surface, derived from the frame-time gate

## Blocked

- [ ] Everything that needs a running session is blocked on `COMP-001`, which is itself
      blocked on the first Core image (`BUILD-001`).
