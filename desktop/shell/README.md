# desktop.shell

The Openctl Shell: the runtime that hosts every shell surface, plus the API those surfaces
share.

## Surfaces

```text
navbar           top surface: status, active application, system menu trigger
dock             application launching and window switching
launcher         application launcher and system-wide search
notifications    delivery, history, do not disturb
control-center   quick settings
lockscreen       lock, unlock and what is visible while locked
workspace        workspace overview and switching
```

Each is an independent component with its own context documents, so a surface can be worked
on without loading the rest of the shell.

## What the runtime provides

- Surface lifecycle and crash isolation: one surface failing does not end the session.
- Shell-wide state — theme, adaptive quality, motion and transparency preferences, active
  window — through `org.openctl.Shell1`.
- Placement arbitration from a declared surface table, so two surfaces cannot claim the same
  screen edge.

## From the outside

`/docs/contracts/shell-api.md` is the interface. Anything not in it is not available to
surfaces, and asking for more is a contract change, not a local workaround.

## Where to start

`CONTEXT.md`. For a specific surface, go straight to that surface's `CONTEXT.md`.
