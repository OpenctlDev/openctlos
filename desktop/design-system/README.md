<!-- Generated from /components.yaml by tools/scaffold_component.py. Edit the registry entry and regenerate, or set docs: handwritten to take this file over by hand. -->

# desktop.design-system

The single source of visual values - tokens, materials, motion, components, icons.

Part of `desktop` (`desktop`).

## Why it exists

- design tokens exported as JSON and as a QML module
- the component library, materials and motion curves
- the icon set
- the generated theme mapping for non-Openctl toolkits

## What it is not

- design intent, which is documented in docs/DESIGN.md
- per-surface layout decisions (each shell surface)

## From the outside

Exposes: design tokens and the component library.
Consumes: nothing yet.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
