# services.store.backend

The service behind the Openctl Store: it serves the catalogue, search, application metadata
and entitlements over an HTTP API.

## What it is not

It is not the Store. The Store is four separable parts (ADR-0003):

```text
apps/store                   the user interface
services/store/client        on-device verification and installation
services/store/backend       this component: the API
services/store/repository    index generation and artifact hosting
```

The backend never installs anything, never signs anything, and is never a trust anchor: the
device verifies the signed index and every artifact itself.

## Interface

`/docs/contracts/store-api.md`, schema in `services/store/contracts/openapi.yaml`.

```text
GET  /v1/index          signed repository index
GET  /v1/apps           search and browse
GET  /v1/apps/{appId}   metadata, versions, permissions
GET  /v1/runtimes       runtimes and support windows
POST /v1/apps/{appId}/install-token   licensed applications only
```

## Working on it

`CONTEXT.md` lists everything you need. You should never have to read the UI or the desktop
to change this service.
