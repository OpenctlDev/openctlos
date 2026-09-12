# Context — `desktop.shell`

The shell runtime and the shell API.

Read in this order:

1. `/AGENTS.md`
2. `/docs/ARCHITECTURE.md`
3. `/desktop/AGENTS.md`
4. `/desktop/shell/AGENTS.md`
5. `/desktop/shell/STATUS.md`
6. `/desktop/shell/TASKS.md`

Interface you own:

- `/docs/contracts/shell-api.md`
- `desktop/shell/contracts/surfaces.yaml` (surface placement declaration)

Contracts you consume:

- `/docs/contracts/display-service.md`
- `/docs/contracts/system-status.md`
- `/docs/contracts/session-api.md`

Relevant ADRs:

- ADR-0002 — compositor architecture, which makes surfaces layer-shell clients
- ADR-0005 — toolkit and design system

Surfaces (read one only if your task touches it):

```text
navbar  dock  launcher  notifications  control-center  lockscreen  workspace
```

Design intent: `/docs/DESIGN.md`. Visual values come from `desktop/design-system`, never
from here.
