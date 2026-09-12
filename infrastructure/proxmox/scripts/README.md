# Lab scripts

Scripts that create, reset and destroy OpenctlOS lab VMs from definitions.

Rules for anything added here:

1. **Read-only by default.** A script that changes state takes an explicit flag or a
   confirmation prompt, and prints exactly what it will change before it does it.
2. **Definition-driven.** The VM shape comes from a definition file in this directory, not
   from arguments a person has to remember.
3. **No credentials.** Read them from the environment (`.env`, git-ignored). Never default a
   password in a script, never echo one.
4. **Never touch a VM absent from `VMS.md`.** Scripts filter by the `openctlos-` name prefix
   and refuse anything outside it.
5. **Idempotent where possible.** Running twice should not produce two machines.

Nothing here yet: `PROX-002` adds the first scripts, after the audit in `PROX-001`.
