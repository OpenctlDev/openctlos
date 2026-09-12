<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# services.account

Openctl Account - identity, sign-in, devices, entitlements, encrypted settings sync.

Part of `services` (`services`).

## Why it exists

- the account backend and its web frontend
- the account contract, token lifetime and revocation policy
- encrypted settings-sync storage

## What it is not

- local accounts (core.accounts)
- the account application UI (apps.account)
- cloud file storage (services.cloud-drive)

## From the outside

Exposes: account-service.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
