<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# Context — `desktop.shell.control-center`

Quick settings panel for network, audio, display, power and sync state.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/desktop/AGENTS.md`
4. `/desktop/shell/AGENTS.md`
5. `/desktop/shell/control-center/AGENTS.md`
6. `/desktop/shell/control-center/STATUS.md`
7. `/desktop/shell/control-center/TASKS.md`

Contracts this component depends on:

- `/docs/contracts/shell-api.md`
- `/docs/contracts/system-status.md`
- `/docs/contracts/network-status.md`
- `/docs/contracts/audio-status.md`
- `/docs/contracts/battery-status.md`
- `/docs/contracts/cloud-drive.md`

Relevant ADRs:

- ADR-0002
- ADR-0005

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

- `desktop.shell`
- `desktop.design-system`

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
