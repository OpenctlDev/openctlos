# CORE-001 — Core image boots and identifies itself

Status:        Not started
Component:     core
Context:       core/CONTEXT.md
Owner:         unassigned
Dependencies:  BUILD-001, PROX-001

## Goal

The image produced by `BUILD-001` boots unattended in the lab and can say what it is:
edition, version, architecture and image digest.

## Context

This is the second half of ADR-0001's decision gate. Until an image boots, every downstream
decision — update model, packaging, desktop — rests on an unverified assumption.

Scope discipline matters here: the temptation is to fix everything the first boot reveals.
Do not. Record what is missing as new tasks; this task ends when the machine boots and
identifies itself.

## Relevant files

```text
core/base/            identity: os-release, hostname, locale, time
core/boot/            boot entries and boot branding
core/cli/             octl system info (minimal version)
infrastructure/proxmox/VMS.md    the test VM used
core/STATUS.md        what booted, what did not
```

## Allowed scope

`core/base`, `core/boot`, `core/cli`, and the test VM definition in
`infrastructure/proxmox/`. Not the desktop, not the installer, not the Store.

## Interfaces

First, minimal use of the identity fields that `docs/contracts/system-status.md` defines in
its `Identity` section: edition, version, imageDigest, architecture, hostname. Keep the field
names identical to the contract so that the aggregator can adopt them later without churn.

## Implementation notes

- Boot unattended: no interactive prompt, no manual step, no console babysitting.
- Openctl identity must be visible at boot: bootloader entry name, `/etc/os-release`, and the
  login banner.
- `octl system info` may be a thin first version, but its output field names are the contract
  field names, and `--json` works from the start.
- Serial console output is valuable in a lab; enable it and document how to read it.

## Acceptance criteria

- [ ] The Core image boots unattended in the lab, to a login prompt, twice in a row.
- [ ] `/etc/os-release` identifies OpenctlOS Core with version and architecture.
- [ ] `octl system info` prints edition, version, architecture and image digest, and the
      digest matches the artifact that was deployed.
- [ ] `octl system info --json` output is stable across two boots of the same image.
- [ ] The test VM is recorded in `infrastructure/proxmox/VMS.md` with its recreation command.
- [ ] `core/STATUS.md` states honestly what works and what does not.

## Tests

- A boot test in `/tests/boot/` that starts a disposable VM from the image and asserts the
  login prompt and the `octl system info` output.

## Risks

- Secure Boot may not work on the first attempt. That is acceptable for this task: record the
  gap in `docs/SECURITY.md` section 2 rather than blocking the boot experiment.
- Console-only debugging in the lab can consume a lot of time; capture serial logs from the
  start.

## Progress

Not started.

## Handoff

Nothing to hand off yet.
