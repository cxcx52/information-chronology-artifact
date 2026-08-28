# P50–P52 proof audit

Date: 2026-08-27 (Asia/Shanghai)

## Result

The three proposed mathematical enhancements close, with one necessary scope
correction to the parameterized theorem. No manuscript LaTeX was edited.

## Gate A — 4.72 selector tolerance

**PROVED.** The key point is that the P47 cost and tag-norm inequalities hold
for every graph vector, not only for the vector whose existence is asserted by
Minkowski. The graph map is injective, so a nonzero approximate-SVP output has
a unique nonzero integral tag. Multiplying the directed certificate's rounded-
up ratios by `4.72` gives, in exact rational arithmetic,

```text
4.72 * r_cost < 0.999096524517636 < 1
4.72 * r_unit < 0.996395022101054 < 1.
```

Thus one and the same approximate graph vector passes cost and unit gates.
The cost inequality is limiting. The claim is valid for approximation factor
at most 4.72; no existence of a polynomial-time 4.72-SVP approximation is
asserted.

## Gate B — fixed-line exact SVP

**PROVED (COMPUTABLE, NOT EFFICIENCY-CLAIMED).** The exact ideal basis and
cleared path products give an integer basis of a rank-128 graph lattice. A
deterministic exact-SVP enumeration with fixed tie breaking returns a shortest
nonzero vector, so Gate A applies with factor one. This defines a total
selector on the frozen finite Q50 family.

This does not establish a practical rank-128 solver, a uniform PPT algorithm
as rank/depth grow, or the extractor runtime required by WEE. The safe wording
is `deterministic computable selector on the fixed line`, not `efficient
selector`.

## Gate C — depth-h prechallenge scaling

**PROVED (ANALYTIC).** Full enumeration independently reconfirms that all
2,763,520 local triples have exponent at most 190 and that 128 triples attain
190. A complete height-`h` path contains `h` local factors. The repeated
attaining branch proves necessity, hence both the homogeneous universal ideal
and the full heterogeneous universal ideal are exactly `(1-X)^(190h)R`.

The norm/embedding argument and symmetric-triple cover tensorize without a
new computation. The exact cleared-row lower factor is

\[
\left(2^{190/128}\sin^{-2}(\pi/256)\right)^h.
\]

The leaf cap remains `B_leaf^(h)`. The audit specifically rejects exporting
the depth-three value 784 to arbitrary depth or claiming that depth three is
the first threshold crossing.

## Gate D — parameterized graph-lattice criterion

**PROVED WITH SCOPE CORRECTION.** The proposed symbolic cost formula and
residue-degree unit gate are correct once the coefficient embedding is typed.
The factors `sqrt(n)` and

\[
|N(a)|\le\|a\|_2^n
\]

are not basis-independent statements for an arbitrary number ring. P52
therefore states a norm-compatible rank-`n` criterion and gives a version with
explicit distortion constants for other bases. The current two-power
cyclotomic coefficient basis has the required constants exactly.

For Q50, `f_min=64` and `n=128`, so the generic unit threshold specializes to
`sqrt(q)`, exactly matching P47.

## Verification evidence

- `python experiments/verify_p50_p52_corollaries.py` — exact rational
  tolerance, attaining deficit, exponent arithmetic, and Q50 residue-degree
  specialization: **PASS**.
- `python experiments/bcs23_all_triple_ring_scalar.py` — all 2,763,520 triples,
  maximum local exponent 190, 128 attaining triples: **PASS**.
- `python experiments/bcs23_common_ideal_embedding_lower_bound.py` — 128
  embeddings, 64-triple cover, rational depth-three lower comparisons:
  **PASS**.
- `python experiments/verify_q50_prime_order.py` — Q50 Lucas certificate and
  residue degree 64: **PASS**.

## Remaining algorithmic question

The existential P47 statement is now accompanied by a fixed-line exact-SVP
selector and a 4.72 approximation tolerance. The remaining publication-
relevant algorithmic question is narrower:

> Is there a practical or growing-parameter polynomial-time method that
> constructs a graph vector within factor 4.72 for every realized tree?

The optional LLL/BKZ pilot may provide empirical evidence, but it cannot prove
this statement and was not needed for P50–P52.
