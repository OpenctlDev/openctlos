<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Tasks — `core.cli`

Task ids use the prefix `OCTL` (`OCTL-001`, `OCTL-002`, ...). A task that needs
more than one line gets its own file in `/.tasks/`.

## Active

- [ ] none

## Next

- [ ] `OCTL-001` Done: `octl system info` with `--json`, reading the image build record. Source in `src/octl`, tests in `tests/`.
- [ ] `OCTL-002` Read the deployed digest from bootc on a real system, and cover it with a test that runs inside an image.
- [ ] `OCTL-003` Implement `octl system update` and `octl system rollback` against the update-service contract.

## Later

- [ ] none recorded

## Blocked

- [ ] work that depends on ADR-0006, which is still `Proposed`
