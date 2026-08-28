# Full heterogeneous chronology separation: proof audit

Last updated: 2026-08-27 (Asia/Shanghai)

## Audit target

This file checks only the proof claims needed for the proposed full-family
rewrite. It does not decide what material to delete, move, or shorten, and it
does not edit or compile LaTeX.

The target statement is

\[
\mathsf V_{\rm lin}(\Pi_{\rm pre}^{\rm het})>q,
\qquad
\mathsf V_{\rm lin}(\Pi_{\rm post}^{\rm het})
\le119{,}161{,}301{,}258{,}530
<\left\lfloor q/2\right\rfloor ,
\tag{FA.1}
\]

for the complete node-wise heterogeneous depth-three tree family, with

\[
R=\mathbb Z[X]/(X^{128}+1),\qquad
q=2^{50}-675,
\]

source-central-scalar \(R\)-linear extraction, a full-\(K\)-rank square
evaluation system, and independent coefficient boxes of radii 784 and 98.

## Final verdict

> **PROVED — FULL HETEROGENEOUS EXISTENTIAL MINIMAX SEPARATION IN THE
> DECLARED LINEAR INDEPENDENT-BOX MODEL.**

No fatal algebraic or numerical gap was found in the chain supporting
(FA.1). One small logical lemma must be stated explicitly in the manuscript:
monotonicity when the underlying tree family is enlarged. The existing
partition-refinement lemma alone does not state this because it fixes the
underlying family. The required family-monotonicity lemma is proved below.

The post-realization side remains existential. No polynomial-time map
\(T\mapsto\Gamma_T\) follows from Minkowski's theorem.

## 1. Cap audit

**PROVED FOR THE FIXED SPECIALIZATION.** A canonical 50-bit representative
below \(q=2^{50}-675\) has Hamming weight at most 49: the unique 50-bit word
of weight 50 is \(2^{50}-1>q\). The bound 49 is attained, for example, by
\(2^{50}-1-2^{10}<q\).

The folded source coordinate is the sum of two such digit-table values, one
multiplied by a signed monomial. Signed-monomial multiplication is a signed
coefficient permutation, so the exact uniform cap is \(2\cdot49=98\).
Evaluating the resulting trivariate coefficient polynomial has eight
signed-monomial terms, giving \(8\cdot98=784\). Choosing all relevant
challenges as one and aligned supported entries attains the bound. Thus 784
is the minimum uniform honest leaf cap for this fixed specialization, while
98 is the honest-reference cap used in the subtraction ledger.

These are specialized caps, not the printed generic BCS23 cap.

## 2. Representation before minimax

### Claim

For an invertible square evaluation operator \(E_T\), any universally correct
source-central-scalar \(R\)-linear map

\[
F_T:(R^d)^{27}\longrightarrow R^d
\]

with output tag \(\Gamma\in R\) is forced to be

\[
F_T(w)=\sum_{p=1}^{27}\Gamma\Lambda_p(T)w_p,
\qquad
\Lambda(T)=\tau_TE_T^{-1}.
\]

### Audit

**PROVED.** Decomposing \(F_T\) into arbitrary block endomorphisms and
extending scalars to \(K=\operatorname{Frac}(R)\) gives

\[
(F_{T,1}^K,\ldots,F_{T,27}^K)E_T
=\Gamma\tau_T\otimes\operatorname{Id}.
\]

Right multiplication by \(E_T^{-1}\) forces
\(F_{T,p}^K=\Gamma\Lambda_p(T)\operatorname{Id}\). Since
\(F_{T,p}(R^d)\subseteq R^d\), evaluation on a standard basis vector forces
\(\Gamma\Lambda_p(T)\in R\).

For a node-wise heterogeneous tree, \(E_T\) is a product of block-diagonal
local Vandermonde matrices and coordinate permutations. Every local triple
has distinct challenges, so every factor is invertible over \(K\).

**NOT CLAIMED:** nonlinear maps, matrix-valued tags, rectangular or
overdetermined evaluation systems, torsion modules, or correctness only on a
proper non-full-rank authenticated domain.

## 3. Exact independent-box norm and minimax

For a fixed tree and tag define

\[
\mathsf C_T(\Gamma)
=784\sum_{p=1}^{27}\|\Gamma\Lambda_p(T)\|_1
+98\|\Gamma\|_1.
\tag{FA.2}
\]

Negacyclic multiplication by \(a\in R\) has exact induced
\(\ell_\infty\)-operator norm \(\|a\|_1\). The 27 leaf blocks and the honest
reference block are independently selectable, so their row-aligned witnesses
can be chosen simultaneously. Therefore (FA.2) is the exact complete
subtraction norm in the declared box model.

For an information partition \(\Pi\) of a finite tree family \(\mathcal T\),

\[
\mathsf V_{\rm lin}(\Pi)
=
\max_{C\in\Pi}
\inf_{\Gamma\in U_q\cap\bigcap_{T\in C}I_T}
\sup_{T\in C}\mathsf C_T(\Gamma).
\tag{FA.3}
\]

P45 supplies the necessity edge into this minimax. Integrality forces
\(\Gamma\in I_T\), cancellation for every residue forces
\(\Gamma\in U_q\), and (FA.2) is exact. Thus (FA.3) is an iff criterion for
this linear universal-box certificate, not a definition by feasibility.

## 4. Family-enlargement monotonicity

### Lemma

Let \(\mathcal S\subseteq\mathcal T\), and let the prechallenge policy on each
family contain one cell. Then

\[
\mathsf V_{\rm lin}(\{\mathcal T\})
\ge
\mathsf V_{\rm lin}(\{\mathcal S\}).
\tag{FA.4}
\]

### Proof

Put

\[
A_{\mathcal F}
=U_q\cap\bigcap_{T\in\mathcal F}I_T.
\]

Since \(\mathcal S\subseteq\mathcal T\),
\(A_{\mathcal T}\subseteq A_{\mathcal S}\). For every
\(\Gamma\in A_{\mathcal T}\),

\[
\sup_{T\in\mathcal T}\mathsf C_T(\Gamma)
\ge
\sup_{T\in\mathcal S}\mathsf C_T(\Gamma).
\]

Taking the infimum first over the smaller set \(A_{\mathcal T}\), then
enlarging it to \(A_{\mathcal S}\), proves (FA.4). If
\(A_{\mathcal T}\) is empty, the left side is \(+\infty\) and the conclusion
still holds.

This lemma is separate from partition-refinement monotonicity, although both
express the same order-of-information intuition.

## 5. Prechallenge lower bound on the full heterogeneous family

Let \(\mathcal T_{\rm hom}\subseteq\mathcal T_{\rm het}\) be the homogeneous
subfamily. P29 proves that a tag serving every homogeneous tree lies in
\((1-X)^{570}R\). For every nonzero such tag, an embedding-matched homogeneous
symmetric tree gives

\[
\sum_p\|\Gamma\Lambda_p(T)\|_1
\ge4{,}673{,}173{,}762{,}438,
\]

and hence

\[
\mathsf C_T(\Gamma)
\ge784\cdot4{,}673{,}173{,}762{,}438
=3{,}663{,}768{,}229{,}751{,}392
>q.
\tag{FA.5}
\]

The nonnegative reference term was not needed. Applying (FA.4) gives

\[
\boxed{
\mathsf V_{\rm lin}(\Pi_{\rm pre}^{\rm het})
\ge3{,}663{,}768{,}229{,}751{,}392>q.
}
\tag{FA.6}
\]

**PROVED.** The witness is a member of the same fully heterogeneous family,
not a different challenge family or extractor class.

## 6. Exact realized-tree clearing ideal

For a nonzero local branch weight let

\[
\delta_{v,j}=-v_\pi(\lambda_{v,j}),\qquad \pi=1-X.
\]

Every nonzero challenge difference and numerator is a power of \(\pi\) times
a cyclotomic unit. Thus \(\pi\) is the only denominator prime. For a nonzero
leaf path \(p\),

\[
-v_\pi(\Lambda_p(T))
=\sum_{(v,j)\in p}\delta_{v,j}.
\]

Therefore

\[
e_T
=
\max\left(
0,\max_{p:\Lambda_p(T)\ne0}
\sum_{(v,j)\in p}\delta_{v,j}
\right)
\]

and the exact clearing ideal is

\[
\boxed{I_T=(1-X)^{e_T}R.}
\tag{FA.7}
\]

Zero local weights impose no constraint. Negative local deficits must remain
signed until the final path maximum; clipping them at intermediate nodes is
not exact.

## 7. Weighted graph lattice

For \(x>0\), define

\[
\mathcal L_{T,x}
=
\{(x\Gamma,\Gamma\Lambda_1(T),\ldots,\Gamma\Lambda_{27}(T)):
\Gamma\in I_T\}.
\tag{FA.8}
\]

The first block makes the graph map injective, so this is a rank-128 lattice
in its 128-dimensional real span, although its ambient space has
\(28\cdot128\) coordinates.

The coefficient-lattice covolume of \(I_T\) is \(2^{e_T}\). Simultaneous
unitary negacyclic Fourier diagonalization gives eigenvalues

\[
x^2+Q_T(s),\qquad
Q_T(s)=\sum_p|\sigma_s(\Lambda_p(T))|^2.
\]

Taking the square root of the 128-embedding Gram determinant and pairing
complex conjugates gives the exact covolume

\[
\boxed{
\det(\mathcal L_{T,x})
=2^{e_T}\prod_{s=1,3,\ldots,127}(x^2+Q_T(s)).
}
\tag{FA.9}
\]

There is no extra factor \(8\) in (FA.9).

## 8. Minkowski cost and unit gates

Let

\[
c_{128}=2\,\operatorname{vol}(B_2^{128})^{-1/128}.
\]

Minkowski's first theorem in the rank-128 span supplies nonzero
\(\Gamma\in I_T\) with graph norm at most
\(c_{128}\det(\mathcal L_{T,x})^{1/128}\). One
\(\ell_2\)-to-\(\ell_1\) conversion and Cauchy--Schwarz give

\[
\mathsf C_T(\Gamma)
\le
\sqrt{128}
\sqrt{(98/x)^2+27\cdot784^2}\,
c_{128}D_x(T),
\tag{FA.10}
\]

where \(D_x(T)=\det(\mathcal L_{T,x})^{1/128}\). The same vector satisfies

\[
\|\Gamma\|_2\le c_{128}D_x(T)/x.
\tag{FA.11}
\]

The modulus \(q\) is prime and \(\operatorname{ord}_{256}(q)=64\). Besides
the library-level check in the final Arb gate, the elementary verifier
`experiments/verify_q50_prime_order.py` reconstructs the complete
factorization of \(q-1\), applies Lucas's criterion with base 2, and computes
the order modulo 256 directly. Therefore

\[
R/qR\simeq\mathbb F_{q^{64}}\times\mathbb F_{q^{64}}.
\]

A nonzero nonunit \(\Gamma\bmod q\) forces \(q^{64}\mid N(\Gamma)\).
Parseval and AM--GM give

\[
|N(\Gamma)|\le\|\Gamma\|_2^{128}.
\]

Hence

\[
0\ne\Gamma,\quad\|\Gamma\|_2<\sqrt q
\Longrightarrow
\Gamma\bmod q\in(R/qR)^\times.
\tag{FA.12}
\]

## 9. Uniform finite certificate

At a node,

\[
Q_v(s)=\sum_j|\sigma_s(\lambda_{v,j})|^2Q_{v_j}(s).
\]

For height \(h\), \(p_h=2^{-h}\), and exact deficit \(e\), the frozen DP
upper-bounds

\[
\frac1{64}\sum_sQ_T(s)^{p_h}
\]

using

\[
M_h(e)
\le
\max_{\substack{\theta,e_1,e_2,e_3\\
e=\max_j(\delta_{\theta,j}+e_j)}}
\sum_j
\left(
\frac1{64}\sum_s|\sigma_s(\lambda_{\theta,j})|^{4p_h}
\right)^{1/2}
\sqrt{M_{h-1}(e_j)}.
\tag{FA.13}
\]

Subadditivity for \(p_h\le1\) and Cauchy--Schwarz prove (FA.13). At height
three,

\[
D_x(T)
\le
2^{e_T/128}\bigl(x^{1/4}+M_3(e_T)\bigr)^4.
\tag{FA.14}
\]

The certificate is exhaustive rather than sampled:

- 32,768 directed trigonometric endpoints were independently recomputed with
  320-bit Arb;
- all 2,763,520 triples were independently reconstructed and mapped onto
  exactly 83,810 attained local profiles;
- an inverse witness-branch Bellman implementation independently reproduced
  the 67/183/282 exact states and the frozen state-file SHA-256;
- the final 256-bit Arb gate verifies every one of the 282 depth-three states.

The independent rerun on 2026-08-27 again produced the frozen state SHA-256

\[
\texttt{C018BF5188C9D699DDC2C37C22507DF2504B5CC785031D94E07C877EBFABF636}.
\]

With \(x=365\), the gate proves

\[
\mathsf C_T(\Gamma)
\le119{,}161{,}301{,}258{,}530
<562{,}949{,}953{,}420{,}974
=\lfloor q/2\rfloor
\tag{FA.15}
\]

and

\[
\|\Gamma\|_2<7{,}083{,}363<\sqrt q.
\tag{FA.16}
\]

Combining (FA.12), (FA.15), and the discrete post-realization partition gives

\[
\boxed{
\mathsf V_{\rm lin}(\Pi_{\rm post}^{\rm het})
\le119{,}161{,}301{,}258{,}530
<\lfloor q/2\rfloor.
}
\tag{FA.17}
\]

## 10. Combined theorem

Equations (FA.6) and (FA.17) establish

\[
\boxed{
\mathsf V_{\rm lin}(\Pi_{\rm pre}^{\rm het})>q,
\qquad
\mathsf V_{\rm lin}(\Pi_{\rm post}^{\rm het})
\le119{,}161{,}301{,}258{,}530
<\lfloor q/2\rfloor.
}
\]

The two sides use the same ring, modulus, complete node-wise heterogeneous
tree family, challenge family, target functional, linear extractor class, and
input caps. The changed resource is the realized-tree information available
when the scalar tag is selected.

## 11. Constructive complements

These are valid but are not premises of the post-realization P47 existence
bound:

| result | evidence status | certified complete cost |
|---|---|---:|
| all homogeneous trees, explicit rule-or-repair | **EXACT EXHAUSTIVE** | \(562{,}817{,}163{,}182{,}848\) |
| worst certified homogeneous triple, independent exact global row | **PROVED FOR THAT INSTANCE** | \(344{,}001{,}567{,}526{,}400\) |
| all level-homogeneous trees, product of certified local constants | **PROVED** | \(562{,}817{,}753{,}976{,}240\) |

The homogeneous number is the worst upper produced by the explicit rule, not
the exact minimax and not the exact global row maximum.

## 12. Required claim corrections

1. State family-enlargement monotonicity explicitly before lifting the
   homogeneous lower witness to \(\mathcal T_{\rm het}\).
2. Label the P47 number **PROVED (COMPUTER-ASSISTED, EXISTENTIAL)**, not
   **MEASURED**, **EXACT MINIMAX**, or **CONSTRUCTED TAG**.
3. Keep the independent-bounded-input qualifier on both the pre and post
   sides.
4. Keep source-central-scalar, \(R\)-linear, square-evaluation, full-rank,
   depth-three, and fixed challenge-family qualifiers.
5. Do not promote P47 to an efficient extractor, variable-tag WEE,
   Fiat--Shamir/QROM security, concrete Module-SIS hardness, or a complete PCS.
6. Older files that say the fully heterogeneous existential value is open are
   historical and are superseded by P47. The efficient tag-finding problem
   remains open.

## Final audit classification

> **FULL HETEROGENEOUS CHRONOLOGY SEPARATION PROOF — CLOSED.**

> **EFFICIENT FULL HETEROGENEOUS TAG SELECTION — OPEN.**

> **CRYPTOGRAPHIC WEE / FS / QROM / COMPLETE PCS CONSEQUENCES — OPEN.**
