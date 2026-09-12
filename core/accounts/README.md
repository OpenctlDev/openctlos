<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.accounts

Local users, groups, guest sessions, PAM and session lifecycle.

Part of `core` (`core`).

## Why it exists

- local user and group management
- guest sessions and their cleanup
- PAM configuration and authentication policy
- session lifecycle, locking and inhibitors

## What it is not

- Openctl Account (services.account)
- the lockscreen UI (desktop.shell.lockscreen)

## From the outside

Exposes: session-api.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
