# Analysis — The P vs NP Neighbourhood in 2026 (VP ≠ VNP, ETH, Lattices)

> **Type:** external-claim analysis and critique. **Snapshot:**
> 2026-12-01. **Problem:** [`03-p-vs-np`](../problems/03-p-vs-np/).
> Back to the [tracker](README.md).
>
> **Verdict in one line:** nobody has claimed a resolution of P vs NP.
> Three AI-produced, Lean-formalized results landed close to it. Each is
> significant in its own field, and each is routinely misreported as
> being about P vs NP.

---

## 1. Rumour control

| Viral claim (Nov 2026) | Reality |
|---|---|
| "AI proved P = NP" | No such paper or artifact exists. The nearest result, VP ≠ VNP, is a **lower bound**, which points the other way. |
| "BQP collapsed into P" | No such claim exists. The lattice result is a *quantum* algorithm, so it is evidence of quantum power, not of its collapse. |
| "RSA-2048 is broken, Bitcoin wallets are open" | No. The lattice result concerns *lattice* problems (ML-KEM / ML-DSA, asymptotically), not factoring or elliptic curves. It is described by its authors as "galactic". |

## 2. VP ≠ VNP over every field (Claude / Anthropic, 2026-11-23)

### 2.1 Claim

*"VP ≠ VNP over every field"* (Claude, Anthropic;
[paper](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf)):
every arithmetic circuit computing the m × m permanent has more than
m^{c (log m)^{1/3}} gates over any field of characteristic ≠ 2. For the
Hamiltonian cycle polynomial the bound holds over every field. The bound
also covers approximating circuits, giving VNP ⊄ closure(VP). From the
abstract: "This is the algebraic analogue of the conjecture P ≠ NP, but
it does not settle that conjecture."

### 2.2 Critique

- **Strength of the bound.** m^{c (log m)^{1/3}} is only barely
  super-polynomial. It is far from the exponential lower bounds believed
  to hold, and it is enough for VP ≠ VNP precisely because VP is defined
  by polynomial size.
- **Barriers.** Algebraic natural-proofs-style barriers (Forbes–Shpilka–
  Volk; Grochow–Kumar–Saks–Saraf) constrain *equational* lower-bound
  methods. Explaining how the proof avoids them is a key question for
  reviewers, and for our bridge [B-001 (GCT)](../../bridges/B-001-gct-homological-circuit.md).
- **Verification.** Lean formalization is in
  [`anthropics/formal-math/vp-vnp`](https://github.com/anthropics/formal-math),
  and there is an independent rebuild
  ([Horace-Maxwell/vp-vnp-lean-independent-verification](https://github.com/Horace-Maxwell/vp-vnp-lean-independent-verification)).
  The rebuild confirms the build reproduces. It does **not** confirm that
  the definitions of VP, VNP and the circuit model are the standard ones.
  That remains a human audit.

### 2.3 Why it does not give P ≠ NP

Arithmetic circuits must be correct on all field elements, while Boolean
circuits only need to be correct on {0, 1}. The known implication runs
the **other** way: Bürgisser (2000) showed that, assuming GRH, the
non-uniform version of Cook's hypothesis (NP ⊄ P/poly) implies Valiant's
hypothesis over ℂ. VP ≠ VNP is therefore the *weaker* statement. Proving
it is real progress on lower-bound technique, and it leaves P vs NP
untouched.

## 3. ETH refuted (Claude / Anthropic; separately OpenAI, 2026-10-26)

- **Claim** (Claude, *"A 2^{o(n)} time algorithm for 3-SAT"*;
  [paper](https://github.com/anthropics/formal-math/blob/main/eth/paper.pdf)):
  a deterministic algorithm counts satisfying assignments of k-CNFs in
  2^{O(min{k² n log log n/√log n, km/√log m})} steps. That is 2^{o(n)}
  for 3-SAT, so the **Exponential Time Hypothesis is false**. OpenAI
  announced an ETH refutation in its 2026-10-26 post.
- **Why it does not give P = NP.** 2^{n/√log n} is still
  super-polynomial. ETH is a much stronger hardness assumption than
  P ≠ NP, so refuting it leaves P ≠ NP fully possible.
- **Consequences.** A large body of fine-grained conditional lower
  bounds that assume ETH now lose their hypothesis. Results that rest on
  SETH or other assumptions need re-checking one by one. The 3SUM/APSP
  improvements (Alman–Vassilevska Williams,
  [arXiv:2610.06783](https://arxiv.org/abs/2610.06783)) refute the strong
  forms of the 3SUM and APSP hypotheses in the same spirit.
- **Critique.** This is the most surprising of the three to complexity
  theorists, because decades of SAT-algorithm research stalled at c^n with
  c ≈ 1.3. It therefore needs the closest audit of the formal model:
  what counts as a "step", the word size, and the input encoding in the
  Turing-machine formalization.

## 4. Quasi-polynomial quantum algorithms for module lattices (Claude / Anthropic, 2026-11-30)

- **Claim** ([lead paper](https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf),
  283 pp.): a quantum discrete-Gaussian sampler on duals of integral
  lattices, which gives quasi-polynomial quantum algorithms for
  SVP/SIVP/CVP approximation in module lattices of polylogarithmic rank
  over power-of-two cyclotomics, random search Module-LWE, and NTRU
  key recovery. In the abstract's words: "the algorithms are not
  practical for the parameter sets of ML-KEM and ML-DSA."
- **Context.** [Scott Aaronson](https://scottaaronson.blog/?p=10405)
  writes that, if it is correct, Ring- and Module-LWE "can no longer be
  considered quantumly hard in an asymptotic sense … at least, not in the
  low-rank case", and that it is "not an imminent danger to current
  encryption". The [Cryptography Incident Review Group](https://cirg.org/statements/1/)
  assesses the practical threat as nil.
- **Critique.** "Asymptotically broken, concretely safe" is uncomfortable
  for standards. Security margins for ML-KEM / ML-DSA are argued
  concretely, but their *reductions* were part of the case for adopting
  them. Expect pressure toward higher-rank or unstructured LWE variants.
  None of this bears on P vs NP or on BQP vs P.

## 5. Relevance to Millennium Lab

- [`03-p-vs-np`](../problems/03-p-vs-np/status.md) stays `active`. Our
  program is unaffected in status.
- **Bridge review.** A `survey` attempt should check whether the VP ≠
  VNP technique touches [B-001](../../bridges/B-001-gct-homological-circuit.md)
  (GCT, homological circuits) or [B-002](../../bridges/B-002-natural-proofs-sheaf-cohomology.md)
  (natural proofs and sheaf cohomology). If it evades algebraic barriers,
  how it does so is exactly the information those bridges need.
- **ETH exposure checked.** If ETH is false, every result that assumes it
  loses its hypothesis. A search of `attempts/`, `conjectures/` and
  `bridges/` on 2026-12-01 found no claim of ours that assumes ETH, so
  nothing needs retracting.

## Sources

- VP ≠ VNP paper: <https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf>
- ETH paper: <https://github.com/anthropics/formal-math/blob/main/eth/paper.pdf>
- Lattice paper: <https://github.com/anthropics/formal-math/blob/main/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf>
- formal-math repository: <https://github.com/anthropics/formal-math>
- OpenAI post (ETH, YM, Kakeya): <https://openai.com/index/building-scientific-understanding-with-academic-communities/>
- Scott Aaronson, "Now It Can Be Told": <https://scottaaronson.blog/?p=10405>
- CIRG statement: <https://cirg.org/statements/1/>
- Quantum Computing Report: <https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/>
