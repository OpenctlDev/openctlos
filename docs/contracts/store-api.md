# Contract — Store API

Status: Draft
Last reviewed: 2026-09-12
Governing decision: ADR-0003

## Purpose

The network interface between devices and the Openctl Store: discovery, metadata, download
locations and publisher verification data. It is the boundary that lets the Store UI, the
Store client and the backend be developed independently.

## Provider

`services.store.backend`

## Consumers

`services.store.client` (on-device), `apps.store` (UI, through the client),
`core.cli` (`octl package ...`).

## Transport

HTTPS, JSON, REST. OpenAPI document: `services/store/contracts/openapi.yaml` — the schema is
authoritative, this file explains it.

## API / schema

```text
GET  /v1/index                      signed repository index (etag, digest)
GET  /v1/apps?query=&category=&page=  search and browse
GET  /v1/apps/{appId}               full metadata for one application
GET  /v1/apps/{appId}/versions      version history with digests and signatures
GET  /v1/apps/{appId}/assets        icons, screenshots, descriptions per locale
POST /v1/apps/{appId}/install-token optional; returns a short-lived token for paid or
                                    licensed applications
GET  /v1/runtimes                   runtimes and their support windows
GET  /v1/health                     service health for monitoring
```

Application record (abridged):

```text
appId           reverse-DNS identifier
name, summary, description   localised
publisher       id, displayName, verified
versions[]      version, digest, size, runtime, signature, publishedAt
permissions[]   declared sandbox permissions, each with a reason string
license         SPDX identifier
contentRating   optional
```

## Inputs

Search terms, locale, architecture, runtime versions the device supports, and the device's
channel. The device never sends an account identifier for anonymous browsing.

## Outputs

Metadata, download locations, digests and signatures. The backend never returns an artifact
that the client is expected to trust without verification.

## Errors

Standard HTTP status codes plus a JSON problem document:

```text
400 invalid-request     404 not-found          409 conflict
403 not-entitled        429 rate-limited       503 unavailable
```

## Versioning

Path-prefixed (`/v1`). Additive fields are allowed within a version; clients must ignore
unknown fields. Removing a field or changing its meaning requires `/v2` and an ADR.

## Security model

- The index is signed by the repository key; the client verifies the index before trusting any
  metadata in it (`docs/PACKAGING.md` section 4).
- Every artifact carries a publisher signature and a digest; the client verifies both before
  installation. TLS is transport security only and is never treated as authenticity.
- Downgrade protection: the client rejects an index older than the one it already trusts.
- Anonymous browsing and installation of free applications must work without an Openctl
  Account.
- Declared permissions in the metadata must match the artifact's manifest; a mismatch is a
  verification failure, not a warning.

## Compatibility guarantees

- `appId` is permanent; an application that changes identity is a new application.
- A published version's digest never changes. Withdrawing a version removes it from the index,
  and clients that hold it are told through the version history.
- The client can always operate read-only against a cached index while offline.

## Tests

`/tests/integration/contracts/store-api/` — provider tests against the backend, consumer tests
against the client, including a tampered-index case that must fail closed.
