# Transcript — full AI conversation (frozen after merge)

> ⚠️ This file is **immutable** after the PR is merged — no edits, no
> deletions, not even typo or line-break fixes. Corrections are
> recorded in this folder's `result.md`.

---

## Meta

- Attempt ID: A015
- Model: claude-code (Claude Code on the Web; model identifier withheld
  under the session's attribution policy)
- Start: 2026-12-01
- End: 2026-12-01
- Environment: Claude Code on the Web, branch
  `ggoboogi_claude/focused-shannon-cfr9yw`, same session as A014.
- Note on form: this environment cannot export the raw chat. The body
  below is the agent's own session record of the steps and the reasoning
  at each step, written in session order.

---

## Body

```text
[Session task framing]
User decision (2026-12-01, chat): run (β) "in parallel" with (α) and the
A014 audit. Pivot 2 of the 05 plan already named (β) blowup via B-004/T3
as a fallback; this opens it now as a parallel track, not a pivot.

[Reading — OpenAI NS paper §2–§3]
- Force = residual of a constructed flow: "For any incompressible flow u
  and pressure p, we can always define the external force f to be the
  residual ... The challenge is to choose a flow that blows up while this
  residual remains smooth."
- Mechanism: self-similar slender vortex core + exterior; the singular part
  of the annular residual is cancelled by the averaged quadratic flux of
  two pulse families (positive cone representation T = c1 v1 + c2 v2,
  Prop. 7.5); corrections to every order in q^{2h}; remainders flat as q↓0.
- Pulses are amplified by the core's shear; the paper cites centrifugal
  criteria (Leibovich–Stewartson, Billant–Gallaire).

[P01 panel — condensed]
pde-analysis: (i) yes. For t₀ < 1, u(·,t₀) is C^∞, divergence-free,
  supported in the compact K (Theorem 1.1), hence in Fefferman's class (4).
  From t₀ on, the unforced flow from u(t₀) is a legitimate internal-(B)
  candidate. Everything the force did before t₀ is irrelevant.
dynamical-systems: so (B) ⇐ "the blowup survives removal of f on [t₀,1)".
  That is a stability question for a blowup solution, the standard
  architecture (approximate solution + modulated stability, finitely many
  unstable directions killed by a topological argument), as in
  Merle–Raphaël–Rodnianski–Szeftel (compressible implosion),
  Elgindi–Ghoul–Masmoudi (stable C^{1,α} Euler blowup), Chen–Hou.
fluid-physics: size of what is removed. f is smooth through t = 1, so
  bounded with all derivatives. Near the core the momentum terms scale like
  |u|/τ ~ τ^{−3/2−h}. Relative size of f: τ^{3/2+h} → 0. In self-similar
  space variables each derivative of f gains a further τ^{1/2}. So, near the
  singularity, the force is a vanishing perturbation; far away the flow is
  smooth and the effect of removing f on [t₀,1) is O(1−t₀).
harmonic-analysis: no-go audit. Axisymmetric no-swirl: excluded
  (Ladyzhenskaya; Ukhovskii–Yudovich) — the core has swirl. Axisymmetric
  Type I with swirl: excluded (Chen–Strain–Tsai–Yau 2008;
  Koch–Nadirashvili–Seregin–Šverák 2009) — the template is Type II
  (A014 K3) and not axisymmetric (pulses carry nonzero angular
  frequency). ESS/Seregin L³ blowup: satisfied (A014 K3). Tao 2016
  averaged-NSE: a barrier to energy-only regularity proofs, not to
  blowup constructions. No known theorem rules the template out.
numerical-analysis: the danger is the mechanism itself. The construction
  works because the core amplifies perturbations (that is how pulses grow).
  The removed force acts as an unintended perturbation, and it is
  amplified too. Quantify: if, in self-similar variables, the linearized
  flow amplifies perturbations by at most τ^{−c*} over [t₀,1), the
  perturbation stays relatively small iff c* < 3/2 + h. Since shear rates
  scale like τ^{−1}, integrated growth is ∫ σ τ^{−1} dt = σ log(1/τ), a
  power law, so c* is a finite growth constant. Viscosity bounds it at
  small scales (Re_r = O(1)), but Re_θ ~ τ^{−h} → ∞ leaves azimuthal room.
Conflicts: (1) dynamical-systems vs numerical-analysis: modulated
  stability handles finitely many unstable directions; the pulse
  amplification may create infinitely many (one per scale). Resolution:
  name it as the lethal gap G_β_2. (2) fluid-physics vs pde-analysis:
  "relative size → 0" is pointwise in self-similar units; stability needs
  it in a norm adapted to the pulses (oscillatory, anisotropic).
  Resolution: the criterion is stated in that norm, left as G_β_1.
  (3) harmonic-analysis vs everyone: does the OpenAI unforced Euler blowup
  give a shortcut (viscous perturbation of Euler)? Resolution: no — the NS
  template keeps Re_r = O(1), so viscosity stays leading-order radially;
  NS blowup here is not an Euler blowup plus small viscosity.
Robustness score: 4/5. promote_to_attempt: yes.

[Reduction (K1)]
R_β: Let u be the OpenAI forced solution (any ν > 0) and t₀ ∈ (0,1). Then
  u(t₀) is admissible unforced data. If the unforced NSE flow from u(t₀)
  is not globally smooth — in particular if the blowup is stable under the
  removal of f on [t₀,1) — internal (B) holds, and therefore official (C).
  The logical half is trivial and is recorded in Lean
  (internalB_of_stableFromState); the analytic half is StableFromState.
  Also recorded: ¬(CMI_A ∧ InternalB) — (α) and (β) cannot both succeed.

[Criterion (K2)]
Stab ⇐ (heuristically) c* < 3/2 + h together with control of finitely many
  modulation parameters (blowup time, centre, scale, axis direction).
  Falsifiable: a numerical estimate of c* ≥ 3/2 + h kills the naive version.

[Lemma graph]
L_β_1 (done, A015 K1): admissibility of u(t₀). Trivial from Thm 1.1.
L_β_2 (open, G_β_1, major): a self-similar, anisotropic, pulse-adapted norm
  in which f restricted to [t₀,1) is O(τ₀^{3/2+h−ε}).
L_β_3 (open, G_β_2, lethal-if-unresolved): spectral/semigroup bound for the
  linearization around the template in that norm — growth ≤ τ^{−c*} with
  c* < 3/2 + h — modulo finitely many modulation directions.
L_β_4 (open, G_β_3, major): nonlinear closure (bootstrap) with modulation
  equations; topological argument for the finitely many unstable
  directions.
L_β_5 (cited): A014 K3 — the template satisfies every necessary condition,
  so no known theorem obstructs the unforced version.

[P02 — bridge to B-004]
The cheapest falsifier is numerical: evolve from u(t₀), once with f and
once without, at moderate ν, and compare growth of ||u||_∞ and the
self-similar profile. A visible divergence early (before resolution loss)
estimates c* from below. This is B-004's CFD ↔ PDE link used as a falsifier
rather than as a proof component. Obstacles: anisotropy l_r/l_z ~ τ^h and
pulse wavelength ~ q^{1/2+h/2} demand adaptive, anisotropic resolution;
h < 1/100 makes the anisotropy mild over any reachable window, which helps.

[Close-out]
Outcome proposal: partial-insight — a new reduction of internal (B) to a
  single stability statement with a falsifiable growth criterion, and a
  lemma graph. R2 check: not novel-approach (the stability architecture is
  standard; nothing is promotable to a candidate yet).
```
