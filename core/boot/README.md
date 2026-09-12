<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.boot

Bootloader configuration, boot entries, measured boot and boot branding.

Part of `core` (`core`).

## Why it exists

- bootloader configuration and generated boot entries
- deployment boot entries and fallback ordering
- measured boot into the TPM
- boot-time branding

## What it is not

- staging deployments (core.update)
- disk encryption policy (core.security)
- firmware and device trees (platform)

## From the outside

Exposes: boot entry management used by core.update and core.recovery.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
