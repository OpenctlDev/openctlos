# OpenctlOS Security Architecture

Last reviewed: 2026-09-12
Status: design baseline. Items marked **open** are unresolved and block the milestones noted.

---

## 1. Threat model (working)

In scope:

- An attacker with physical access to a powered-off device (disk theft).
- A network attacker able to intercept or replace update and package traffic.
- A malicious or compromised third-party application installed by the user.
- A compromised build or repository host attempting to publish a forged artifact.

Out of scope for 1.0:

- A sustained attacker with physical access to a running, unlocked device.
- Hardware supply-chain implants.
- Side-channel attacks against the CPU.

## 2. Boot chain

```text
UEFI Secure Boot → shim → bootloader → signed kernel + initramfs → verified root image
```

- Secure Boot must work with the distribution's shim on x86_64; ARM64 uses the platform's
  verified-boot path, documented per target in `docs/ARM.md`.
- The kernel command line, initramfs and root image digest are measured into the TPM where a
  TPM 2.0 is present.
- **Open:** whether OpenctlOS enrols its own signing certificate (requires key custody, see
  section 7) or ships only distribution-signed kernels in early releases. Blocks ADR-0001
  acceptance for the Secure Boot criterion.

## 3. Disk encryption

- LUKS2 full-disk encryption is offered in the installer and is the default for the User
  edition.
- Where a TPM 2.0 exists, the key is sealed to a PCR policy so the machine unlocks without a
  passphrase and refuses to unlock after boot-chain tampering. A recovery passphrase is
  always generated and must be shown to the user once.
- Server edition: encryption optional, with a documented network-unlock path for headless
  machines.

## 4. System integrity and updates

- Images are content-addressed; a device records the digest it is running (`octl system info`).
- Every update artifact is signed. `core/update` verifies the signature and digest **before**
  the new deployment becomes bootable. An unverified artifact is never staged.
- Rollback is always available to the previous known-good deployment, and happens
  automatically when the post-boot health check fails (see `docs/UPDATES.md`).
- The update transport is TLS, but transport security is not trusted for authenticity;
  artifact signatures are.

## 5. Application sandboxing

- Third-party applications are sandboxed by default, with no implicit access to the home
  directory, devices, network configuration, or other applications.
- Capability requests are declared by the application and surfaced to the user in the Store
  and in Settings; they are revocable at any time.
- All privileged interaction between a sandboxed application and the system goes through
  portals (`desktop/portals`), never through a private socket.
- A mandatory access control policy (SELinux or AppArmor, decided with ADR-0001) confines
  system services. Seccomp filters apply to network-facing daemons.
- Wayland provides display isolation: no global input capture, screen capture, or clipboard
  scraping without an explicit portal grant.

## 6. Credentials and accounts

- Local accounts are the default; Openctl Account is optional at every step.
- Secrets are stored in a keyring backed by the TPM where available, never in plaintext files.
- Passkeys are the preferred Openctl Account authentication method; password fallback must
  support a second factor.
- Device revocation invalidates refresh tokens server-side; the device must degrade to local
  operation rather than lock the user out of their own machine.

## 7. Signing key custody

- Production signing keys **must not** exist in this repository or on a developer machine.
- Development builds use clearly-labelled development keys with a short validity, and images
  built with them must self-identify as untrusted in `octl system info`.
- **Open:** production key custody (HSM, cloud KMS, or offline root with short-lived
  intermediates). Blocks Developer Preview.

## 8. Secrets hygiene in this repository

- Never commit passwords, API keys, private keys, tokens or cloud credentials.
- Local development secrets live in `.env`, which is git-ignored; required variable names are
  documented in `.env.example`.
- Infrastructure documentation records hostnames, VM ids and purposes — never credentials.
- If a secret is committed, rotate it first, then remove it from history, then record the
  incident in this file's section 10.

## 9. Vulnerability handling (from Developer Preview onward)

- A documented report address, an acknowledgement target of 72 hours, and a coordinated
  disclosure window.
- Security fixes ship through the normal signed update path, on an accelerated channel.
- Every shipped fix is recorded in `CHANGELOG.md` with its severity.

## 10. Incident log

None recorded.

---

## Related

- Update and rollback: `docs/UPDATES.md`
- Recovery environment: `docs/RECOVERY.md`
- Packaging and repository trust: `docs/PACKAGING.md`
- Contracts with security-relevant surfaces: `docs/contracts/update-service.md`,
  `docs/contracts/store-api.md`, `docs/contracts/account-service.md`
