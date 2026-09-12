# Experiments

Time-boxed prototypes that are **not** production paths.

An experiment lives here (or behind a feature flag in its component) when it explores a
question we cannot answer by reasoning alone: whether a compositor meets the frame budget,
whether a base distribution can be made to boot the way we need, whether a sync strategy
survives a bad network.

## Every experiment states

```text
Question      what we do not know
Hypothesis    what we expect, written before the work
Implementation  what was actually built, and what was faked
Metrics       what was measured, on which machine
Results       the numbers, including the disappointing ones
Decision      adopt / reject / archive, and the ADR it feeds
```

## Rules

1. An experiment is finished when it has a decision, not when it works.
2. Adopting one means writing or updating an ADR, then implementing it properly in the owning
   component. Copying experiment code into production is not adoption.
3. Rejecting one means recording why, so nobody repeats it in six months.
4. Archiving one means it stays here, clearly marked, with its result.
5. Nothing in `experiments/` may be imported by a production component.
6. An experiment with no decision after its time box is a defect in our process: give it a
   decision, even if that decision is "not now, because X".

Empty for now.
