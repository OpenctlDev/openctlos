<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# core.networking

Connectivity, DNS, VPN plumbing and the network status provider.

Part of `core` (`core`).

## Why it exists

- network device and connection management
- DNS configuration and resolution policy
- VPN plumbing
- the firewall default policy

## What it is not

- network UI (apps.settings, desktop.shell.control-center)
- credential storage (core.security)

## From the outside

Exposes: network-status.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
