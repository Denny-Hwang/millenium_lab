# External AI-Assisted Claims Tracker (2026)

> **Snapshot date: 2026-12-01.** This page records *external* claims made in
> 2026 by AI labs and AI-assisted researchers on the Millennium Prize
> Problems and on neighbouring complexity / cryptography questions. It is a
> reference page, not a record of this repository's own work: nothing here
> is an attempt, a candidate, or a ledger entry, and nothing here changes a
> problem's `status` (see [`../problems/_INDEX.md`](../problems/_INDEX.md)).
>
> Per charter §2 and AGENTS.md §8.6, a claim is recorded **against the
> official CMI statement it actually addresses**, never as "essentially
> solved". As of the snapshot date the Clay Mathematics Institute lists
> every problem except Poincaré as **Active**
> ([claymath.org/millennium-problems](https://www.claymath.org/millennium-problems/)).
> Clay's rules require publication in a qualifying outlet, a two-year
> waiting period, and general acceptance
> ([prize rules](https://www.claymath.org/millennium-problems/rules/)).

---

## 0. In-depth analyses

Each major claim has a dedicated analysis covering the exact statement,
how it compares with the official CMI text, the method, a critique, and
what it means for this lab:

| Analysis | Problem | One-line verdict |
|---|---|---|
| [**Riemann Hypothesis — Alpöge with Claude**](rh-alpoge-claude-2026.md) | 02 | An arithmetic, Stepanov-type strategy built on a released Lean development. The key inequality (M) has no human proof yet, and no statement audit has been published. |
| [**Navier–Stokes — OpenAI**](ns-openai-2026.md) | 05 | The theorem matches official (C)/(D) exactly, so if correct it resolves the problem as posed. It is not yet validated, the unforced (A)/(B) stay open, and provenance is disputed. |
| [**Yang–Mills — OpenAI / Gross group**](ym-openai-2026.md) | 04 | A Wightman-type construction for every compact simple G, if correct. There is no mass gap, so the Millennium problem stays open. |
| [**P vs NP neighbourhood — VP ≠ VNP, ETH, lattices**](p-vs-np-neighbourhood-2026.md) | 03 | Three significant results, none about P vs NP. The viral "P = NP / RSA broken" stories are false. |

---

## 1. At a glance

| Problem / question | Claim | Who | Date | Machine-checked? | Human review | Settles the CMI problem? |
|---|---|---|---|---|---|---|
| **02 Riemann Hypothesis** | Proof of RH (and GRH) | L. Alpöge with Claude (Anthropic) | 2026-11-20 | Lean development released (tarball) | Exposition in progress; not peer reviewed | **Claimed, unsettled** |
| 02 Riemann Hypothesis (partial) | > 2/3 of zeta zeros simple and on the critical line | L. Alpöge, R. Furman (Anthropic) | 2026-08 | Lean (`anthropics/formal-math/zeta23`) | arXiv preprint | No — partial result |
| **05 Navier–Stokes** | Finite-time blowup with smooth forcing — CMI statements (C) and (D) | OpenAI (multi-agent system) | 2026-09-08 | Lean (`openai/NavierStokesAndEuler`) | Awaiting validation | **Claimed, unsettled** |
| 05 Navier–Stokes (related) | Forced blowup for IPM / Boussinesq / 3D Euler; hypo-dissipative NS announced but unreleased | T. Buckmaster, L. Alpöge, et al. | 2026 | Lean (reported) | Preprints | No — different equations |
| **04 Yang–Mills** | Existence of pure 4D Yang–Mills (**not** the mass gap) | OpenAI; assessed by a group led by D. Gross | 2026-10-26 / 2026-11-10 | Lean archive public | Committee assessment (OpenAI-convened) | **No — mass gap untouched** |
| **03 P vs NP** | — none — | — | — | — | — | **Open** |
| 03 (neighbour) | VP ≠ VNP (Valiant's algebraic conjecture) | Claude (Anthropic) | 2026-11-23 | Lean (`formal-math/vp-vnp`), independent rebuild | Not peer reviewed | No — algebraic analogue only |
| 03 (neighbour) | ETH is false (deterministic k-SAT counting faster than ETH allows) | Claude (Anthropic); separately OpenAI | 2026-10-26 (OpenAI); Anthropic undated | Lean | Not peer reviewed | No — does **not** imply P = NP |
| 03 (neighbour) | Quasi-polynomial *quantum* algorithm for low-rank module lattices (ML-KEM / ML-DSA asymptotics) | Claude (Anthropic) | 2026-11-30 | Lean (`formal-math/lattices`) | CIRG assessment; Aaronson commentary | No — and "galactic", not practical |
| **06 Hodge** | — none — | — | — | — | — | **Open** |
| **07 Birch–Swinnerton-Dyer** | — none — | — | — | — | — | **Open** |

Rumours that circulated over the 2026 Thanksgiving weekend — that AI had
proved **P = NP**, collapsed **BQP into P**, or **broken RSA-2048** — are
**unsubstantiated**. No such paper, artifact, or formalization exists; the
results above that *were* published point the other way (VP ≠ VNP is a
hardness result) or are asymptotic and impractical (the lattice algorithm).

---

## 2. Timeline

```mermaid
timeline
    title AI-assisted claims near the Millennium Problems (2026)
    Aug 2026 : Alpöge–Furman — more than 2/3 of zeta zeros on the critical line (Lean)
    Sep 2026 : OpenAI — Navier–Stokes blowup, CMI (C) and (D), Lean (Sep 8)
             : OpenAI — Yang–Mills existence proof produced (Sep 9)
    Oct 2026 : OpenAI — YM Lean formalization finished (Oct 16), announced with ETH-is-false (Oct 26)
    Nov 2026 : Gross group — YM existence assessment (Nov 10)
             : Alpöge with Claude — Riemann Hypothesis claim, Lean only (Nov 20)
             : Anthropic — VP ≠ VNP in Lean (Nov 23)
             : Anthropic — quasi-polynomial quantum lattice algorithms (Nov 30)
```

---

## 3. Entries

Each entry lists: the exact claim, the method as described by the authors,
primary artifacts, what has and has not been checked, and what the claim
does **not** show. "Reported" marks facts taken from secondary coverage
that we could not trace to a primary source.

### 3.1 Riemann Hypothesis — Alpöge with Claude (2026-11-20)

- **Claim.** "I believe I have, working with Claude, discovered a proof of
  the Riemann Hypothesis." The author states the method extends to the
  Generalized Riemann Hypothesis and expects the Extended RH "with more
  time".
- **Method (as described).** A descendant of Stepanov's method for RH over
  function fields. The missing ingredient over the integers —
  multiplicity — is mimicked by *chaining theta lifts* in a natively
  automorphic setting; Claude proposed a chain of length √X for a
  von Mangoldt sum of length X. The Rubinstein exposition reduces RH for
  ζ to a one-sided bound for a smoothed prime-power sum on intervals
  [Y, Y^{3/2}], which in turn follows from a single **main inequality (M)**
  between weighted prime sums plus two Dirichlet-character estimates. (M)
  itself is currently taken from the Lean development (theta-kernel
  integrality, inner-product formulas for theta lifts, trace-formula
  estimates, a Galois-cohomology bound).
- **Artifacts.**
  - Announcement note: <https://alpo.ge/remark.pdf>
  - Lean development: `https://alpo.ge/lean.tar.gz.part01` … `part14`
    (linked from the note; the author released **only** the Lean version).
  - Human exposition (working draft, 2026-11-21, M. O. Rubinstein et al.):
    <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf>
  - News: [phys.org / AFP, 2026-11-20](https://phys.org/news/2026-11-anthropic-claude-math-greatest-riddle.html),
    [Nature news](https://www.nature.com/articles/d41586-026-03812-7).
- **Status.** Not peer reviewed. At announcement AFP reported "the claim
  has not been independently verified". A joint certification by the Lean
  FRO and the Mathlib Initiative is **reported** by secondary sources;
  we did not locate the primary statement. The author says he has "not
  yet mastered all of the mathematics involved".
- **Open checks for the community.** (i) That the Lean top-level statement
  is Mathlib's `RiemannHypothesis` (or an equivalent) and not a weaker
  surrogate; (ii) axiom audit; (iii) a human-readable proof of (M).
- **Partial result, earlier.** Alpöge–Furman, "More than two thirds of the
  zeta zeros are simple and on the critical line",
  [arXiv:2608.13637](https://arxiv.org/abs/2608.13637); Lean in
  [`anthropics/formal-math/zeta23`](https://github.com/anthropics/formal-math).

### 3.2 Navier–Stokes — OpenAI (2026-09-08)

- **Claim.** Finite-time singularity for the 3D incompressible
  Navier–Stokes equations with smooth forcing and finite energy, i.e.
  Fefferman's statements **(C)** (on ℝ³) **and (D)** (on 𝕋³). OpenAI
  states: "We do not intend to claim the Millennium Prize for this
  result."
- **Method (as described).** A multi-agent system with "on the order of
  10,000 concurrent agents", prompted with variants A/B (prove regularity)
  and C/D (disprove); ~2.7 M messages, ~130 B output tokens; Lean
  formalization in a further ~17 hours. Built on an earlier unforced
  **Euler** blowup produced by ~100 agents.
- **Artifacts.**
  - Post: <https://openai.com/index/navier-stokes-solution/>
  - Paper: <https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf>
  - Euler paper: <https://cdn.openai.com/pdf/315b36cd-ec98-4023-8342-93345194ece1/euler.pdf>
  - Lean: <https://github.com/openai/NavierStokesAndEuler>
- **Status.** Awaiting independent validation; not peer reviewed.
- **What it does not show.** Official statements **(A)/(B)** (smoothness
  for the *unforced* problem) remain open either way. This repository
  uses different internal labels; see the erratum in
  [`../problems/05-navier-stokes/statement.md`](../problems/05-navier-stokes/statement.md). Commentators note the forced
  setting is the less natural one physically, although it is part of the
  official CMI formulation.
- **Related / priority dispute.** Alpöge, Buckmaster and co-authors
  released forced blowup results for IPM, Boussinesq and 3D Euler, and
  announced — but did not release — hypo-dissipative Navier–Stokes
  blowup pending Lean verification
  ([statement](https://cims.nyu.edu/~tristanb/statement.pdf),
  [IPM preprint](https://cims.nyu.edu/~tristanb/ipm.pdf)). Reports of an
  *unforced* Navier–Stokes blowup by this group could not be traced to a
  primary source.
- **Impact on this repository.** Our program (direction α, global
  regularity, CMI (A)) is not refuted by a forced blowup, but its
  prize relevance would change if (C)/(D) are accepted. See
  [`../problems/05-navier-stokes/known-results.md`](../problems/05-navier-stokes/known-results.md) §2026.

### 3.3 Yang–Mills — OpenAI, assessed by the Gross group (2026-10-26 / 11-10)

- **Claim.** Existence of pure (gluon-only) quantum Yang–Mills theory in
  four dimensions — **the existence half only**. A QCD result is also
  claimed (2026-09-18).
- **Artifacts.**
  - Post: <https://openai.com/index/building-scientific-understanding-with-academic-communities/>
  - Lean archive: <https://github.com/yang-mills-group/OpenAI-YM-20261028>
    (`YangMills.jointExistence` proves `JointExistence`; kernel replay
    of 100,168 declarations reported with only the standard axioms).
  - Assessment (2026-11-10, reported):
    <https://github.com/yang-mills-group/YM/blob/main/docs/assessment-1.pdf>
  - Human-readability efforts: [hairer/humanise-yang-mills](https://github.com/hairer/humanise-yang-mills),
    [scottnarmstrong/yang-mills-informalization](https://github.com/scottnarmstrong/yang-mills-informalization).
- **Status.** Assessment by a group (D. Gross, M. Douglas, A. Jaffe,
  I. Klebanov, N. Nekrasov) convened with OpenAI; reviewers reportedly
  "do not yet fully understand the proof". The 1,147-page informal
  manuscript is unreleased. Not peer reviewed.
- **What it does not show.** The archive README puts "a positive mass
  gap" explicitly **out of scope**. The CMI problem requires both
  existence *and* a mass gap Δ > 0, so the problem remains open.

### 3.4 P vs NP — no claim; three neighbouring results

**No credible claim of P = NP or P ≠ NP exists.** Three published
results sit nearby and are easy to misread:

1. **VP ≠ VNP** (Claude, Anthropic, 2026-11-23). Super-polynomial
   lower bounds of the form m^{c (log m)^{1/3}} for the permanent /
   Hamiltonian-cycle polynomial (outside characteristic 2), giving
   VP ≠ VNP and VNP ⊄ closure(VP). Lean:
   [`anthropics/formal-math/vp-vnp`](https://github.com/anthropics/formal-math);
   independent rebuild:
   [Horace-Maxwell/vp-vnp-lean-independent-verification](https://github.com/Horace-Maxwell/vp-vnp-lean-independent-verification).
   *This is Valiant's algebraic analogue — a hardness result — and does
   not settle P vs NP* (Anthropic: "This does not settle P vs NP").
   Statement faithfulness of the Lean challenge file still needs human
   review.
2. **ETH is false** (Claude in `formal-math/eth`; OpenAI separately,
   2026-10-26). A deterministic algorithm counts k-CNF solutions faster
   than the Exponential Time Hypothesis allows. *Refuting ETH does not
   imply P = NP*: SAT could still require super-polynomial time.
3. **Quasi-polynomial quantum algorithms for low-rank module lattices**
   (Claude, Anthropic, 2026-11-30). Lead paper (283 pp.):
   [01-quasi-polynomial-quantum-algorithms.pdf](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf).
   Scaling n^{O(log n)} for fixed rank, exponential in poly(rank);
   asymptotically targets Module-LWE / Module-SIS (ML-KEM, ML-DSA).
   *Quantum, asymptotic, "galactic"*: Anthropic and the Cryptography
   Incident Review Group ([statement](https://cirg.org/statements/1/))
   report **no practical threat**; see also
   [Scott Aaronson, "Now It Can Be Told"](https://scottaaronson.blog/?p=10405)
   and [Quantum Computing Report](https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/).
   This says nothing about P vs NP, BQP vs P, or RSA.

Also in `formal-math`: 3SUM in O(n^{1.9992}) and APSP in O(n^{2.99942})
(Alman–Vassilevska Williams, [arXiv:2610.06783](https://arxiv.org/abs/2610.06783)).

### 3.5 Hodge, Birch–Swinnerton-Dyer, Poincaré

- **Hodge, BSD.** No AI-assisted claim of a solution found as of the
  snapshot date.
- **Poincaré.** Solved by Perelman (2003); Millennium Prize awarded
  2010 and declined. The only officially resolved problem.

---

## 4. Methodology lessons for this repository

What the 2026 claims have in common, and what it means for our pipeline
([`../methodology/proof-pipeline.md`](../methodology/proof-pipeline.md)):

| Observation | Implication for Millennium Lab |
|---|---|
| Every serious claim ships a **Lean artifact** first, often before a readable proof. | Our L3 gate is the right shape, but L3 alone is not L5–L7. "Lean-checked" ≠ "accepted". |
| The weak point is **statement faithfulness**: Lean checks the proof, not that the challenge file states the CMI problem. | Every formal target must cite the official CMI statement and be reviewed by a human against it (charter §2; AGENTS.md §8.6). |
| Scale: thousands of parallel agents, billions of tokens. | Our edge is not scale but **auditability** — the ledger, adversarial track and failure records. |
| Readability lags certification (RH, YM). | "Humanising" a formal proof is a legitimate project output — see the Rubinstein and Hairer efforts. |
| Partial results are routinely over-reported (VP ≠ VNP → "P = NP"). | Record claims against the exact statement they prove (this page's §1 column "Settles the CMI problem?"). |

---

## 5. Cross-cutting critique

The four analyses share a pattern that matters more than any single
claim:

1. **Formal-first, understanding-later.** RH and YM were released as Lean
   artifacts *before* any human-readable proof. NS and the P vs NP
   neighbours came with papers. Lean moves the burden of trust onto
   **statement faithfulness** and **definition auditing**, which are
   human tasks and are under-resourced in every case.
2. **Reviewers close to the claimants.** The Yang–Mills reviewers were
   convened by OpenAI. The RH exposition is written with AI co-authors.
   Independent rebuilds, such as the VP ≠ VNP replay, are the exception.
3. **Credit is unsettled.** The NS case has a public priority dispute,
   and every case raises the question of how AI contributions count
   under prize rules written for people.
4. **Claims are routinely stretched.** VP ≠ VNP was reported as
   "P vs NP", YM existence as "Yang–Mills solved", forced NS blowup as
   either "trivial" or "the Millennium problem". The fix is always to
   **compare the theorem with the official text line by line**, as each
   analysis does.
5. **Commercial timing.** Announcements clustered around corporate
   events. That does not bear on correctness, but it raises the value of
   independent verification.

**For this lab:** our comparative advantage is no longer "an AI that
attempts proofs". It is **auditing**: the L1–L7 ladder, adversarial
attacks, statement-faithfulness checks, and failure records. The
concrete next attempts suggested in each analysis's final section are
audits of these external artifacts.

---

## 6. Maintenance

- Update the snapshot date at the top whenever an entry changes.
- Prefer primary sources (papers, repositories, official statements) over
  news coverage; mark secondary-only facts as "reported".
- A change of external status (e.g. a Clay announcement or journal
  acceptance) is recorded here **and** in the relevant
  `docs/problems/<id>/known-results.md`. Changing a problem's own
  `status` is a separate decision under
  [`../methodology/lean-ledger.md`](../methodology/lean-ledger.md).
