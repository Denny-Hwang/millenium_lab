# Analysis — The Alpöge–Claude Riemann Hypothesis Claim (2026-11-20)

> **Type:** external-claim analysis and critique (not an attempt, not a
> ledger record). **Snapshot:** 2026-12-01. **Problem:**
> [`02-riemann`](../problems/02-riemann/). Back to the
> [tracker](README.md).
>
> **Verdict in one line:** a serious claim with an unusual and
> arithmetically grounded strategy, backed by a released Lean
> development. As of the snapshot it is **unreviewed**: the central
> inequality has no human-readable proof, and the statement-faithfulness
> audit has not been published. It does **not** yet meet the CMI bar.

---

## 1. What is claimed

From the four-page announcement note ([alpo.ge/remark.pdf](https://alpo.ge/remark.pdf)):

> "I believe I have, working with Claude, discovered a proof of the
> Riemann Hypothesis. In fact, the method easily extends much further,
> resolving the so-called Generalized Riemann Hypothesis, and I expect,
> with more time, the Extended Riemann Hypothesis too. Claude and I have
> also formalized the arguments without assumptions."

- **Statement claimed:** RH for ζ(s); GRH (the note does not specify the
  family; press coverage says Dirichlet L-functions); ERH (for Dedekind
  zeta functions) only "expected".
- **Form of release:** Lean only, split into fourteen archive parts
  (`https://alpo.ge/lean.tar.gz.part01` … `part14`). The author
  deliberately withheld a natural-language write-up:
  > "It being obviously inappropriate to attempt to post some massive
  > unreadable travesty of 'slop', I decided to only present Lean."
- **Author's own epistemic status:** "presenting the world with a complete
  argument before having mastered a massive neighbourhood around its
  mathematics."

## 2. The method, as far as it can be reconstructed

Two sources: the note itself, and the working exposition
*"The Alpöge–Claude proof of the Riemann hypothesis explained for the
Riemann zeta function"* (M. O. Rubinstein, with Claude, Codex and Gemini;
working draft dated 2026-11-21, 164 pp.;
[PDF](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf)).

**Lineage.** The note calls the argument "a descendant of Stepanov's",
i.e. of the elementary auxiliary-polynomial proof of RH for curves over
finite fields. Over 𝔽_q, Stepanov's method uses a polynomial that vanishes
to high **multiplicity** at the rational points. Over ℤ there is no
direct analogue of multiplicity ("something like differentiating whole
numbers"). The proposed substitute is **chaining theta lifts**: each lift
"mimics multiplicity", and the length of the chain is √X for a
von Mangoldt sum of length X. The note says Claude suggested that
length.

**Rubinstein's five-step reading** (Part I, §I.0). The exposition frames
the proof as *Chebyshev's method run with a far better "integer"*:

1. **Zeros → primes.** RH is equivalent to G(x) ≪ x^{1/2+ε} for the
   smoothed remainder
   G(x) = Σ_{n≤x} Λ(n)(x/n − 1) − x log x + (1+γ)x.
   Because the smoothing makes the explicit formula absolutely
   convergent, a **one-sided** upper bound on **sparse long intervals**
   [Y, Y^{3/2}] is enough.
2. **Why Chebyshev stalls.** The divisibility of n! involves floor
   functions ⌊n/p^h⌋, which cap Chebyshev's method at constants rather
   than asymptotics.
3. **A divisible object without floor functions.** Derivatives of
   functions on a CM elliptic curve are divisible by inert primes p to the
   smooth exponents a/p + a/p³ + …. Subtracting a weight turns each term
   into the ramp (x/p^h − 1)₊ that G uses.
4. **Size to second order.** The comparison "divisibility ≤ size" needs
   the size through the term linear in a. That forces replacing a number
   by a linear map between lattices built from theta series, whose size
   is controlled by Chowla–Selberg and the mass formula. The resulting
   comparison is the **main inequality (M)**.
5. **Balance.** Averaging over residue classes leaves G(x) plus three
   sums twisted by quadratic characters, made small by well-chosen
   auxiliary primes. Repeating the construction m times gives competing
   errors x/m and m; m ≈ √x gives G(x) ≤ x^{1/2+ε}.

**Logical skeleton** (Rubinstein, (I.1)):

```
(M) [quoted from Lean] + Estimate B + Estimate C [proved in Part III]
   ──► Estimate A ──► G(x) ≤ x^{1/2+ε} on long intervals ──► RH
```

## 3. Critique

### 3.1 What makes the claim credible

- **It uses arithmetic, not just analysis.** A standard sanity check for
  any proposed RH proof is the Davenport–Heilbronn function, which has a
  functional equation like ζ but violates RH because it has no Euler
  product. This argument is built on divisibility (prime factorization,
  CM theory, theta lifts), which those functions lack, so it passes the
  check by design.
- **It has a function-field ancestor.** Stepanov–Bombieri proves RH for
  curves. A route that transplants that mechanism, rather than
  manipulating ζ analytically, is the kind of route many experts have
  thought RH would require.
- **The output is not too strong.** The method yields x^{1/2+ε}. That is
  consistent with the known Ω±(x^{1/2}) oscillation of the prime-counting
  error, so it does not "prove too much".
- **There is a full formal artifact.** Unlike most historical RH claims,
  a complete machine-checkable object exists.

### 3.2 Gaps and risks, ordered by severity

1. **(M) has no human proof.** Rubinstein's draft states plainly that (M)
   "is not proved here" and is "taken from the Lean development". Five
   ingredients are imported unproved: theta-kernel integrality and the
   valuation statement built on it; the inner-product formula and local
   factors; the trace-formula estimates; the Galois-cohomology bound; and
   the assembly of (M) as a mean over a family of maps. Every analytic
   step around (M) is classical. **All of the novelty, and so all of the
   risk, sits inside (M).**
2. **Statement faithfulness is unaudited in public.** Lean certifies that
   the proof proves the statement in the challenge file. The open
   question is whether that statement is RH: Mathlib's
   `RiemannHypothesis`, imported unchanged, with no redefined `riemannZeta`
   and no extra hypothesis. Press reports of a Lean FRO / Mathlib
   Initiative certification could not be traced to a primary statement
   (see the [tracker](README.md) §3.1). Until such an audit is published,
   a "Lean-certified" label is premature.
3. **Distribution and reproducibility.** The development is a fourteen-part
   tarball on a personal domain, with no version control, pinned commit,
   or archival DOI. Third-party rebuild reports (toolchain pin, axiom
   list, kernel replay as in `lean4checker` / `nanoda`) are the
   cheapest decisive checks, and none has been published.
4. **The GRH extension.** The note claims GRH follows "easily". Step 5
   relies on quadratic-character sums being small for auxiliary primes.
   For GRH, the auxiliary estimates must hold unconditionally and
   uniformly in the conductor. Any appeal to zero-free regions near s = 1
   (the Siegel-zero issue) would be circular. Rubinstein proves Estimates
   B and C "from theorems in the literature" for ζ only. The GRH case has
   no exposition.
5. **Scale versus understanding.** Secondary coverage (e.g.
   [Smithsonian](https://www.smithsonianmag.com/innovation/ai-cracked-the-riemann-hypothesis-the-most-famous-unsolved-math-problem-the-proof-is-17-million-lines-long-180989939/))
   reports the development as millions of lines long. A proof that no
   human can survey can be correct. However, Clay's rule of "general
   acceptance in the mathematics community" makes human understanding a
   **prize requirement** in addition to a scholarly preference.

### 3.3 Process and context concerns

- **Timing.** The announcement came the day after Anthropic's stock market
  debut. The author raises this himself ("There is an obvious cynical
  view, to do with the timing, but it is false"). This is not evidence
  about the mathematics. It is a reason to insist on independent checks.
- **Credit.** The note credits "Claude and I". The CMI rules award
  prizes to people. How credit for AI-produced mathematics is assigned is
  unresolved, and this claim will force the question.
- **Reception so far** (AFP via [phys.org](https://phys.org/news/2026-11-anthropic-claude-math-greatest-riddle.html)):
  enthusiasm (B. Conrey: "a monumental moment"), along with "the claim
  has not been independently verified". An independently submitted proof
  by a Stanford postdoc is mentioned but unconfirmed.

## 4. What would settle it

| Check | Owner | Status (2026-12-01) |
|---|---|---|
| Rebuild from a pinned toolchain; publish the axiom list | anyone | not published |
| Statement audit: top theorem ≡ Mathlib `RiemannHypothesis` | Lean / Mathlib maintainers | reported, primary not located |
| Human proof of (M) | Rubinstein et al., author | in progress |
| GRH exposition | author | not started (per note) |
| Refereed publication | author | not submitted |
| Two-year settling (CMI) | community | clock not started |

## 5. Relevance to Millennium Lab

- **Problem status.** [`02-riemann`](../problems/02-riemann/status.md)
  stays `not-started`. This repository has no RH attempt, and an external
  claim does not change our records.
- **Possible first attempt.** An attempt of type `survey` with P01, then
  P05 (gap finder) aimed at the dependency graph of (M) as Rubinstein's
  Part III lays it out, would fit our pipeline. It would produce
  checkable claims such as "Estimate B follows from [cited theorem]"
  without needing the full Lean development.
- **Cross-problem link.** If GRH holds, Bürgisser's GRH-conditional link
  between Valiant's and Cook's hypotheses becomes unconditional (see
  [`p-vs-np-neighbourhood-2026.md`](p-vs-np-neighbourhood-2026.md) §2.3).
  That would be a concrete bridge between `02` and `03`.

## Sources

- Announcement note: <https://alpo.ge/remark.pdf>
- Rubinstein et al. exposition (draft 2026-11-21): <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper.pdf>
- AFP / phys.org, 2026-11-20: <https://phys.org/news/2026-11-anthropic-claude-math-greatest-riddle.html>
- Nature news: <https://www.nature.com/articles/d41586-026-03812-7>
- Earlier partial result, Alpöge–Furman: <https://arxiv.org/abs/2608.13637>; Lean: <https://github.com/anthropics/formal-math> (`zeta23/`)
- Official problem (Bombieri): <https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf>
