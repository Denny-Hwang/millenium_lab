# Prompt — record of the standard prompt used

This file preserves the ID and input variables of the standard prompt
used in this attempt, plus a copy of the exact prompt sent to the
model. The prompt library lives at
[`../../prompts/_INDEX.md`](../../prompts/_INDEX.md).

---

## Standard prompt used

- Prompt ID: `P01-multi-perspective`, then `P02-bridge-discovery`
- Variant: `none`
- Input variables:
  - P01 `${HYPOTHESIS}`: "Internal (B) — unforced finite-time blowup on
    ℝ³ from smooth, rapidly decaying, divergence-free data — reduces to a
    stability property of OpenAI's forced blowup (2026), because the
    state u(t₀) of that construction is itself admissible unforced data."
  - P01 `${PANEL_DOMAINS}`: `pde-analysis`, `dynamical-systems`,
    `fluid-physics`, `numerical-analysis`, `harmonic-analysis`
  - P02 fields: `forced-blowup-constructions` ↔ `cfd-pde-rigour`
    (existing bridge B-004)

## Prerequisite-reading files

- `docs/problems/05-navier-stokes/statement.md` (and its 2026-12-01
  erratum: internal (B) ⇒ official (C)).
- `docs/problems/05-navier-stokes/status.md` (Pivot 2 = (β) via B-004 / T3).
- `bridges/B-004-cfd-pde-rigorous-turbulence-closure.md`.
- `attempts/05-navier-stokes/A014-2026-12-01-claude-code/result.md`
  (Type II scalings, K3).
- External: OpenAI NS paper §2–§3; OpenAI Euler paper abstract;
  Buckmaster statement (hypo-dissipative NS, unreleased).

## Final prompt copy

```text
Maintainer decision (2026-12-01): open the (β) track in parallel with (α).
Target: internal (B), unforced blowup on ℝ³ (implies official (C)).

P01: five-domain panel on the hypothesis. Specifically test: (i) is u(t₀)
admissible unforced data; (ii) how large is the removed force near the
singularity, in self-similar units; (iii) which known no-go theorems apply
(axisymmetric Type I exclusion, ESS/Seregin, Tao averaged-NSE barrier);
(iv) does the mechanism's own amplification make stability hopeless.

P02: relate the result to B-004 (CFD ↔ PDE rigour). Propose a numerical
experiment that could falsify the reduction cheaply.

Deliver: the reduction as a precise statement, a falsifiable
quantitative criterion, and a lemma graph with gap labels. Record the
logical shape in Ledger/Statements/NavierStokes.lean.
```
