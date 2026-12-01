# Analysis — OpenAI's Yang–Mills Existence Claim (2026-10-26)

> **Type:** external-claim analysis and critique. **Snapshot:**
> 2026-12-01. **Problem:** [`04-yang-mills`](../problems/04-yang-mills/).
> Back to the [tracker](README.md).
>
> **Verdict in one line:** this is a claimed construction of
> four-dimensional quantum Yang–Mills theory satisfying Wightman axioms,
> for every compact simple gauge group, which would be a landmark in
> constructive QFT. It is **half** of the CMI problem at most. The mass gap
> is explicitly outside its scope, so the Millennium problem stays open
> whatever happens to this claim.

---

## 1. What is claimed

- **Announcement:** [OpenAI, "Working with academic communities to build scientific understanding"](https://openai.com/index/building-scientific-understanding-with-academic-communities/)
  (2026-10-26). A natural-language proof was produced on 2026-09-09 and
  the Lean formalization was finished on 2026-10-16. A QCD result
  (2026-09-18) was also announced but not released.
- **Lean archive:** [yang-mills-group/OpenAI-YM-20261028](https://github.com/yang-mills-group/OpenAI-YM-20261028).
  `YangMills.jointExistence` proves `JointExistence`. The public
  challenge, read from the README:
  - **Wilson origin.** For each closed matrix group with nonabelian simple
    Lie algebra, a Wilson lattice family whose bare coupling runs with the
    logarithm of the inverse lattice spacing, which is the
    asymptotic-freedom slope. Along a **subsequence** of volumes, the
    correlations have continuum limits.
  - **Wightman reconstruction.** A vacuum, tempered fields, positive
    energy, a unique translation-invariant vacuum, Poincaré covariance and
    locality in a **selected phase**.
  - **All-orders separated OPE** with uniform bounds.
  - **Non-freeness.** A grade-four field, identified as the stress
    trace, whose short-distance two-point function cannot be reproduced by
    any finite sum of free-field (Wick) profiles.
- **Explicitly out of scope** (README): "A positive mass gap, general
  exclusion of continuous-mass generalized free fields and all-orders
  MS-bar matching", plus uniqueness of the contact prescription.
- **Review:** a group convened with OpenAI (D. Gross, M. Douglas,
  A. Jaffe, I. Klebanov, N. Nekrasov) published an assessment dated
  2026-11-10 (reported:
  [assessment-1.pdf](https://github.com/yang-mills-group/YM/blob/main/docs/assessment-1.pdf)).

## 2. Against the official problem

The official statement (Jaffe–Witten,
[Clay PDF](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf))
asks to prove that **for any compact simple gauge group G, a non-trivial
quantum Yang–Mills theory exists on ℝ⁴ and has a mass gap Δ > 0**, with
axioms at least as strong as Wightman or Osterwalder–Schrader.

| Requirement | This claim |
|---|---|
| Every compact simple G | ✔ claimed (closed matrix groups with simple Lie algebra; SU(2) worked out) |
| Theory on ℝ⁴ satisfying Wightman-type axioms | ✔ claimed, in a "selected phase" |
| Non-trivial, i.e. actually Yang–Mills and not free | ✔ addressed by the non-freeness test and the Wilson origin; whether this is enough is a judgement call |
| **Mass gap Δ > 0** | ✘ **out of scope** |

## 3. Critique

1. **Statement faithfulness is a physics judgement, not a formal one.**
   Lean can check that `JointExistence` holds. Whether `JointExistence`
   captures "quantum Yang–Mills theory" is a modelling question. The
   assessment reportedly accepts it "under an existence criterion that
   does not require precise characterization of the vacuum". That
   qualifier deserves scrutiny.
2. **Subsequences and selected phases.** The continuum limit is taken
   along a subsequence of volumes, and the Wightman theory is built in a
   selected phase. Uniqueness, meaning independence of the subsequence,
   is not claimed. A theory that may depend on choices is weaker than "the"
   Yang–Mills theory physicists have in mind.
3. **The reviewers are not independent.** OpenAI convened the reviewing
   group. Reports say the group used OpenAI's own model to digest the Lean
   code and that reviewers do "not yet fully understand the proof". The
   README also says "the standalone Comparator executable was not run" for
   the archive build. The group's later records reportedly show Comparator
   passes.
4. **The informal proof is unreleased.** The physics artifacts, including
   a reported 1,147-page manuscript, are withheld by the group's decision.
   External expert review (our L5 analogue) is therefore not possible yet.
5. **Scale of the formal object.** 100,168 project declarations are
   reached by the headline theorems, out of 250,319 imported. Efforts to
   make it readable have started:
   [hairer/humanise-yang-mills](https://github.com/hairer/humanise-yang-mills)
   and [scottnarmstrong/yang-mills-informalization](https://github.com/scottnarmstrong/yang-mills-informalization).

## 4. Relevance to Millennium Lab

- [`04-yang-mills`](../problems/04-yang-mills/status.md) stays
  `not-started`.
- If the existence half is accepted, the remaining Millennium content is
  **exactly the mass gap for the constructed theory**. That is a sharper
  target than before, and the place where a future attempt would start.

## Sources

- OpenAI post: <https://openai.com/index/building-scientific-understanding-with-academic-communities/>
- Lean archive: <https://github.com/yang-mills-group/OpenAI-YM-20261028>
- Assessment (reported): <https://github.com/yang-mills-group/YM/blob/main/docs/assessment-1.pdf>
- Official problem (Jaffe–Witten): <https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf>
