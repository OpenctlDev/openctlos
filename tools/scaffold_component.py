#!/usr/bin/env python3
"""Generate component documentation from the registry.

Every component in components.yaml with `docs: generated` gets its AGENTS.md,
CONTEXT.md, README.md, STATUS.md, TASKS.md and component.yaml written from the
registry entry, so that the registry stays the single source of truth.

Components marked `docs: handwritten` are never touched, except for their
component.yaml, which is always derived from the registry.

Usage:
    python tools/scaffold_component.py [--check] [component-id ...]

    --check   do not write; exit non-zero if any generated file is out of date
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "components.yaml"
BANNER = (
    "<!-- Generated from /components.yaml by tools/scaffold_component.py. "
    "Edit the registry entry and regenerate, or set docs: handwritten to take "
    "this file over by hand. -->"
)


def load_registry() -> dict:
    with REGISTRY.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def bullets(items, empty="None declared yet.") -> str:
    if not items:
        return empty
    return "\n".join(f"- {item}" for item in items)


def parent_ids(component_id: str, registry: dict) -> list:
    """Registered ancestors of a component id, outermost first."""
    parts = component_id.split(".")
    parents = []
    for index in range(1, len(parts)):
        candidate = ".".join(parts[:index])
        if candidate in registry["components"]:
            parents.append(candidate)
    return parents


def read_order(component_id: str, registry: dict) -> list:
    order = ["/AGENTS.md", "/docs/ARCHITECTURE.md"]
    for parent in parent_ids(component_id, registry):
        order.append(f"/{registry['components'][parent]['path']}/AGENTS.md")
    own = registry["components"][component_id]["path"]
    order += [f"/{own}/AGENTS.md", f"/{own}/STATUS.md", f"/{own}/TASKS.md"]
    return order


def render_agents(cid: str, component: dict, registry: dict) -> str:
    parents = parent_ids(cid, registry)
    inherited = "\n".join(
        f"- `/{registry['components'][p]['path']}/AGENTS.md`" for p in parents
    ) or "- (none beyond the root)"
    consumes = component.get("consumes") or []
    contract_links = (
        "\n".join(f"- `/docs/contracts/{name}.md`" for name in consumes)
        or "None. This component does not cross a boundary yet."
    )
    adrs = (
        "\n".join(f"- `/docs/adr/{adr}-*.md`" for adr in component.get("adrs") or [])
        or "None recorded yet."
    )
    languages = ", ".join(component.get("languages") or []) or (
        "Not chosen yet. Introducing one requires an ADR."
    )
    deps = ", ".join(f"`{d}`" for d in component.get("dependencies") or []) or "none"
    notes = component.get("notes")
    notes_section = f"\n## Notes for this component\n\n{notes.strip()}\n" if notes else ""
    return f"""{BANNER}

# Component — `{cid}`

{component['summary']}

Path: `{component['path']}`
Edition: `{component['edition']}` · Status: `{component['status']}` · Stability: `{component['stability']}`
Task prefix: `{component['tasks_prefix']}`

Read the inherited instructions first:

- `/AGENTS.md`
{inherited}

## Owns

{bullets(component.get('owns'))}

## Does not own

{bullets(component.get('not_owns'))}

Those systems expose interfaces. Use them; never reach into their internals.

## Exposes

{bullets(component.get('provides'), 'Nothing yet.')}

## Depends on

Components: {deps}

Contracts:

{contract_links}

## Relevant ADRs

{adrs}

## Languages and frameworks

{languages}
{notes_section}
## Commands

```bash
./dev build {cid}
./dev test  {cid}
./dev context {cid}
```

Commands that are not implemented yet exit non-zero and name the task that will implement
them. When you add a real build or test entry point, wire it into `./dev` and replace this
section with the concrete commands.

## Files you normally modify

- everything under `{component['path']}/src/` and `{component['path']}/tests/`
- this component's `STATUS.md`, `TASKS.md` and its task files

## Files you normally do not modify

- other components' directories
- `/docs/contracts/*` without updating every consumer and the contract tests
- `/components.yaml` except to record a real dependency, contract or status change
- these generated documents by hand: change `/components.yaml` and regenerate

## Before you finish

Run the checklist in `/AGENTS.md` section 13, update `STATUS.md` and `TASKS.md`, and leave
handoff notes in the task file if the work is unfinished.
"""


def render_context(cid: str, component: dict, registry: dict) -> str:
    order = "\n".join(f"{i}. `{p}`" for i, p in enumerate(read_order(cid, registry), 1))
    consumes = component.get("consumes") or []
    contracts = (
        "\n".join(f"- `/docs/contracts/{name}.md`" for name in consumes) or "- none"
    )
    adrs = "\n".join(f"- {adr}" for adr in component.get("adrs") or []) or "- none"
    deps = "\n".join(f"- `{d}`" for d in component.get("dependencies") or []) or "- none"
    return f"""{BANNER}

# Context — `{cid}`

{component['summary']}

Read in this order:

{order}

Contracts this component depends on:

{contracts}

Relevant ADRs:

{adrs}

Neighbouring components (read their `CONTEXT.md` only if your task crosses the boundary):

{deps}

Do not load unrelated subsystems. If this list is not enough to do the work, that is a
documentation defect: fix it as part of your task.
"""


def render_readme(cid: str, component: dict, registry: dict) -> str:
    parents = parent_ids(cid, registry)
    parent_line = (
        f"Part of `{parents[-1]}` (`{registry['components'][parents[-1]]['path']}`)."
        if parents
        else "A top-level area of the repository."
    )
    provides = ", ".join(component.get("provides") or []) or "nothing yet"
    consumes = ", ".join(component.get("consumes") or []) or "nothing yet"
    return f"""{BANNER}

# {cid}

{component['summary']}

{parent_line}

## Why it exists

{bullets(component.get('owns'))}

## What it is not

{bullets(component.get('not_owns'))}

## From the outside

Exposes: {provides}.
Consumes: {consumes}.

## Working on it

Start with `CONTEXT.md`; it lists exactly what to read. `AGENTS.md` holds the working rules,
`STATUS.md` the current state, `TASKS.md` the work queue.
"""


def render_status(cid: str, component: dict, registry: dict) -> str:
    narrative = {
        "planned": (
            "Nothing implemented. The component exists so that its boundary, ownership and "
            "interfaces are settled before code is written."
        ),
        "architecture-only": (
            "Architecture and interfaces are documented; no implementation yet."
        ),
        "active": "Implementation in progress.",
    }[component["status"]]
    blockers = "\n".join(
        f"- {adr} is still `Proposed`" for adr in component.get("adrs") or []
    )
    questions = component.get("open_questions") or []
    questions_section = (
        "\n## Open questions\n\n" + bullets(questions) + "\n" if questions else ""
    )
    return f"""{BANNER}

# Status — `{cid}`

Last reviewed: 2026-09-12
State: `{component['status']}`

## Summary

{narrative}

## Working

- nothing yet

## Partial

- nothing yet

## Broken

- nothing yet

## Blocking

{blockers or '- nothing beyond the repository-wide blockers in /STATUS.md'}
{questions_section}
## Next

See `TASKS.md`. Update this file before you finish a work session, not afterwards.
"""


def render_tasks(cid: str, component: dict, registry: dict) -> str:
    prefix = component["tasks_prefix"]
    blocked = "\n".join(
        f"- [ ] work that depends on {adr}, which is still `Proposed`"
        for adr in component.get("adrs") or []
    )
    first = component.get("first_tasks") or []
    if first:
        next_items = "\n".join(f"- [ ] `{prefix}-{i:03d}` {t}" for i, t in enumerate(first, 1))
    else:
        next_items = (
            f"- [ ] `{prefix}-001` Define this component's first implementation slice: what\n"
            "      exists at the end, how it is tested, and which contract it satisfies.\n"
            "      Write it as a task file in `/.tasks/` before starting."
        )
    return f"""{BANNER}

# Tasks — `{cid}`

Task ids use the prefix `{prefix}` (`{prefix}-001`, `{prefix}-002`, ...). A task that needs
more than one line gets its own file in `/.tasks/`.

## Active

- [ ] none

## Next

{next_items}

## Later

- [ ] none recorded

## Blocked

{blocked or '- none'}
"""


def render_component_yaml(cid: str, component: dict) -> str:
    data = {"component": cid}
    data.update({k: v for k, v in component.items() if k != "docs"})
    return (
        "# Generated from /components.yaml by tools/scaffold_component.py. Do not edit.\n"
        + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100)
    )


RENDERERS = {
    "AGENTS.md": render_agents,
    "CONTEXT.md": render_context,
    "README.md": render_readme,
    "STATUS.md": render_status,
    "TASKS.md": render_tasks,
}


def process(cid: str, registry: dict, check: bool) -> list:
    component = registry["components"][cid]
    directory = ROOT / component["path"]
    directory.mkdir(parents=True, exist_ok=True)
    stale = []

    targets = {"component.yaml": render_component_yaml(cid, component)}
    if component.get("docs") == "generated":
        for name, renderer in RENDERERS.items():
            targets[name] = renderer(cid, component, registry)

    for name, content in targets.items():
        path = directory / name
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == content:
            continue
        if check:
            stale.append(str(path.relative_to(ROOT)).replace("\\", "/"))
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
    return stale


def render_index(registry: dict) -> str:
    rows = []
    for cid, component in registry["components"].items():
        rows.append(
            f"| `{cid}` | [`{component['path']}`]({relative_link(component['path'])}) | "
            f"{component['summary']} | {component['edition']} | {component['status']} | "
            f"[context]({relative_link(component['path'])}/CONTEXT.md) |"
        )
    table = "\n".join(rows)
    return f"""<!-- Generated from /components.yaml by tools/scaffold_component.py. Do not edit by hand. -->

# Component Index

Every registered component, its directory, and its context entry point. This is a
navigational index, not documentation: read a component's `CONTEXT.md` to work on it.

`./dev components` prints the same list; `./dev context <id>` prints the reading list for one
component; `./dev context <id> --bundle` writes it to a single file.

| Component | Path | Purpose | Edition | Status | Entry |
|---|---|---|---|---|---|
{table}

## Editions

```text
core    shared by both editions (ADR-0006)
user    OpenctlOS User only; never a dependency of core or server
server  OpenctlOS Server only
infra   development and delivery infrastructure, not shipped
```

## Status vocabulary

```text
planned             boundary and ownership decided, nothing implemented
architecture-only   interfaces and design documented, nothing implemented
active              implementation in progress
```

`./dev doctor` fails if this file is out of date with the registry.
"""


def relative_link(path: str) -> str:
    return "../" + path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("components", nargs="*", help="component ids; default: all")
    parser.add_argument(
        "--check", action="store_true", help="report staleness, write nothing"
    )
    args = parser.parse_args()

    registry = load_registry()
    ids = args.components or list(registry["components"])
    unknown = [cid for cid in ids if cid not in registry["components"]]
    if unknown:
        print("unknown component id(s): " + ", ".join(unknown), file=sys.stderr)
        return 2

    stale = []
    for cid in ids:
        stale += process(cid, registry, args.check)

    if not args.components:
        index_path = ROOT / "docs" / "COMPONENTS.md"
        index = render_index(registry)
        current = index_path.read_text(encoding="utf-8") if index_path.exists() else None
        if current != index:
            if args.check:
                stale.append("docs/COMPONENTS.md")
            else:
                index_path.write_text(index, encoding="utf-8", newline="\n")

    if args.check:
        if stale:
            print("generated documents are out of date:")
            for path in stale:
                print(f"  {path}")
            print("run: python tools/scaffold_component.py")
            return 1
        print(f"generated documents up to date ({len(ids)} components)")
        return 0

    print(f"scaffolded {len(ids)} components")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
