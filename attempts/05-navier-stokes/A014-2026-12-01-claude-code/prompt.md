# Prompt — record of the standard prompt used

This file preserves the ID and input variables of the standard prompt
used in this attempt, plus a copy of the exact prompt sent to the
model. The prompt library lives at
[`../../prompts/_INDEX.md`](../../prompts/_INDEX.md).

---

## Standard prompt used

- Prompt ID: `P01-multi-perspective` (entry, charter §4.1), then
  `P07-adversarial-review`
- Variant: `minor (reason: P07's target is an external artifact — OpenAI's
  forced-blowup claim and its Lean challenge statement — not a PC-###
  candidate; the candidate_id slot is filled by the artifact name, and the
  attack kinds are used unchanged)`
- Input variables:
  - P01 `${HYPOTHESIS}`: "OpenAI's Theorem 1.1 (Finite Time Blowup for
    Navier–Stokes, 2026-09-08) and its Lean challenge statement are a
    faithful rendering of Fefferman's official alternatives (C)/(D), and
    the stated blowup scalings are consistent with known necessary
    conditions for a 3D NSE singularity."
  - P01 `${PANEL_DOMAINS}`: `pde-analysis`, `formal-methods`,
    `fluid-physics`, `harmonic-analysis`, `numerical-analysis`
  - P07 `candidate_id`: `external:openai-ns-2026` (paper + Lean
    `ComparatorChallenges/NavierStokes.lean`)
  - P07 `attack_kinds`: `circular_reasoning_check`,
    `quantifier_alternation_check`, `boundary_case`, `domain_swap`,
    `chain_lethal_lemma_failure`, `weaken_assumption`

## Prerequisite-reading files

- `docs/external-claims/ns-openai-2026.md` (analysis of the claim).
- `docs/problems/05-navier-stokes/statement.md` (official text and the
  2026-12-01 label erratum).
- `docs/problems/05-navier-stokes/verification-bar.md` §3.2 (bar for
  blowup-direction work).
- External: OpenAI NS paper §1–§3; `openai/NavierStokesAndEuler`
  `README.md`, `ComparatorChallenges/README.md`,
  `ComparatorChallenges/NavierStokes.json`,
  `ComparatorChallenges/NavierStokes.lean`; Formal Conjectures
  `FormalConjectures/Millenium/NavierStokes.lean` @ `8bf45ed`.

## Final prompt copy

```text
Maintainer decision (2026-12-01): keep direction (α), add an audit track on
the OpenAI (C)/(D) claim, and open a parallel (β) track. This is the audit.

P01 entry: five-domain panel on the hypothesis above; promote only if the
panel finds a checkable audit target that does not require trusting the
claimants.

P07 (external target): run the six attack kinds against (1) the Lean
challenge statement as a rendering of Fefferman (C)/(D), and (2) the
paper's Section 2.1 scalings as a candidate singularity. For each attack:
scenario, breakage, survival argument, verdict. Deliver two artifacts:
  - artifacts/statement_diff.py: normalized diff of the challenge file
    against its declared third-party upstream; exit 0 iff identical.
  - artifacts/scaling_audit.py: exact check of every stated scaling and of
    the standard necessary conditions for a singularity; exit 0 iff all pass.
Do not run or trust the claimants' proof. Do not claim L3.
```
