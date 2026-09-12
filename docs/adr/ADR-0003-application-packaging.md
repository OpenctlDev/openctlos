# ADR-0003 — Application packaging

Status: **Proposed**
Date: 2026-09-12
Deciders: OpenctlOS architecture
Supersedes: none

---

## Context

ADR-0001 makes the system image immutable and digest-addressed, so "install a package into
the running system" is no longer the delivery mechanism for end-user software. We still need
a way for users to install applications, for us to ship system applications, and for server
operators to run workloads — three different problems that are often conflated.

Constraints: applications must be sandboxed by default (`docs/SECURITY.md`), installation
must not require a reboot, an application must never be able to break the boot path, and
delivery must be signed end to end.

## Decision

Three delivery mechanisms, with strict boundaries:

1. **System applications ship inside the image.** Settings, Files, Terminal, Store client,
   Updater, System Monitor, Disk Utility, Account and Screenshot must work before any
   repository is reachable, so they are image content, not Store content.
2. **End-user applications are sandboxed application bundles**, installed per user without a
   reboot, from a signed Openctl repository. Flatpak is the reference implementation: it is
   the established sandboxed desktop format, its portal model matches our security design,
   and it does not require system mutation.
3. **Server workloads are OCI containers**, managed as system units. Server does not use
   desktop application bundles.

Additionally:

- Hardware enablement and anything that must genuinely be part of the OS is **image layering**
  (ADR-0001), not an application.
- We operate our own repository and signing (`services/store/repository`,
  `packaging/signing`). Whether we additionally federate with an existing public repository
  is an open question below, and does not change the trust rules.
- No AppImage as a primary channel, no vendor snap store, no shell-pipe install instructions
  in our documentation.

## Alternatives

| Option | Sandboxing | Fits immutable base | System risk | Verdict |
|---|---|---|---|---|
| **Bundles (Flatpak) + containers + image layering** (chosen) | Strong, portal-based | Yes | None to boot path | Chosen |
| Traditional packages installed into the running system | None | No, contradicts ADR-0001 | High | Rejected |
| Snap | Strong | Yes | Low | Rejected: ecosystem and store control do not fit an independent product |
| AppImage | Weak or none by default | Yes | Low | Rejected as a primary channel: no sandbox, no update story, no revocation |
| A custom Openctl format | Whatever we build | Yes | Low | Rejected: an ADR would have to state what existing formats cannot do; nothing does |

## Advantages

- A broken or malicious application cannot damage the system image.
- Installation and removal are instant, per user, and reboot-free.
- One security model: sandbox plus portals, documented once and applied everywhere.
- Applications are independent of the OS release cadence, which is what users expect.
- An existing runtime ecosystem means we are not the only possible source of applications.

## Disadvantages

- Bundle runtimes cost disk space and download size; runtime lifetime policy becomes our
  problem.
- Some Linux software assumes system installation and needs packaging work or exceptions.
- Two delivery mechanisms on the User edition (image content and bundles) must be explained
  clearly, or users will not know where their software came from.
- Operating our own repository means operating signing, indexing, moderation and takedown.

## Consequences

- `services/store/*` implements the client, backend, repository and the store API contract.
- `apps/store` is a UI over the store API; it contains no packaging or verification logic.
- `packaging/apps` holds bundle manifests for applications we publish ourselves.
- `packaging/signing` holds signing policy and tooling, never keys.
- `desktop/portals` is a required component, not an optional nicety: it is the only sanctioned
  escape from the sandbox.
- Server images contain no bundle runtime unless a role explicitly requires it.

## Open questions

- Whether to federate with an existing public application repository, and under what curation
  and trust policy.
- Runtime and SDK support window, and when an old runtime is removed from devices.
- Whether we offer a build service for third-party publishers or accept signed bundles only.

## Migration

None. If federation is later adopted, it is an additive change to the repository index and
the store API contract, with its own ADR.

## Related Components

`services.store`, `services.store.backend`, `services.store.repository`, `apps.store`,
`packaging`, `desktop.portals`, `core.update`
