# Analysis — OpenAI's Navier–Stokes Blowup Claim (2026-09-08)

> **Type:** external-claim analysis and critique (not an attempt, not a
> ledger record). **Snapshot:** 2026-12-01. **Problem:**
> [`05-navier-stokes`](../problems/05-navier-stokes/). Back to the
> [tracker](README.md).
>
> **Verdict in one line:** the theorem as stated matches Fefferman's
> official alternatives **(C)** and **(D)**. If it is correct, it resolves
> the CMI problem *as posed*. The physically central unforced questions
> **(A)/(B)** stay open. As of the snapshot the claim is
> Lean-formalized but has not been independently validated or published,
> and its provenance is disputed.

---

## 1. What is claimed

From *Finite Time Blowup for Navier–Stokes* (OpenAI, 166 pp.;
[PDF](https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf)):

> **Theorem 1.1.** For every ν > 0 there exist a force
> f ∈ C_c^∞(ℝ³ × (0, ∞); ℝ³), a compact set K ⊂ ℝ³, and smooth velocity
> and pressure fields u, p on ℝ³ × [0, 1) satisfying
> ∂_t u + (u·∇)u − νΔu + ∇p = f, ∇·u = 0, u(·, 0) = 0,
> with supp u(·,t) ∪ supp p(·,t) ⊂ K,
> sup_{t<1} ‖u(t)‖_{L²} < ∞ and limsup_{t↑1} ‖u(t)‖_{L^∞} = ∞.

Consequently there is no global smooth solution with the same force and
datum and with uniformly bounded energy. Compact support transfers the
result to 𝕋³ (Corollary 10.6). The Lean repository
([openai/NavierStokesAndEuler](https://github.com/openai/NavierStokesAndEuler))
states the same two results and maps them to Fefferman's alternatives
(C) and (D).

A companion paper, *Finite Time Blowup for the Euler Equation*
([PDF](https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf), 57 pp.),
claims blowup for the **unforced** 3D Euler equations from smooth,
compactly supported, divergence-free data, with ‖∇u‖_{L^∞} → ∞ and
∫‖curl u‖_{L^∞} dt = ∞ (Beale–Kato–Majda).

## 2. Does it match the official problem?

Fefferman's official description
([Clay PDF](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf))
poses four alternatives. A proof of any one wins:

| | Domain | Forcing | Assertion |
|---|---|---|---|
| (A) | ℝ³ | f ≡ 0 | global smooth finite-energy solutions exist for all nice u₀ |
| (B) | ℝ³/ℤ³ | f ≡ 0 | same, periodic |
| **(C)** | ℝ³ | smooth, decaying f allowed | **some** u₀, f admit no global smooth finite-energy solution |
| **(D)** | ℝ³/ℤ³ | smooth periodic f allowed | same, periodic |

Checklist for (C):

- u₀ = 0 is smooth, divergence-free, and satisfies the decay condition
  trivially. ✔
- f ∈ C_c^∞ in space-time satisfies the decay bounds on all derivatives. ✔
- Conclusion "no smooth solution with bounded energy on ℝ³ × [0, ∞)". ✔
  This rests on uniqueness of smooth finite-energy solutions up to t = 1,
  which is classical. The paper says "consequently". The Lean statement
  should be checked to confirm it encodes the nonexistence form and not
  only the blowup of the constructed u.

**Our reading:** the stated theorem is the official (C), and (D) via
Corollary 10.6. Earlier commentary that the result addresses "only a
forced version" is accurate about what it shows. It is wrong if it
implies this falls outside the CMI problem: Fefferman included the forced
alternatives on purpose.

> **Repository correction.** Our own
> [`05-navier-stokes/statement.md`](../problems/05-navier-stokes/statement.md)
> uses internal labels that differ from Fefferman's: internal (B) is
> *unforced* breakdown on ℝ³ and internal (C) is smoothness on 𝕋³. It
> also omitted the forcing allowed in the official breakdown
> alternatives. Merged attempts and frozen transcripts use the internal
> labels, so an erratum with a translation table was added to
> `statement.md` and the labels themselves were left unchanged. Under
> that table, OpenAI's claim is official (C)/(D) and does **not** settle
> any of our internal (A)–(D).

## 3. The mechanism

From §2–§3 of the paper:

- **A self-similar, slender vortex core.** Axisymmetric, with inward
  spiralling and axial outflow. Radial width ℓ_r ≍ τ^{1/2} and axial
  length ℓ_z ≍ τ^{1/2−h} with 0 < h < 1/100 and τ = 1 − t, so the core
  becomes an ever-thinner column. Velocities scale like τ^{−1/2−h}, while
  the core's kinetic energy ≍ τ^{1/2−3h} → 0.
- **Reynolds-number split.** The angular Reynolds number ≍ τ^{−h} → ∞, but
  the radial one stays O(1). Viscosity therefore stays in the leading
  radial balance, which is why this is a genuinely viscous construction
  and not an Euler blowup with ν as a perturbation.
- **Force as a residual, made smooth.** Any flow solves the forced NSE
  with f defined as the residual. The work is to make that residual
  smooth through t = 1. Matching the core to a smooth exterior leaves a
  singular residual in an annulus. **Oscillatory pulses**, amplified by
  the shear of the core, produce a mean momentum flux (Reynolds stress)
  that cancels the singular part. Further corrections remove the
  remaining errors to every order.
- **Ancestry.** Córdoba–Martínez-Zoroa (forced Euler, and IPM from smooth
  data), Córdoba–Martínez-Zoroa–Zheng (hypodissipative NS), Daneri–
  Székelyhidi (oscillations realizing a prescribed stress), and
  Craik–Criminale / Lifschitz–Hameiri wave dynamics. The paper cites
  them.

## 4. Critique

### 4.1 Strengths

- **Exact statement match.** It matches (C)/(D) closely, not loosely.
  That is a better situation than most claims in this field.
- **Coherent mechanism.** The physical picture (§2) is self-consistent
  and quantitative. The scaling exponents are explicit and can be checked
  independently, for example numerically, which is our L2.
- **Formal artifact with a comparator setup.** A Lean formalization
  exists, and its README points to a Comparator-based statement check
  ([ComparatorChallenges](https://github.com/openai/NavierStokesAndEuler)).

### 4.2 Weaknesses and open questions

1. **No independent validation yet.** Three months after release, no
   published referee report or independent audit of the Lean challenge
   statements was found. *Update (2026-12-01):* this lab's audit
   [A014](../../attempts/05-navier-stokes/A014-2026-12-01-claude-code/result.md)
   found that the challenge file is textually identical to Google
   DeepMind's earlier third-party Formal Conjectures statement of (C)/(D),
   and that it matches Fefferman clause by clause. The proof itself was not
   re-checked. "Lean-verified" covers the proof. It does not
   cover the faithfulness of the definitions: the function spaces, "smooth
   on ℝ³ × [0, ∞)", and the energy bound.
2. **The force is engineered.** f is built from the solution. It is
   smooth and compactly supported, but it is a finely tuned object, not a
   natural forcing. This matters for physical relevance, not for the
   prize. The construction says nothing about whether turbulence produces
   singularities without forcing.
3. **(A)/(B) untouched.** The unforced regularity problems, which most of
   the analytic literature (critical norms, ESS, CKN) addresses, are
   neither proved nor refuted.
4. **The unforced Euler paper is itself a major claim.** Smooth,
   finite-energy, compactly supported blowup for 3D Euler on ℝ³ without
   boundary or forcing has been open for decades (compare Elgindi's
   C^{1,α} blowup and Chen–Hou's computer-assisted boundary blowup). It
   needs its own scrutiny, and in the long run it may matter more than
   the forced NS result.
5. **Readability.** 166 dense pages built from many "correct to every
   order" iterations. Expert digestion will take time, which the CMI
   two-year rule anticipates.

### 4.3 Provenance and credit dispute

Tristan Buckmaster's public statement
([PDF](https://cims.nyu.edu/~tristanb/statement.pdf)) makes these points:

- He and Alpöge, using LLMs (Claude, Codex), pushed the
  Córdoba–Martínez-Zoroa program to forced blowup for IPM, Boussinesq and
  3D Euler with smooth forcing. They obtained it on 2026-08-15 and
  Lean-checked it on 2026-08-22. They believe they have hypo-dissipative
  NS blowup but did not release it.
- He says the forced route (C)/(D) "is not the direction one arrives at in
  a few days by giving a model the problem statement".
- He recounts calls with OpenAI on 2026-09-06 in which, he says, the
  degree of human input and the timing of OpenAI's first prompt were
  initially misstated. He also says proposals were made about publication
  order and authorship.
- He explicitly does **not** claim misconduct: "I have not seen OpenAI's
  proof … I am not accusing anyone of anything."

OpenAI's post states that its investigation found the Alpöge–Buckmaster
work "could not have influenced the system in any way, including through
training". **We do not adjudicate this dispute.** The mathematical
credit for the strategy of forced blowup by successive amplification
belongs, by both parties' citations, to **Córdoba and Martínez-Zoroa**.

## 5. Relevance to Millennium Lab

- **Our direction is not refuted.** The current program (direction α: an
  L³ bound via bridge B-003 toward regularity) targets **(A)**. A forced
  blowup is logically compatible with (A).
- **The prize question may close.** If (C)/(D) is accepted, the CMI
  problem is resolved, and our α program would continue as research on
  (A), not as a prize route. Charter §2 says the prize is a byproduct, so
  this does not by itself justify dormancy. *A maintainer decision is
  needed* in `Ledger/Plan.lean` / `status.md`.
- **Decision (2026-12-01).** Keep (α), add the audit (A014), and run (β)
  in parallel (A015). (β) reduces internal (B) to the stability of this
  template from u(t₀), with the go/no-go criterion c* < 3/2 + h.
- **Relevance to the β route.** Our pivot plan names (β) blowup via B-004
  / T3 (Hou–Luo type). The OpenAI construction, with self-similar core
  plus amplified oscillations supplying stress, is a concrete new
  template. A `survey` attempt (P01 then P02) comparing it with B-004
  would be a natural next step.
- **L2 opportunity.** The explicit scalings (ℓ_r, ℓ_z, velocity, energy,
  Reynolds numbers) can be checked numerically against the paper's
  profile equations. That is an L2-style audit we can run without trusting
  the Lean development.

## Sources

- OpenAI post: <https://openai.com/index/navier-stokes-solution/>
- NS paper: <https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf>
- Euler paper: <https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf>
- Lean: <https://github.com/openai/NavierStokesAndEuler>
- Buckmaster statement: <https://cims.nyu.edu/~tristanb/statement.pdf>
- Alpöge–Buckmaster–Coiculescu IPM preprint: <https://cims.nyu.edu/~tristanb/ipm.pdf>
- Official problem (Fefferman): <https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf>
