<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.security

Secure Boot, TPM, disk encryption, MAC policy, sandbox policy and credential storage.

Part of `core` (`core`).

## Why it exists

- Secure Boot and measured-boot policy
- TPM usage and key sealing
- disk encryption policy and recovery keys
- mandatory access control and seccomp policy
- the credential store
- the sandbox policy consumed by portals and the Store

## What it is not

- artifact signing infrastructure (packaging)
- update verification logic (core.update, which uses this component's key material)

## From the outside

Exposes: credential store interface, sandbox policy definition.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
