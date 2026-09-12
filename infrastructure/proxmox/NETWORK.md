# Lab Networks

Last reviewed: 2026-09-12

## Current state

Not audited. `PROX-001` records the bridges, VLANs and address ranges that exist on the host
before this project adds anything.

## Intended design

```text
lab-mgmt      management access to lab VMs (SSH from the build host only)
lab-build     build hosts and the lab package repository
lab-test      disposable test VMs; isolated from the rest of the network
```

Principles:

- Test VMs are isolated by default. A test target must not reach anything but the lab
  package repository and update server, so that a test cannot accidentally depend on the
  public internet.
- The lab must be able to run a full update test offline: image built in the lab, published
  to the lab repository, fetched and verified by a lab test VM.
- Address ranges and bridge names are recorded here once measured, so that a second operator
  can extend the lab without guessing.

## Rules

- Do not modify existing bridges used by unrelated workloads.
- Any new bridge or VLAN this project creates is recorded here with its purpose and the
  script that creates it.
- No credential, key or token in this file.
