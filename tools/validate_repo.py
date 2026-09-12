#!/usr/bin/env python3
"""Validate the OpenctlOS repository invariants.

Run as `./dev doctor`. CI runs the same checks, so a green doctor means green documentation
in CI. Checks:

  1. registry entries are complete and task prefixes are unique
  2. every component path exists and carries its context documents
  3. dependencies resolve to registered components
  4. referenced contracts and ADRs exist
  5. no core/server/infra component depends on a user component (ADR-0006)
  6. every contract has exactly one provider
  7. generated documents are up to date with the registry
  8. task files referenced from TASKS.md exist, and ids match their filenames
  9. STATUS.md files carry a `Last reviewed:` line
 10. .env is ignored and not tracked
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FIELDS = (
    "path", "edition", "status", "stability", "summary",
    "owns", "not_owns", "dependencies", "adrs", "tasks_prefix", "docs",
)
REQUIRED_DOCS = ("AGENTS.md", "CONTEXT.md", "README.md", "STATUS.md", "TASKS.md", "component.yaml")
EDITIONS = {"core", "user", "server", "infra"}
STATUSES = {"planned", "architecture-only", "active"}
STABILITIES = {"experimental", "provisional", "stable"}
MULTI_PROVIDER_OK = {"cloud-drive", "store-api"}

errors = []
warnings = []


def error(message):
    errors.append(message)


def warn(message):
    warnings.append(message)


def check_registry(components):
    prefixes = {}
    for cid, component in components.items():
        for field in REQUIRED_FIELDS:
            if field not in component:
                error(f"{cid}: missing registry field '{field}'")
        if component.get("edition") not in EDITIONS:
            error(f"{cid}: edition '{component.get('edition')}' is not valid")
        if component.get("status") not in STATUSES:
            error(f"{cid}: status '{component.get('status')}' is not valid")
        if component.get("stability") not in STABILITIES:
            error(f"{cid}: stability '{component.get('stability')}' is not valid")
        if component.get("docs") not in {"generated", "handwritten"}:
            error(f"{cid}: docs must be 'generated' or 'handwritten'")
        prefix = component.get("tasks_prefix")
        if prefix in prefixes:
            error(f"{cid}: task prefix '{prefix}' already used by {prefixes[prefix]}")
        prefixes[prefix] = cid


def check_paths_and_docs(components):
    for cid, component in components.items():
        directory = ROOT / component["path"]
        if not directory.is_dir():
            error(f"{cid}: path '{component['path']}' does not exist")
            continue
        for name in REQUIRED_DOCS:
            if not (directory / name).exists():
                error(f"{cid}: missing {component['path']}/{name}")
        status = directory / "STATUS.md"
        if status.exists() and "Last reviewed:" not in status.read_text(encoding="utf-8"):
            error(f"{cid}: {component['path']}/STATUS.md has no 'Last reviewed:' line")


def check_dependencies(components):
    for cid, component in components.items():
        for dependency in component.get("dependencies") or []:
            if dependency not in components:
                error(f"{cid}: dependency '{dependency}' is not a registered component")
                continue
            if component["edition"] in {"core", "server", "infra"}:
                if components[dependency]["edition"] == "user":
                    error(
                        f"{cid} ({component['edition']}) depends on user component "
                        f"'{dependency}' - forbidden by ADR-0006"
                    )


def check_contracts(components):
    available = {p.stem for p in (ROOT / "docs/contracts").glob("*.md") if p.stem != "README"}
    providers = {}
    for cid, component in components.items():
        for name in component.get("consumes") or []:
            if name not in available:
                error(f"{cid}: consumes unknown contract '{name}'")
        for name in component.get("provides") or []:
            if name in available:
                providers.setdefault(name, []).append(cid)
    for name in sorted(available):
        owners = providers.get(name, [])
        if not owners:
            warn(f"contract '{name}' has no provider in the registry")
        elif len(owners) > 1 and name not in MULTI_PROVIDER_OK:
            error(f"contract '{name}' has more than one provider: {', '.join(owners)}")


def check_adrs(components):
    known = set()
    for path in (ROOT / "docs/adr").glob("ADR-*.md"):
        parts = path.name.split("-")
        known.add(parts[0] + "-" + parts[1])
    for cid, component in components.items():
        for adr in component.get("adrs") or []:
            if adr not in known:
                error(f"{cid}: references unknown {adr}")


def check_generated_docs():
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "scaffold_component.py"), "--check"],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    if result.returncode != 0:
        for line in result.stdout.strip().splitlines():
            error(f"generated docs: {line.strip()}")


def check_tasks(components):
    prefixes = {c["tasks_prefix"] for c in components.values()}
    task_dir = ROOT / ".tasks"
    for path in task_dir.glob("*.md"):
        if path.name == "README.md":
            continue
        task_id = path.stem
        if not re.fullmatch(r"[A-Z][A-Z-]*-\d{3}", task_id):
            error(f".tasks/{path.name}: filename is not <PREFIX>-<NNN>.md")
            continue
        prefix = task_id.rsplit("-", 1)[0]
        if prefix not in prefixes:
            error(f".tasks/{path.name}: prefix '{prefix}' is not a registered task prefix")
        text = path.read_text(encoding="utf-8")
        if not text.startswith(f"# {task_id} "):
            error(f".tasks/{path.name}: first heading must start with '# {task_id}'")
        for section in ("## Goal", "## Acceptance criteria", "## Handoff"):
            if section not in text:
                error(f".tasks/{path.name}: missing section '{section}'")

    referenced = set()
    for tasks_file in ROOT.glob("**/TASKS.md"):
        if ".git" in tasks_file.parts:
            continue
        text = tasks_file.read_text(encoding="utf-8")
        for match in re.finditer(r"/\.tasks/([A-Z][A-Z-]*-\d{3})\.md", text):
            referenced.add(match.group(1))
    for task_id in sorted(referenced):
        if not (task_dir / f"{task_id}.md").exists():
            error(f"a TASKS.md references /.tasks/{task_id}.md, which does not exist")


def check_secrets():
    gitignore = ROOT / ".gitignore"
    if not gitignore.exists() or ".env" not in gitignore.read_text(encoding="utf-8"):
        error(".gitignore must ignore .env")
    result = subprocess.run(
        ["git", "ls-files", "--error-unmatch", ".env"],
        capture_output=True, text=True, cwd=str(ROOT),
    )
    if result.returncode == 0:
        error(".env is tracked by git - remove it from the index and rotate the credentials")


def main():
    registry = yaml.safe_load((ROOT / "components.yaml").read_text(encoding="utf-8"))
    components = registry["components"]

    check_registry(components)
    check_paths_and_docs(components)
    check_dependencies(components)
    check_contracts(components)
    check_adrs(components)
    check_generated_docs()
    check_tasks(components)
    check_secrets()

    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error:   {message}")

    print()
    print(f"{len(components)} components checked, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
