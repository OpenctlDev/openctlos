# Contributing to OpenctlOS

Last reviewed: 2026-09-12

This applies to human engineers and AI agents alike. [AGENTS.md](AGENTS.md) holds the
working rules; this file describes the practical workflow.

---

## 1. Find your component

```bash
./dev components                     # list component ids and paths
./dev component desktop.shell.navbar # show one component's directory and context file
./dev context  desktop.shell.navbar  # print the required reading list
```

Do not start by reading the repository. Start by reading one component's `CONTEXT.md`.

## 2. Pick or create a task

Each component has a `TASKS.md`. Substantial work gets a stable task ID and a file in
`.tasks/` (see [.tasks/README.md](.tasks/README.md)).

If you are handed only an ID — "continue `STORE-BE-017`" — everything you need is reachable
from `.tasks/STORE-BE-017.md` and the component context it names.

## 3. Work inside the boundary

- Change only files the component owns.
- Cross a boundary only through a contract in `docs/contracts/`.
- If the contract is insufficient, update the contract first, in its own commit, and note
  the consumers you checked.

## 4. Test and lint

```bash
./dev test <component>
./dev lint
./dev doctor
```

`./dev doctor` validates the documentation invariants that CI also enforces: registered
components exist, context documents are present, contract references resolve, ADR references
resolve, and no task is both complete and active.

## 5. Commit

One component per commit where possible.

```text
navbar: add battery indicator

Implements NAV-007.

- reads power state through the battery-status contract
- adds unit tests for threshold rendering

No interface changes.
```

Required in the body: the task ID, what changed, why, and whether an interface changed.

## 6. Branches and pull requests

```text
feature/<TASK-ID>-<slug>
fix/<TASK-ID>-<slug>
experiment/<slug>
```

A pull request description states the component, the task ID, the contracts touched, the
tests run, and anything a reviewer should not assume. The template in
`.github/pull_request_template.md` encodes this.

## 7. Finish properly

Before you stop, even mid-task:

- update the component `STATUS.md` and `TASKS.md`,
- update the task file, including `## Handoff` if the work is unfinished,
- make sure the repository explains itself without your memory.

An unfinished task with good handoff notes is more valuable than finished code nobody can
continue.

---

## Experiments

Prototypes live in `experiments/` or behind a feature flag. An experiment states the
question, the hypothesis, the implementation, the metrics, the result and the decision. When
it is done: adopt it via an ADR, reject it, or archive it. Never leave unexplained
experimental code in a production path.

## Documentation-only changes

Welcome, and held to the same standard: update `Last reviewed:` dates and keep canonical
text in one place. Do not copy architecture text into component documents; link to it.

## Security

Never commit secrets. Report a suspected leak by rotating the credential first, then
recording the incident in `docs/SECURITY.md`. Local development secrets belong in `.env`,
which is git-ignored; the required variable names are documented in `.env.example`.
