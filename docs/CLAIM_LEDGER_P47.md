# P47 final claim ledger

Last updated: 2026-08-27 (Asia/Shanghai)

| id | status | exact claim | evidence | not claimed |
|---|---|---|---|---|
| P47-A | **PROVED** | For every realized depth-three tree, the exact clearing ideal is \(I_T=(1-X)^{e_T}R\). | [LOCAL_DENOMINATOR_IDEAL.md](LOCAL_DENOMINATOR_IDEAL.md) and [FULL_PROOF_AUDIT.md](FULL_PROOF_AUDIT.md) | efficient selection or Q50 shortness |
| P47-B | **PROVED** | The weighted graph image of \(I_T\) is an injective rank-128 lattice with covolume \(2^{e_T}\prod_s(x^2+Q_T(s))\). | analytic Parseval/covolume proof in `docs/WEIGHTED_GRAPH_LATTICE_THEOREM.md` | a tag algorithm |
| P47-C | **PROVED** | Every entry of the frozen Q40 trig table is the required directed Arb endpoint. | 'verify_bcs23_trig_q40_bounds_independent.py'; 32,768 independently recomputed endpoints | correctness of the later DP by itself |
| P47-D | **PROVED** | The 83,810-profile local certificate covers all 2,763,520 triples, and every frozen profile is attained. | 'verify_bcs23_local_q40_profiles_independent.cpp' | an experimental sample or heuristic orbit count |
| P47-E | **PROVED** | The exact-deficit recurrence has 67, 183, and 282 reachable states at depths one, two, and three, and the frozen depth-three state file is reproduced byte-for-byte. | inverse witness-branch verifier; SHA-256 'C018...F636' | that the scalar envelope is tight |
| P47-F | **PROVED** | With \(x=365\), the all-state complete-cost ratio is below 0.211673 and the graph tag norm ratio to \(\sqrt q\) is below 0.211101. | 256-bit Arb final gate | measured runtime or a constructed tag |
| P47-G | **PROVED** | A nonzero graph-lattice tag satisfying the norm gate is a unit modulo Q50. | \(q\) prime; \(\operatorname{ord}_{256}(q)=64\); norm divisibility and Parseval/AM--GM | algebraic-unit status |
| P47-H | **PROVED** | The optimized all-ideal independent-bounded-leaf minimax is strictly below \(\lfloor q/2\rfloor\) for all node-wise heterogeneous depth-three trees. | P47-A through P47-G | efficient extraction, WEE, FS/QROM, concrete hardness, or full PCS |
| P47-I | **OPEN (EFFICIENCY)** | Find the promised tree-dependent tag efficiently with a comparable bound. | P50 gives a deterministic fixed-line exact-SVP selector and proves that any 4.72-approximate SVP output suffices; no practical or growing-parameter PPT guarantee is supplied | P47-H is not downgraded; exact SVP is not silently called efficient |
| P47-J | **FALSE** | The canonical sparse tag or maximum-deficit path-inverse tag is a universal selector. | exact counterexamples | all ideal elements fail |
| P47-K | **PROVED** | Combining P47-H with P29 and family-enlargement monotonicity gives a same-family full heterogeneous chronology separation: prechallenge value \(>q\), post-realization value at most \(119{,}161{,}301{,}258{,}530<q/2\). | [FULL_PROOF_AUDIT.md](FULL_PROOF_AUDIT.md) | an efficient selector, WEE, FS/QROM, or complete PCS |

## Frozen paper-facing formulation

Use:

> A computer-assisted weighted graph-lattice argument proves that every fixed
> node-wise heterogeneous depth-three tree admits a Q50-short clearing tag
> that is invertible modulo \(q\).

Immediately follow it with:

> The argument is existential: it does not provide a polynomial-time tag
> finder and therefore does not by itself instantiate variable-tag WEE or a
> complete polynomial commitment scheme.

Do not merge these two sentences into an “efficient extractor” claim.

## Post-freeze P50 addendum

**PROVED.** For the frozen graph lattice, every nonzero vector of norm at most
`4.72 c_128 D_365(T)` passes both P47 gates. Hence an SVP solution with
approximation factor at most 4.72 suffices. Exact SVP with deterministic tie
breaking therefore defines a computable selector on the fixed rank-128,
depth-three Q50 family.

**UNCHANGED OPEN BOUNDARY.** No practical runtime or asymptotically
polynomial-time selector is proved. The paper-facing phrase “no polynomial-
time tag finder” remains correct. See
[P50_SELECTOR.md](P50_SELECTOR.md).
