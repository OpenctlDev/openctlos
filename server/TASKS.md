<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Tasks — `server`

Task ids use the prefix `SRV` (`SRV-001`, `SRV-002`, ...). A task that needs
more than one line gets its own file in `/.tasks/`.

## Active

- [ ] none

## Next

- [ ] `SRV-001` Build the Server image from Core with SSH, firewall defaults and no desktop content.
- [ ] `SRV-002` Add the CI check that fails the build if a desktop component is pulled in.
- [ ] `SRV-003` Measure idle memory and boot-to-SSH time, and record them in STATUS.md.

## Later

- [ ] none recorded

## Blocked

- [ ] work that depends on ADR-0006, which is still `Proposed`
