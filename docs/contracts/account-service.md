# Contract — Account Service

Status: Draft
Last reviewed: 2026-09-12

## Purpose

Optional Openctl Account: device identity, sign-in, profile, settings sync metadata,
entitlements and device revocation. Everything here is optional at runtime; the OS is fully
functional without it.

## Provider

`services.account.backend`

## Consumers

`apps.account`, `apps.settings`, `installer` (setup sign-in step), `core.cli`
(`octl account ...`), `services.store.client` (entitlements),
`services.cloud-drive.client` (authorisation).

## Transport

HTTPS, JSON, REST, with OAuth 2.0 device and authorisation-code flows plus WebAuthn passkeys.
OpenAPI document: `services/account/contracts/openapi.yaml`.

## API / schema

```text
POST /v1/auth/device            start a device-code flow (headless and installer)
POST /v1/auth/token             exchange or refresh tokens
POST /v1/auth/passkey/begin     WebAuthn registration or assertion start
POST /v1/auth/passkey/finish
GET  /v1/profile                display name, avatar, locale
GET  /v1/devices                devices bound to the account
POST /v1/devices/{id}/revoke    revoke a device
GET  /v1/entitlements           application licences and subscriptions
GET  /v1/sync/manifest          settings-sync object manifest (metadata only)
POST /v1/sync/objects           upload encrypted settings objects
GET  /v1/sync/objects/{id}      download an encrypted settings object
DELETE /v1/account/data         start account data deletion
```

## Inputs

Authentication material (passkey assertions, or password plus second factor), device
attestation metadata, and encrypted sync payloads.

## Outputs

Tokens, profile data, device lists, entitlements, and encrypted sync objects.

## Errors

```text
400 invalid-request    401 unauthenticated    403 forbidden
409 conflict           410 revoked            429 rate-limited    503 unavailable
```

`410 revoked` is a first-class case: the device must fall back to local operation and tell the
user, never lock the user out of their own machine.

## Versioning

Path-prefixed (`/v1`). Additive within a version.

## Security model

- Passkeys are the preferred credential; password sign-in requires a second factor.
- Access tokens are short-lived; refresh tokens are bound to the device and are revocable.
- Tokens are stored in the credential store (`core.security`), never in plain files.
- Settings sync is end-to-end encrypted with a key derived on the device; the backend stores
  ciphertext and metadata only, and the contract exposes no plaintext field.
- Device revocation invalidates refresh tokens server-side and takes effect on the device at
  its next request, with local operation continuing.
- The service never receives local account passwords or disk-encryption keys.

## Compatibility guarantees

- Sign-in is never required to install, boot, update, or recover the OS.
- Every consumer must work when the service is unreachable, using cached state and saying so.
- Deleting the account leaves the device working with a local account.

## Tests

`/tests/integration/contracts/account-service/` — including revoked-device and
service-unreachable paths, which are behaviour requirements rather than edge cases.
