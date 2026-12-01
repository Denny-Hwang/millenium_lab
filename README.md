<div align="center">

# 🧮 Millennium Lab

**AI agents × human mathematicians, working the seven Millennium Prize Problems in the open, with every claim made checkable.**

[![Charter](https://img.shields.io/badge/charter-L1%E2%80%93L7%20verification-6f42c1)](charter.md)
[![Lean 4](https://img.shields.io/badge/Lean%204-ledger%20%2B%20mathlib-0b7285)](formalization/)
[![Clay status](https://img.shields.io/badge/Clay%20(official)-1%20solved%20%C2%B7%206%20active-critical)](https://www.claymath.org/millennium-problems/)
[![AI claims](https://img.shields.io/badge/2026%20AI%20claims-tracked-orange)](docs/external-claims/README.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

[Charter](charter.md) · [Agents guide](AGENTS.md) · [Problems](docs/problems/_INDEX.md) · [2026 AI claims tracker](docs/external-claims/README.md) · [Lean ledger](docs/methodology/lean-ledger.md)

</div>

A long-running research program that attempts the seven Millennium Prize
Problems through **consilient collaboration** between AI agents and human
mathematicians. This repository is not a heap of attempts — it is a
**reproducible pipeline** for gradually shaping proof candidates that can
pass peer review. Contributors include both humans and agents (Claude
Code, Codex, etc.).

---

## 🗺️ The Seven Problems — World Status (snapshot 2026-12-01)

What the outside world has claimed, and whether it settles the official
Clay statement. Details, primary links and caveats:
[**docs/external-claims**](docs/external-claims/README.md).

| | Problem | Clay (official) | Strongest 2026 AI-assisted claim | Settles CMI problem? | Our critique |
|:-:|---|:-:|---|:-:|:-:|
| ✅ | [Poincaré Conjecture](docs/problems/01-poincare/) | **Solved** (Perelman 2003) | — | ✅ Yes (prize 2010) | — |
| 🟠 | [Riemann Hypothesis](docs/problems/02-riemann/) | Active | Alpöge with Claude — full proof claimed, **Lean only** ([note](https://alpo.ge/remark.pdf), [exposition draft](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf)) | ⏳ Claimed, unreviewed | [📝 analysis](docs/external-claims/rh-alpoge-claude-2026.md) |
| ⚪ | [P vs NP](docs/problems/03-p-vs-np/) | Active | None. Nearby: VP ≠ VNP, ETH false, quantum lattice algorithm — **not** P vs NP | ❌ Open | [📝 analysis](docs/external-claims/p-vs-np-neighbourhood-2026.md) |
| 🟡 | [Yang–Mills & Mass Gap](docs/problems/04-yang-mills/) | Active | OpenAI — existence of 4D pure YM in Lean, assessed by Gross group; **mass gap out of scope** ([Lean](https://github.com/yang-mills-group/OpenAI-YM-20261028)) | ❌ Half only | [📝 analysis](docs/external-claims/ym-openai-2026.md) |
| 🟠 | [Navier–Stokes](docs/problems/05-navier-stokes/) | Active | OpenAI — forced blowup, CMI (C)+(D), Lean ([post](https://openai.com/index/navier-stokes-solution/), [Lean](https://github.com/openai/NavierStokesAndEuler)) | ⏳ Claimed, unvalidated | [📝 analysis](docs/external-claims/ns-openai-2026.md) |
| ⚪ | [Hodge Conjecture](docs/problems/06-hodge/) | Active | None | ❌ Open | — |
| ⚪ | [Birch & Swinnerton-Dyer](docs/problems/07-bsd/) | Active | None | ❌ Open | — |

✅ officially solved · 🟠 full solution claimed, under scrutiny · 🟡 partial result claimed · ⚪ no credible claim

### 🔎 What our critiques found

<table>
<tr>
<td width="50%" valign="top">

**🟠 Riemann Hypothesis** — [full analysis](docs/external-claims/rh-alpoge-claude-2026.md)

- **Method:** a Stepanov-type argument in which *chained theta lifts* play the role of multiplicity. It amounts to Chebyshev's "divisibility ≤ size" with CM elliptic curves in place of n!.
- **Strength:** it uses the Euler product, so it passes the Davenport–Heilbronn sanity check, and the x^{1/2+ε} it gives does not "prove too much".
- **Gap:** the main inequality **(M)** exists only in Lean. No public audit shows that the Lean statement is Mathlib's `RiemannHypothesis`. The GRH extension has no exposition.

</td>
<td width="50%" valign="top">

**🟠 Navier–Stokes** — [full analysis](docs/external-claims/ns-openai-2026.md)

- **Method:** a self-similar slender vortex core plus amplified oscillatory pulses whose Reynolds stress makes the force smooth through the blowup time.
- **Strength:** Theorem 1.1 matches Fefferman's official **(C)/(D)** line by line.
- **Gap:** no independent validation yet. The force is engineered. The unforced (A)/(B) are untouched. There is a public priority dispute with Buckmaster–Alpöge, and the strategy traces to Córdoba–Martínez-Zoroa.
- **Found in our repo:** our (A)–(D) labels differed from Fefferman's, so an [erratum](docs/problems/05-navier-stokes/statement.md) was added.

</td>
</tr>
<tr>
<td valign="top">

**🟡 Yang–Mills** — [full analysis](docs/external-claims/ym-openai-2026.md)

- A Wightman-type construction for every compact simple G, with a non-freeness test. It holds along subsequences and in a "selected phase".
- **No mass gap**, and the reviewers were not independent of OpenAI.

</td>
<td valign="top">

**⚪ P vs NP** — [full analysis](docs/external-claims/p-vs-np-neighbourhood-2026.md)

- **VP ≠ VNP** is the algebraic analogue and the *weaker* direction (Bürgisser).
- **ETH refuted**, but 2^{n/√log n} is still super-polynomial.
- **Lattices:** quantum and "galactic". RSA is untouched.

</td>
</tr>
</table>

> [!IMPORTANT]
> **Lean-checked ≠ solved.** A machine check confirms the proof of the
> statement *as written in Lean*; it does not confirm that the statement
> is the official CMI problem, and it is not peer review. Clay requires
> publication, two years, and general acceptance. Viral claims that AI
> proved **P = NP**, collapsed **BQP into P**, or broke **RSA-2048**
> (Nov 2026) are **unsubstantiated**.

```mermaid
timeline
    title 2026 — AI-assisted claims near the Millennium Problems
    Aug : Alpöge–Furman — over 2/3 of zeta zeros on the critical line (Lean)
    Sep : OpenAI — Navier–Stokes blowup, CMI (C)+(D) (Sep 8)
    Oct : OpenAI — Yang–Mills existence + ETH refutation announced (Oct 26)
    Nov : Gross group YM assessment (Nov 10)
        : Riemann Hypothesis claim, Alpöge with Claude (Nov 20)
        : VP ≠ VNP in Lean, Anthropic (Nov 23)
        : Quantum algorithms for module lattices, Anthropic (Nov 30)
```

---

## 🔬 This Lab's Own Progress (auto-updated)

> Do not edit this table by hand; it is refreshed by
> `scripts/update-dashboard.py` / the `update-dashboard.yml` Action. It
> tracks **our** attempts, not the external claims above.

<!-- DASHBOARD:BEGIN -->

| ID | Problem | Status | Active candidates | Latest attempt |
|----|---------|--------|-------------------|-----------------|
| 01 | Poincaré Conjecture | solved-2003 | — | — |
| 02 | Riemann Hypothesis | not-started | — | — |
| 03 | P vs NP | active | — | A012 (2026-07-04) |
| 04 | Yang–Mills Existence and Mass Gap | not-started | — | — |
| 05 | Navier–Stokes Existence and Smoothness | active | — | A015 (2026-12-01) |
| 06 | Hodge Conjecture | not-started | — | — |
| 07 | Birch and Swinnerton-Dyer Conjecture | not-started | — | — |

<!-- DASHBOARD:END -->

Status label definitions live in
[`docs/methodology/outcome-taxonomy.md`](docs/methodology/outcome-taxonomy.md).

| 🧪 Attempts | 🌉 Bridges | 💡 Conjectures | 📜 Candidates | ✔️ L3+ verified |
|:-:|:-:|:-:|:-:|:-:|
| **27** ([P vs NP](attempts/03-p-vs-np/) 12 · [Navier–Stokes](attempts/05-navier-stokes/) 15) | **4** ([index](bridges/_INDEX.md)) | **3** ([index](conjectures/_INDEX.md)) | **0** ([index](candidates/_INDEX.md)) | **0** (`no_formal_verification` holds) |

<sub>Counts as of 2026-12-01; see [`data/`](data/) and the [Lean ledger](formalization/ledger/) for the live state.</sub>

**Open work** — what remains for this lab:

- [x] **Navier–Stokes direction decided (2026-12-01)** — three tracks run in parallel ([status](docs/problems/05-navier-stokes/status.md)):
  - **(α)** regularity, primary: B-004/T2, milestone 1 next.
  - **audit** [A014](attempts/05-navier-stokes/A014-2026-12-01-claude-code/result.md): OpenAI's Lean statement is identical to DeepMind's third-party (C)/(D), and 16/16 scaling checks pass.
  - **(β)** unforced blowup [A015](attempts/05-navier-stokes/A015-2026-12-01-claude-code/result.md): reduced to stability of OpenAI's template, with go/no-go criterion c* < 3/2 + h.
- [ ] **Navier–Stokes** — run Comparator + nanoda on the OpenAI Lean (A014 K4); estimate c* for β (literature pass, then the CFD falsifier).
- [ ] **P vs NP** — review whether the VP ≠ VNP techniques interact with bridge [B-001 (GCT)](bridges/B-001-gct-homological-circuit.md).
- [ ] **Riemann / Yang–Mills** — candidate "humanising" or adversarial-audit projects on the released Lean artifacts (the statement-faithfulness question).
- [ ] **Hodge, BSD** — not started.
- [ ] First candidate (`PC-001`) — none has reached L1 yet.

---

## 🧭 How Work Flows Here

```mermaid
flowchart LR
    H[Hypothesis] --> A[Attempt<br/>attempts/]
    A -->|outcome label| R{Insight?}
    R -->|no| F[Failure record<br/>kept as asset]
    R -->|yes| C[Candidate<br/>candidates/]
    C --> L1[L1 self-consistency] --> L2[L2 computational] --> L3[L3 Lean]
    L3 --> L4[L4 adversarial] --> L5[L5 3+ experts] --> L6[L6 journal] --> L7[L7 two years]
    A -.-> B[Bridges / Conjectures]
    L7 --> P((CMI prize<br/>eligibility))
```

Every gate above is a decidable predicate in the
[Lean ledger](docs/methodology/lean-ledger.md): a pull request that records
a forbidden state does not build.

---

## Directory Guide

| Path | Purpose |
|------|---------|
| [`charter.md`](charter.md) | Project charter (goals, non-goals, L1–L7 verification, core principles, prize rules) |
| [`AGENTS.md`](AGENTS.md) | **Common conventions every agent must read before starting work** |
| [`CLAUDE.md`](CLAUDE.md) | Claude Code specific additional instructions |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Conventions for human contributors |
| [`docs/methodology/`](docs/methodology/) | Proof pipeline, verification protocol, failure criteria |
| [`docs/problems/`](docs/problems/) | Per-problem statements, equivalent forms, prior results, failed approaches |
| [`docs/external-claims/`](docs/external-claims/README.md) | Tracker of external (2026) AI-assisted claims, with primary links and verification status |
| [`schemas/`](schemas/) | All metadata YAML schemas (single source of truth for validation) |
| [`attempts/`](attempts/) | Per-attempt artifacts (transcripts are immutable after merge) |
| [`candidates/`](candidates/) | Formal proof candidates (lemmas, gaps, attack records) |
| [`conjectures/`](conjectures/) | Side conjectures distinct from the main problem |
| [`bridges/`](bridges/) | Inter-field bridges (e.g., Riemann ↔ random matrices) |
| [`prompts/`](prompts/) | Standard prompt library (P01–P08) |
| [`routines/`](routines/) | Claude Code standard routines (R1–R6) |
| [`scripts/`](scripts/) | Scaffolding, validation, and dashboard scripts |
| [`formalization/`](formalization/) | Lean 4 + mathlib formalization environment |
| [`formalization/ledger/`](formalization/ledger/) | The repository's plans and progress as machine-checked Lean (charter §4.7) |
| [`adversarial/`](adversarial/) | Self-refutation track (counterexample search, proof attacks) |
| [`reviews/`](reviews/) | Internal, external, and journal review records |
| [`analysis/`](analysis/) | Longitudinal meta analysis (auto-updated) |
| [`data/`](data/) | Derived data (e.g., `attempts.csv`) |

---

## Quick Start

A new contributor (human or agent) should read in this order and then
start work.

1. [`charter.md`](charter.md) — what the project pursues and what it does
   not.
2. [`AGENTS.md`](AGENTS.md) — entry rules per directory, frozen areas,
   commit and PR conventions.
3. [`docs/methodology/proof-pipeline.md`](docs/methodology/proof-pipeline.md)
   — the hypothesis → attempt → candidate → formalization → review →
   journal pipeline.
4. [`docs/methodology/verification-protocol.md`](docs/methodology/verification-protocol.md)
   — verification levels L1–L7.
5. [`docs/methodology/lean-ledger.md`](docs/methodology/lean-ledger.md) —
   how plans, attempts, claims and progress are written in Lean so that CI
   can check them.
6. [`docs/problems/_INDEX.md`](docs/problems/_INDEX.md) — which problems
   are active vs dormant.
7. Start work:
   - New attempt: `scripts/new-attempt.sh <problem-id> <model-name>`
   - Promote to candidate: `scripts/new-candidate.sh <attempt-id>`
   - New conjecture: `scripts/new-conjecture.sh <problem-id>`
   - New bridge: `scripts/new-bridge.sh <slug>`
   - After any metadata change: `python scripts/gen-ledger.py`
8. Look up [`prompts/_INDEX.md`](prompts/_INDEX.md) when you need a
   standard prompt.

---

## Language

All content authored in this repository must be in English. See
[`AGENTS.md`](AGENTS.md) §10 (Language Policy).

---

## License

See [`LICENSE`](LICENSE) (currently MIT, subject to change).

## Disclaimer and Prize

For the USD 1,000,000 Clay Mathematics Institute (CMI) prize rules, see
the "CMI Prize Rules" section of [`charter.md`](charter.md). Nothing in
this repository, by itself, automatically confers prize eligibility.
