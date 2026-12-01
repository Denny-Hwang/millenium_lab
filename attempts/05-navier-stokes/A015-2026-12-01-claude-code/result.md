# Result — Summary

## Conclusion (one line)

The β track reduces internal (B), unforced blowup on ℝ³, to a single
stability statement about OpenAI's forced blowup. The state u(t₀) is
admissible unforced data, and the removed force is relatively of size
τ^{3/2+h} near the singularity. Whether the reduction can work depends on
a falsifiable growth exponent: c* < 3/2 + h.

## Outcome Label

- Label: `partial-insight`
- Reason: this is a new, precise reduction with a quantitative go/no-go
  criterion, a lemma graph with labelled gaps, and a cheap numerical
  falsifier. It is not a candidate: the stability step (G_β_2) is the
  whole difficulty, and its architecture (modulated stability) is
  standard.

## Key Insights

- **K1 — Reduction.** For t₀ < 1 the forced solution's state u(t₀) is C^∞,
  divergence-free and compactly supported, so it is admissible unforced
  data in Fefferman's class (4). The force used before t₀ does not matter.
  Internal (B) therefore follows from `StableFromState`: the unforced flow
  from u(t₀) is not globally smooth. Shape in Lean:
  `Ledger.Statements.NavierStokes.internalB_of_stableFromState`.
- **K2 — Size of what is removed.** f is bounded with all derivatives
  through t = 1, while the core's momentum terms scale like τ^{−3/2−h}. The
  relative size of f is τ^{3/2+h}, and each self-similar derivative gains
  a further τ^{1/2}. Near the singularity the force is a vanishing
  perturbation.
- **K3 — Go/no-go criterion.** Shear rates scale like τ^{−1}, so
  linearized growth over [t₀,1) is a power law τ^{−c*}. The perturbation
  stays relatively small iff c* < 3/2 + h, modulo finitely many modulation
  directions (time, centre, scale, axis). The mechanism amplifies
  perturbations by design (shear and centrifugal amplification of the
  pulses), so c* is the decisive unknown.
- **K4 — No-go audit.** No known theorem excludes the unforced version:
  - axisymmetric no-swirl regularity does not apply, because the core
    has swirl;
  - axisymmetric Type I exclusion (CSTY 2008, KNSS 2009) does not apply,
    because the template is Type II (A014 K3) and the pulses break
    axisymmetry;
  - ESS/Seregin L³ blowup is satisfied (A014 K3);
  - the Tao 2016 averaged-NSE result is a barrier to regularity proofs,
    not to blowup constructions.
- **K5 — The Euler shortcut fails.** OpenAI's unforced Euler blowup does
  not transfer by a vanishing-viscosity argument. The NS template keeps the
  radial Reynolds number O(1), so viscosity stays leading-order. The
  stability route on the NS template is the direct one.
- **K6 — (α) and (β) are exclusive.** `not_cmiA_and_internalB`: at most
  one track can succeed, so running them in parallel is a hedge and not an
  inconsistency.

## Lemma graph

| ID | Statement | Status | Gap |
|----|-----------|--------|-----|
| L_β_1 | u(t₀) is admissible unforced data | done (K1) | — |
| L_β_2 | a self-similar, anisotropic, pulse-adapted norm in which f on [t₀,1) is O(τ₀^{3/2+h−ε}) | open | G_β_1 (major) |
| L_β_3 | linearized growth ≤ τ^{−c*} with c* < 3/2 + h, modulo finitely many modulation directions | open | **G_β_2 (lethal-if-unresolved)** |
| L_β_4 | nonlinear bootstrap with modulation equations; topological argument for unstable directions | open | G_β_3 (major) |
| L_β_5 | template meets all known necessary conditions | cited (A014 K3) | — |

Possible lethal mode of G_β_2: pulse amplification at every scale produces
*infinitely* many unstable directions. In that case finite-codimension
modulation cannot close, and the reduction fails as stated.

## Claims (ledger)

| Claim | Kind | Status | Formalizability | Lean target |
|-------|------|--------|-----------------|-------------|
| A015-K1 | proposition | shape-formalized | needs-infrastructure | `Ledger.Statements.NavierStokes.internalB_of_stableFromState` |
| A015-K2 | finding | unformalized | needs-infrastructure | — |
| A015-K3 | open-question | shape-formalized | needs-infrastructure | `Ledger.Statements.NavierStokes.StableFromState` |
| A015-K4 | finding | unformalized | needs-infrastructure | — |
| A015-K5 | finding | unformalized | needs-infrastructure | — |
| A015-K6 | proposition | proved | needs-infrastructure | `Ledger.Statements.NavierStokes.not_cmiA_and_internalB` |

Note on K6: it is proved for every `Setting`. Its formalizability is
recorded as `needs-infrastructure`, not `shape-only`, because the ledger
does not allow a `shape-only` claim to be `proved`. The statement is about
the abstract solution map, and it becomes a statement about real NSE
solutions once `Setting` is instantiated.

## Follow-ups

- **β numerical falsifier (B-004 as falsifier):** evolve from u(t₀) with
  and without f at moderate ν and estimate c* from below. Needs the
  profile data from OpenAI's construction or a re-implementation of §4.
- **G_β_2 literature pass:** linear stability of swirling, anisotropic
  vortex columns (centrifugal / Rayleigh criteria, Billant–Gallaire) in
  self-similar variables. Is the spectrum of growth exponents bounded?
- Track Buckmaster–Alpöge's announced hypo-dissipative NS blowup. A
  hypo-dissipative unforced result would be an intermediate rung.
- Re-evaluate at the next 05 attempt whether β stays parallel or replaces
  milestone 1 of (α).

## References

- `attempts/05-navier-stokes/A014-2026-12-01-claude-code/` (scalings, K3).
- `bridges/B-004-cfd-pde-rigorous-turbulence-closure.md`.
- OpenAI, *Finite Time Blowup for Navier–Stokes* and *… for the Euler Equation* (2026).
- Chen, Strain, Tsai, Yau (2008); Koch, Nadirashvili, Seregin, Šverák (2009).
- Merle, Raphaël, Rodnianski, Szeftel (2022, Annals); Elgindi, Ghoul, Masmoudi (2021); Chen–Hou (2022–).
- Tao, *Finite time blowup for an averaged three-dimensional Navier–Stokes equation*, JAMS 29 (2016).
