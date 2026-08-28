# P51 — Depth-h prechallenge scaling

Date: 2026-08-27 (Asia/Shanghai)

## Classification

- **PROVED (ANALYTIC):** the universal depth-`h` clearing ideal is
  `(1-X)^(190h) R`, both for the homogeneous subfamily and for the complete
  node-wise heterogeneous family.
- **PROVED (ANALYTIC):** every nonzero universal tag has an embedding-matched
  homogeneous witness whose cleared-row norm grows at least exponentially
  with `h`.
- **OPEN / NOT TYPED HERE:** a protocol-derived honest leaf cap for arbitrary
  depth. The symbol `B_leaf^(h)` remains explicit.

## 1. Family and local input

Let

\[
R=\mathbb Z[X]/(X^{128}+1),\qquad \pi=1-X,
\]

and let `Theta` contain every triple of distinct signed-monomial challenges
from `{X^a:0 <= a < 256}`. For a nonzero local interpolation branch put

\[
\delta_{\theta,j}=-v_\pi(\lambda_{\theta,j}),
\qquad
e_\theta=\max(0,\max_j\delta_{\theta,j}).
\]

The frozen one-level valuation theorem proves

\[
\max_{\theta\in\Theta}e_\theta=190.
\]

The triple `(1,65,129)` attains 190 on its first branch: the two denominator
valuations are 64 and 128, while the numerator valuation is 2.

Let `T_h^hom` be the family of complete height-`h` trees that repeat one local
triple at every internal node. Let `T_h^het` allow an independently chosen
triple at every internal node. In both cases a global leaf weight is the
product of exactly `h` local weights.

## 2. Exact universal ideal

For the homogeneous tree associated with `theta`, the maximum path deficit is

\[
e_{T_{\theta,h}}=h e_\theta.
\]

Indeed, every path sum is at most `h e_theta`, while the complete tree contains
the path that takes a maximizing nonzero branch at every level. Therefore

\[
\bigcap_{T\in\mathcal T_h^{\rm hom}}I_T
=\bigcap_{\theta\in\Theta}(\pi)^{h e_\theta}R
=(\pi)^{190h}R.
\]

The same identity holds for the full heterogeneous family. Every path has
`h` local deficits, each at most 190, so `e_T <= 190h`; the homogeneous
attaining tree belongs to the heterogeneous family and has exponent `190h`.
Since all ideals are powers of the same prime,

\[
\boxed{
I_{{\rm pre},h}^{\rm hom}
=I_{{\rm pre},h}^{\rm het}
=(1-X)^{190h}R.
}
\]

## 3. Embedding-matched exponential lower bound

Take nonzero `Gamma in (pi)^(190h) R`. Because `N(pi)=2`,

\[
|N_{K/\mathbb Q}(\Gamma)|\ge2^{190h}.
\]

Among the 128 embeddings, some `sigma_s` therefore satisfies

\[
|\sigma_s(\Gamma)|\ge2^{190h/128}.
\]

The symmetric challenge triples cover every embedding direction. For the
triple matched to `sigma_s`, the exact local absolute row sum is

\[
g=\frac4{|1-\zeta_{256}|^2}
=\sin^{-2}(\pi/256).
\]

Repeat this triple through all `h` levels. Tensor-product factorization gives

\[
\sum_{p=1}^{3^h}|\sigma_s(\Gamma\Lambda_p(T))|
=|\sigma_s(\Gamma)|g^h.
\]

Since the universal ideal makes every cleared path integral and
`||f||_1 >= |sigma_s(f)|`,

\[
\boxed{
L_h(\Gamma):=
\sum_{p=1}^{3^h}\|\Gamma\Lambda_p(T)\|_1
\ge
\left(2^{190/128}\sin^{-2}(\pi/256)\right)^h.
}
\]

The witnessing tree is homogeneous and hence is also a member of the complete
heterogeneous family.

## 4. Symbolic prechallenge cost theorem

Let `B_leaf^(h)` denote a separately proved independent-leaf coefficient cap
for the depth-`h` protocol relation. The complete cost has a nonnegative
honest-reference term, so the universal prechallenge minimax obeys

\[
\boxed{
\mathsf V_{{\rm pre},h}
\ge B_{\rm leaf}^{(h)}
\left(2^{190/128}\sin^{-2}(\pi/256)\right)^h.
}
\]

This proves exponential growth of the algebraic obstruction. It does not
assert how `B_leaf^(h)` scales.

For `h=3`, the separately proved fixed-line cap is
`B_leaf^(3)=784`, so the theorem implies the already frozen Q50 crossing. The
published integer lower bound may retain its earlier rationally rounded
constant; this general statement does not require changing it.

## 5. Claim boundary

**NOT CLAIMED:**

- that 784 is the cap at depths other than three;
- that depth three is the first crossing depth;
- a post-realization depth-`h` graph-lattice certificate;
- a depth-`h` WEE, Fiat–Shamir/QROM, or complete PCS theorem.

Regression: `python experiments/verify_p50_p52_corollaries.py` checks the
attaining local deficit and the exponent arithmetic.
