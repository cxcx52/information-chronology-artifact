# P50 — Approximate selector tolerance and fixed-line exact-SVP selector

Date: 2026-08-27 (Asia/Shanghai)

## Classification

- **PROVED:** every nonzero graph vector within factor `4.72` of the P47
  Minkowski radius passes both the complete Q50 subtraction gate and the
  modulo-`q` unit gate.
- **PROVED:** any `alpha`-approximate SVP algorithm with `alpha <= 4.72`, when
  run on the exact realized graph lattice, returns a valid P47 tag.
- **PROVED (COMPUTABLE, FIXED LINE):** exact SVP with deterministic tie
  breaking defines a total selector on the frozen rank-128, depth-three Q50
  family.
- **OPEN (ALGORITHMIC):** no practical runtime or asymptotically polynomial-
  time selector in growing rank/depth is proved.

## 1. Frozen objects

For a realized tree `T`, graph weight `x=365`, and exact clearing ideal

\[
I_T=(1-X)^{e_T}R,
\]

P47 defines

\[
\mathcal L_{T,365}
=\{(365\Gamma,\Gamma\Lambda_1(T),\ldots,
       \Gamma\Lambda_{27}(T)):\Gamma\in I_T\}.
\]

The first block makes this graph map injective. Thus every nonzero lattice
vector has a unique nonzero tag component `Gamma` in `I_T`.

Put

\[
R_T=c_{128}D_{365}(T),
\qquad
D_{365}(T)=\operatorname{covol}(\mathcal L_{T,365})^{1/128}.
\]

For an arbitrary graph vector

\[
v=(365\Gamma,\Gamma\Lambda_1,\ldots,\Gamma\Lambda_{27}),
\]

the same norm calculation used before Minkowski gives

\[
\mathsf C_T(\Gamma)
\le K_{\rm cost}\,\|v\|_2,
\quad
K_{\rm cost}
=\sqrt{128}\sqrt{(98/365)^2+27\cdot784^2},
\]

and

\[
\|\Gamma\|_2\le \|v\|_2/365.
\]

These inequalities hold for every lattice vector; Minkowski is used only to
upper-bound the shortest-vector length.

## 2. Approximation-tolerance lemma

The directed P47 certificate proves uniformly in `T`

\[
\frac{K_{\rm cost}R_T}{\lfloor q/2\rfloor}
<r_{\rm cost}:=0.211672992482550
\]

and

\[
\frac{R_T}{365\sqrt q}
<r_{\rm unit}:=0.211100640275647.
\]

The displayed decimals are conservative upward bounds on the Arb intervals.
Exact rational multiplication gives

\[
4.72r_{\rm cost}
=0.999096524517636<1,
\]

and

\[
4.72r_{\rm unit}
=0.99639502210105384<1.
\]

Therefore every nonzero `v in L_{T,365}` satisfying

\[
\|v\|_2\le4.72R_T
\]

has

\[
\mathsf C_T(\Gamma)<\lfloor q/2\rfloor
\quad\text{and}\quad
\|\Gamma\|_2<\sqrt q.
\]

The P47 norm-divisibility lemma then implies

\[
\Gamma\bmod q\in(R/qR)^\times.
\]

This proves the `4.72` selector-tolerance lemma. Equality in the approximation
factor is allowed because both certified products are strictly below one.

The cost gate is limiting: the reciprocals of the rounded bounds are

\[
r_{\rm cost}^{-1}=4.7242682605\ldots,
\qquad
r_{\rm unit}^{-1}=4.7370770581\ldots.
\]

No factor larger than `4.72` is claimed here.

## 3. Approximate-SVP corollary

Minkowski gives

\[
\lambda_1(\mathcal L_{T,365})\le R_T.
\]

Consequently, if an algorithm returns a nonzero lattice vector with

\[
\|v\|_2\le\alpha\lambda_1(\mathcal L_{T,365}),
\qquad \alpha\le4.72,
\]

then `||v||_2 <= 4.72 R_T`, and its tag component passes both Q50 gates.
This is an implication for any such SVP algorithm, not a proof that a
polynomial-time `4.72`-approximation exists in rank 128 or asymptotically.

## 4. Fixed-line exact-SVP selector

The graph lattice has an exact integer basis. Given `T`:

1. compute the signed path deficit `e_T`;
2. use the coefficient basis
   `((1-X)^{e_T}X^i)_{0 <= i < 128}` of `I_T`;
3. multiply each basis element by every fractional path weight; integrality
   follows from the definition of `I_T`;
4. stack the coefficient vectors of the `365 Gamma` block and the 27 cleared
   path blocks.

The resulting integer matrix has rank 128 because its first block is
injective. Exact Euclidean SVP is a finite deterministic computation: take
the squared norm of any nonzero basis vector as an upper bound, enumerate the
finite set of integer coefficient vectors below that positive-definite Gram
bound, and choose a shortest vector with fixed lexicographic tie breaking.
Its tag component is nonzero and, by the preceding corollary with `alpha=1`,
passes both Q50 gates.

Hence the frozen finite family admits a deterministic computable selector.
This statement carries no practical runtime bound and no growing-parameter
PPT claim. It is stronger than bare existence but weaker than the efficient
selector required by a cryptographic extractor.

## 5. Claim boundary

**NOT CLAIMED:**

- that LLL or BKZ achieves factor `4.72` on every realized tree;
- that exact SVP is practical in rank 128;
- a polynomial-time selector as rank or depth grows;
- variable-tag WEE, Fiat–Shamir/QROM, or a complete PCS.

Regression: `python experiments/verify_p50_p52_corollaries.py`.
