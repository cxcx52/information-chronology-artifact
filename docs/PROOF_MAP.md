# Proof-to-code map

This document separates the analytic theorem from the finite computation.
The code certifies the finite inequalities; the code alone is not a proof of
the algebraic reductions that make those inequalities relevant.

## Main statement

For every node-wise heterogeneous depth-three tree `T`, the target statement
is

\[
\exists\Gamma_T\in I_T\setminus\{0\}:\quad
\Gamma_T\bmod q\in(R/qR)^\times,
\qquad
\mathsf C_T(\Gamma_T)<\lfloor q/2\rfloor.
\]

Here `I_T` is the exact realized-tree clearing ideal and

\[
\mathsf C_T(\Gamma)
=784\sum_{p=1}^{27}\|\Gamma\Lambda_p(T)\|_1+98\|\Gamma\|_1.
\]

## Dependency map

| step | mathematical content | executable evidence | status |
|---|---|---|---|
| local interpolation row | unique degree-two row at each triple | formulas reimplemented in the local verifier | analytic proof required |
| local denominator valuation | only the prime `pi=1-X`; signed branch deficit | every triple reconstructed from gap coordinates | analytic + exhaustive check |
| realized ideal | maximum path deficit gives `I_T=(pi)^{e_T}R` | Bellman state uses exact deficits | analytic proof required |
| spectral response | embedding magnitudes compose through the tree | Q40 local moment profiles and three Bellman layers | finite certificate |
| graph lattice | `Gamma -> (365 Gamma, Gamma Lambda_1,...,Gamma Lambda_27)` | rank and constants checked by final gate | analytic proof required |
| covolume | determinant diagonalizes over cyclotomic embeddings | final gate consumes the certified moment upper bound | analytic proof required |
| short vector | Minkowski gives length at most `c_128 D_365(T)` | Arb computes `c_128` and all state bounds | analytic + interval arithmetic |
| cost conversion | block `l2` norm bounds complete coefficient `l1` cost | worst ratio `<0.211673` | analytic + interval arithmetic |
| unit gate | nonunit implies `q^64` divides the algebraic norm | primality/order verifier and norm ratio `<0.211101` | analytic + integer/interval checks |
| selector tolerance | any `4.72`-approximate graph vector is valid | exact rational multiplication of certified upper bounds | derived theorem |

The additional verifier `verify_submission_core_identities.py` deliberately
does not consume the frozen Bellman tables.  It independently checks the
symbolic interpolation row, enumerates the complete local signed-deficit
family from exponent gaps, and replays the Q50/lower-bound/selector integer
arithmetic.  This supplies a separate regression edge for the analytic data
that enter the finite certificate.

## Why the implementations are independent

The discovery program stores every local triple in a large vector, sorts the
profiles, and performs a target-state Bellman update.  The verification chain
changes all three data flows:

1. the trig verifier recomputes every endpoint at higher Arb precision and
   parses the frozen binary format independently;
2. the local verifier enumerates triples by two positive gaps, streams each
   profile, and checks both coverage directions against the frozen set;
3. the DP verifier scatters forward from a branch witnessing the exact
   maximum instead of reusing the discovery program's target-state loop.

The independently generated final state file must be byte-identical to the
frozen state table before the final gate is evaluated.

## P50–P52 map

### P50: selector tolerance

For every graph vector `v`, not only the Minkowski witness,

\[
\mathsf C_T(\Gamma)\le K_{\rm cost}\|v\|_2,
\qquad
\|\Gamma\|_2\le\|v\|_2/365.
\]

The finite certificate bounds both ratios at the Minkowski radius.  The
script `verify_p50_p52_corollaries.py` checks with exact rational arithmetic
that multiplication by `4.72` still leaves both ratios strictly below one.

### P51: depth scaling

The code checks the explicit local attaining branch with deficit
`64+128-2=190`.  The statement that the complete height-`h` universal ideal
is `(1-X)^(190h)R` and its embedding lower bound are analytic corollaries.
No code substitutes the depth-three leaf cap `784` at general depth.

### P52: parameterized criterion

The general criterion is an analytic theorem parameterized by coefficient-
norm compatibility, the graph-lattice covolume root, and the minimum residue
degree `f_min`.  The code checks only its Q50 specialization `n=128` and
`f_min=64`.
