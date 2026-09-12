# OpenctlOS Testing

Last reviewed: 2026-09-12

---

## 1. Tiers

| Tier | Location | Scope | Runs |
|---|---|---|---|
| Unit | `<component>/tests/` | One component, no I/O beyond fixtures | Every change to that component |
| Integration | `/tests/integration/` | Two or more components across a contract | Every change to either side of the contract |
| System | `/tests/system/` | A booted image, end to end | Nightly and at release gates |
| Boot | `/tests/boot/` | Firmware to login, both editions, both architectures | Nightly and at release gates |
| Desktop | `/tests/desktop/` | Session startup, shell surfaces, input, frame timing | Nightly, and on desktop changes |
| Hardware | `/tests/hardware/` | Reference hardware matrix | Before a milestone |

## 2. Rules

- A behaviour change ships with a test, or with a written reason in the task file why it
  cannot be tested yet.
- Tests belong to the component they validate. A test that needs another component's
  internals is testing the wrong thing; test through the contract.
- Contract tests are authoritative: if a provider and a consumer disagree, the contract test
  decides which one is wrong.
- Tests must be deterministic. A flaky test is a defect with a task ID, not a retry loop.
- No test may require a machine that is not reproducible from `infrastructure/`.

## 3. Contract tests

Each contract in `docs/contracts/` has an executable counterpart where practical:

```text
/tests/integration/contracts/<contract-name>/
├── provider/     asserts the implementation satisfies the contract
└── consumer/     asserts a consumer's expectations are in the contract
```

Changing a contract means updating both sides in the same change, or shipping a versioned
interface (see the versioning section of each contract).

## 4. System and boot tests

System tests run against a real image in the Proxmox test lab:

```text
build image → boot disposable VM → run checks → collect logs → destroy VM
```

Baseline checks: the system boots unattended, reaches the expected target, brings up
networking, creates the expected users, exposes `octl system info` with the right digest,
survives a reboot, and rolls back a deliberately broken update.

Test VMs are disposable and are recreated from definitions. A test that only passes on a
long-lived pet VM is not a test.

## 5. Desktop tests

- Session starts and the shell surfaces appear on every configured output.
- Input routing: keyboard focus, pointer, touch where applicable.
- Frame timing captured at each adaptive quality level and recorded in `desktop/STATUS.md`.
- Accessibility: keyboard reachability, focus ring visibility, screen-reader semantics,
  reduced-motion and reduced-transparency paths.
- Both themes rendered and compared against reference images, with a tolerance that survives
  driver differences.

## 6. Performance gates

| Gate | Target |
|---|---|
| Shell frame time at `Balanced` on the low-end reference target | Under 16 ms at the 95th percentile |
| First boot to usable desktop | Under 60 s on the mainstream reference target |
| Server edition idle memory | Under 400 MB with SSH and the update service running |
| Update apply time excluding download | Under 90 s |

Targets are provisional until measured on the reference hardware matrix; when a target
changes, update this table and say why in the commit.

## 7. Release gates

A release candidate must pass, on both architectures and both editions: unit, integration,
system, boot and desktop tiers; the performance gates; a clean `./dev doctor`; and a manual
recovery exercise (rollback, restore, reset) recorded in the release notes.

## 8. Commands

```bash
./dev test <component>      # that component's tests
./dev test --changed        # everything affected by the working tree
./dev test integration      # cross-component tier
./dev test system           # requires the test lab
./dev doctor                # documentation and registry invariants
```

---

## Related

- `docs/BUILDING.md` — how the images under test are produced
- `infrastructure/test-lab/` — the machines tests run on
- `tests/` — the cross-component suites
