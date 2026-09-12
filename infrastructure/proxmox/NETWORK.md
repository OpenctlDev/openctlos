# Lab Networks

Last reviewed: 2026-09-12 (audit `PROX-001`)

## Measured state

| Interface | Type | Address | Ports | Active | Autostart |
|---|---|---|---|---|---|
| `vmbr0` | bridge | `192.168.86.22/24` | `enp0s31f6` | yes | yes |
| `enp0s31f6` | ethernet | — | — | yes (bridge member) | — |
| `wlp5s0` | wireless | — | — | yes | — |
| `enp6s0` | ethernet | — | — | no | — |

There is one bridge. Guests attached to `vmbr0` sit directly on the host's LAN
(`192.168.86.0/24`) and take addresses from whatever serves DHCP there. Management access to
the node from developer machines is over the tailnet; the address is in the git-ignored
`.env`.

## What this means for the lab

- **No isolation today.** A test VM on `vmbr0` can reach the whole LAN and the internet. That
  is convenient and wrong: a system test must not be able to accidentally depend on the
  public internet, and a half-built OS image should not be broadcasting on a home network.
- `enp6s0` is present and unused, which makes a second, isolated bridge cheap to add later.

## Intended design

```text
vmbr0     existing LAN bridge; used only for the build host, which needs to fetch sources
vmbr1     isolated lab bridge, no gateway: disposable test VMs and the lab package repository
```

Rules once `vmbr1` exists:

- Test VMs attach to `vmbr1` only. They reach the lab package repository and update server,
  and nothing else.
- A full update test must be possible entirely inside `vmbr1`: image built, published to the
  lab repository, fetched and verified by a test VM, with no internet access.
- Do not modify `vmbr0` or the interfaces it uses: the existing workload depends on them.
- Any bridge we add is recorded here with its purpose and the script that creates it.
- No credential, key or token in this file.
