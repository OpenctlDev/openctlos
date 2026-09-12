<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.compositor

Wayland session - outputs, input routing, rendering, protocols, display configuration.

Part of `desktop` (`desktop`).

## Why it exists

- the compositor choice, configuration and session startup
- output enumeration and display configuration
- input routing and Wayland protocol surface
- maintained compositor patches and their upstreaming plan

## What it is not

- shell surfaces (desktop.shell)
- window placement policy (desktop.window-management)
- portal implementations (desktop.portals)

## From the outside

Exposes: display-service.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
