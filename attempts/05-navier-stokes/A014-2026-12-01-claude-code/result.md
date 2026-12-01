# Result — Summary

## Conclusion (one line)

OpenAI's Lean statement of the Navier–Stokes breakdown is textually
identical to Google DeepMind's earlier third-party Formal Conjectures
rendering of Fefferman's (C)/(D), and it matches the official text clause
by clause. The paper's blowup scalings pass all 16 exact consistency
checks. The proof itself was **not** checked.

## Outcome Label

- Label: `partial-insight`
- Reason: two independent checks that are not in the public record: a
  provenance and semantic audit of the formal statement, and a
  necessary-condition audit of the singularity scalings. They do not
  verify the claim. They remove two of the main ways it could have been
  wrong without anyone noticing: a mis-stated challenge file, or scalings
  that contradict known theory.

## Key Insights

- **K1 — Provenance.** `ComparatorChallenges/NavierStokes.lean` matches
  `FormalConjectures/Millenium/NavierStokes.lean` @ `8bf45ed` on every
  definition and on both breakdown theorems, after normalizing comments,
  attributes and notation scoping (18 identical declarations; only the
  (A)/(B) existence theorems were dropped). The statement was written by a
  third party before the claim. ([`artifacts/statement_diff.py`](artifacts/statement_diff.py),
  [output](artifacts/statement_diff.out))
- **K2 — Semantics.** Clause by clause, the statement encodes Fefferman's
  (4), (5), (1)–(3), (6), (7) for (C), and (8)–(11) with the Clay pressure
  errata for (D). Junk values are guarded: `MemLp` guards the Bochner
  integral, and the smoothness requirements guard `fderiv`. Nonexistence
  is stated as `¬ ∃ v p`, so the formal proof has to contain the
  uniqueness step.
- **K3 — Scalings.** Every exponent in §2.1 is re-derived exactly, and the
  stated profile meets every standard necessary condition for a 3D NSE
  singularity:
  - Leray rate;
  - divergence of ∫‖u‖²_∞;
  - L³ blowup on the core (τ^{−4h});
  - finite dissipation;
  - a CKN quantity that does not tend to 0.

  The blowup is Type II, with |u|·ℓ_r ~ τ^{−h}.
  ([`artifacts/scaling_audit.py`](artifacts/scaling_audit.py),
  [output](artifacts/scaling_audit.out))
- **K4 — Residual risks.** (a) `∞` under `open ContDiff` must elaborate to
  C^∞ and not ω, because "no analytic solution" would be weaker. (b) The
  inlined `ℝ^n` / `ℝ³` notations were compared as text only. (c) Neither
  the Lean build nor Comparator/nanoda was run here.
- **K5 — Method.** Third-party statement provenance, a normalized diff, a
  clause-by-clause semantic review and an exact necessary-condition check
  form a cheap audit pattern that needs no trust in the claimant. It
  transfers to the RH and YM claims.

## P07 round (external target)

```yaml
attacks:
  - kind: circular_reasoning_check
    scenario: claimants wrote their own challenge statement
    breakage: none — statement is third-party (DeepMind FC @ 8bf45ed) and identical
    verdict: survives
  - kind: quantifier_alternation_check
    scenario: ∀ν ∃(u₀,f) … ¬∃(v,p) vs Fefferman (C)
    breakage: none — same order; ¬∃ forces uniqueness into the proof
    verdict: survives
  - kind: boundary_case
    scenario: t = 0, junk values of fderiv / Bochner integral, meaning of `∞`
    breakage: none found; `∞` notation not elaborated here
    verdict: "needs-patch: elaborate `∞` and confirm C^∞ (K4a)"
  - kind: domain_swap
    scenario: ℝ³ → 𝕋³
    breakage: none — compact support + ν-preserving NSE scaling
    verdict: survives
  - kind: chain_lethal_lemma_failure
    scenario: uniqueness of smooth bounded-energy solutions fails
    breakage: would break the prose deduction; the formal ¬∃ statement absorbs it
    verdict: survives (conditional on the Lean check)
  - kind: weaken_assumption
    scenario: remove the force
    breakage: theorem says nothing — scope, not defect (see A015)
    verdict: survives
round_verdict: pass
suggested_patches:
  - location: K4
    proposal: build openai/NavierStokesAndEuler at a pinned commit, run Comparator + nanoda, #print the `∞` instance
```

## Claims (ledger)

| Claim | Kind | Status | Formalizability | Lean target |
|-------|------|--------|-----------------|-------------|
| A014-K1 | finding | unformalized | not-mathematical | — |
| A014-K2 | finding | unformalized | mathlib-ready | — |
| A014-K3 | proposition | unformalized | needs-infrastructure | — |
| A014-K4 | open-question | unformalized | mathlib-ready | — |
| A014-K5 | methodological | unformalized | not-mathematical | — |

## Follow-ups

- Run the Comparator challenge (`lake exe comparator
  ComparatorChallenges/NavierStokes.json`) at a pinned commit, in an
  environment with Mathlib v4.34.0-rc2, landrun, lean4export and nanoda,
  and close K4.
- Apply the K5 audit pattern to the RH Lean development (top-level
  statement against Mathlib's `RiemannHypothesis`) and to the YM
  `ChallengeSpec.lean`.
- Feed K3's Type II scalings into A015 (the β track).
- Update `docs/external-claims/ns-openai-2026.md` §4.2 item 1: the
  statement-faithfulness gap is now narrowed by this audit.

## References

- `docs/external-claims/ns-openai-2026.md`
- OpenAI, *Finite Time Blowup for Navier–Stokes* (2026).
- `openai/NavierStokesAndEuler`, `ComparatorChallenges/NavierStokes.lean`.
- Google DeepMind, Formal Conjectures, `FormalConjectures/Millenium/NavierStokes.lean` @ 8bf45ed.
- Fefferman, *Existence and smoothness of the Navier–Stokes equation* (Clay, 2000).
- Leray 1934; Caffarelli–Kohn–Nirenberg 1982; Escauriaza–Seregin–Šverák 2003; Seregin 2012.
