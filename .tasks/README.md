# Tasks

Small work lives in a component's `TASKS.md`. Anything substantial gets a stable id and its
own file here, so that the task can be handed to another agent with one sentence:

```text
Continue NAV-014.
```

## Ids

`<PREFIX>-<NNN>`, numbered per component, never reused, never renumbered. Prefixes are
declared in `/components.yaml` (`tasks_prefix`) and are unique across the repository.

Current prefixes:

```text
CORE BOOT BASE HW NET SEC ACCT UPDATE RECOV OCTL
DESK COMP DS SHELL NAV DOCK LAUNCH NOTIF CC LOCK WS WM PORTAL
APPS SET FILES STORE-UI TERM UPD-UI MON DISK ACC-UI SHOT
SVC ACCOUNT DRIVE SYNC STORE STORE-BE STORE-CL STORE-REPO TELEM
SRV INSTALL PKG PLAT BUILD INFRA PROX TEST TOOLS
```

`./dev components` prints the current list from the registry.

## File format

```text
# <ID> — <title>

Status:        Not started | Active | Blocked | Complete
Component:     <component id>
Context:       <path to that component's CONTEXT.md>
Owner:         <who is working on it, or "unassigned">
Dependencies:  <task ids or "none">

## Goal
## Context
## Relevant files
## Allowed scope
## Interfaces
## Implementation notes
## Acceptance criteria
## Tests
## Risks
## Progress
## Handoff
```

## Rules

1. A task file must be enough on its own. Never write "as discussed" or "see the previous
   conversation".
2. Update `## Progress` as you work and `## Handoff` before you stop, if the task is not
   finished. Handoff notes say what changed, what works, what does not, what you ruled out,
   and the next concrete step.
3. When a task is complete, move the file to `.tasks/completed/` in the same commit that
   ticks it off in the component's `TASKS.md`.
4. Acceptance criteria are testable statements, not intentions.
5. `## Allowed scope` names the directories the task may touch. Anything outside it is a
   scope escalation: follow `/AGENTS.md` section 6.
