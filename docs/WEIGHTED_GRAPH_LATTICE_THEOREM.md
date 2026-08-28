# Weighted graph-lattice theorem for fully heterogeneous depth three

Last updated: 2026-08-27 (Asia/Shanghai)

## Classification

> **PROVED (COMPUTER-ASSISTED, EXISTENTIAL).**
>
> For every node-wise heterogeneous depth-three tree over the fixed
> conductor-256 signed-monomial challenge family, there is a nonzero clearing
> tag in the exact realized-tree denominator ideal whose reduction modulo the
> Q50 modulus is a unit and whose complete independent-bounded-leaf
> subtraction cost is strictly below `floor(q/2)`.

> **OPEN (ALGORITHMIC).**
>
> The proof uses Minkowski's first theorem and does not give a polynomial-time
> algorithm that finds the tag from the realized tree.  Consequently this
> result does not by itself instantiate the variable-tag WEE extractor or a
> complete PCS security reduction.

The theorem is stronger than the radius-13 sparse-or-potential dichotomy as
an existence statement: it optimizes over the whole clearing ideal rather
than over the canonical sparse tag and one log-unit sufficient route.

## 1. Fixed setting and cost

Work in

\[
R=\mathbb Z[X]/(X^{128}+1),\qquad
q=2^{50}-675=1{,}125{,}899{,}906{,}841{,}949,
\]

with challenge family \(\{X^a:0\le a<256\}\).  Let \(T\) be an arbitrary
complete node-wise heterogeneous depth-three tree.  Its 27 indexed fractional
path weights are \(\Lambda_p(T)\); some indexed weights may be zero. P30
proves the exact clearing ideal

\[
I_T=\{\Gamma\in R:\Gamma\Lambda_p(T)\in R\ \forall p\}
    =(1-X)^{e_T}R.
\]

For the fixed cap-784 leaf model and honest reference cap 98, define

\[
\mathsf C_T(\Gamma)
=784\sum_{p=1}^{27}\|\Gamma\Lambda_p(T)\|_1
 +98\|\Gamma\|_1.
\]

The target is the concrete minimax statement

\[
\sup_T\inf_{\substack{0\ne\Gamma\in I_T\\
                       \Gamma\bmod q\in R_q^\times}}
\mathsf C_T(\Gamma)<\lfloor q/2\rfloor.
\tag{GL.1}
\]

## 2. Exact spectral response

Use one representative from each conjugate pair of the 128 cyclotomic
embeddings, indexed by odd \(s\in\{1,3,\ldots,127\}\).  At a leaf set
\(Q_{\rm leaf}(s)=1\).  If a node has fractional local row
\((\lambda_{v,1},\lambda_{v,2},\lambda_{v,3})\), set

\[
Q_v(s)=\sum_{j=1}^3
 |\sigma_s(\lambda_{v,j})|^2 Q_{v_j}(s).
\]

Then the root response is exactly

\[
Q_T(s)=\sum_{p=1}^{27}|\sigma_s(\Lambda_p(T))|^2.
\tag{GL.2}
\]

No coefficient triangle inequality is used in this recurrence.

## 3. Weighted graph lattice and its covolume

Fix a real weight \(x>0\) and consider the rank-128 Euclidean lattice

\[
\mathcal L_{T,x}
=\left\{
 (x\Gamma,\Gamma\Lambda_1(T),\ldots,\Gamma\Lambda_{27}(T)):
 \Gamma\in I_T
 \right\}.
\]

The map is injective.  Its domain ideal has coefficient-lattice covolume

\[
[R:(1-X)^{e_T}R]=|N(1-X)|^{e_T}=2^{e_T}.
\]

Negacyclic Parseval diagonalizes the graph map.  Each conjugate pair gives
the squared singular factor \(x^2+Q_T(s)\).  Therefore the exact rank-128
covolume is

\[
\det(\mathcal L_{T,x})
=2^{e_T}\prod_{s=1,3,\ldots,127}(x^2+Q_T(s)),
\]

and its 128th root is

\[
D_x(T)
=2^{e_T/128}
 \left(\prod_{s=1,3,\ldots,127}(x^2+Q_T(s))\right)^{1/128}.
\tag{GL.3}
\]

This corrects the exploratory phrase “covolume root equals \(8\Psi\)”.  For
the present graph it is (GL.3); no extra factor 8 occurs.

## 4. Minkowski and the complete subtraction cost

Let

\[
c_{128}=2\,\operatorname{vol}(B_2^{128})^{-1/128}
=5.6049985402858719343\ldots .
\]

Minkowski's first theorem in the 128-dimensional span of
\(\mathcal L_{T,x}\) gives a nonzero \(\Gamma\in I_T\) such that

\[
\left(
 x^2\|\Gamma\|_2^2+
 \sum_p\|\Gamma\Lambda_p(T)\|_2^2
\right)^{1/2}
\le c_{128}D_x(T).
\tag{GL.4}
\]

Applying \(\|f\|_1\le\sqrt{128}\|f\|_2\), Cauchy--Schwarz once over the
27 path blocks, and once between the tag and path terms gives

\[
\mathsf C_T(\Gamma)
\le
\sqrt{128}
\sqrt{(98/x)^2+27\cdot784^2}\;c_{128}D_x(T).
\tag{GL.5}
\]

The same vector also satisfies

\[
\|\Gamma\|_2\le c_{128}D_x(T)/x.
\tag{GL.6}
\]

## 5. The modulo-q unit gate

The integer \(q\) is prime and

\[
\operatorname{ord}_{256}(q)=64.
\]

Since \(q\nmid256\), \(\Phi_{256}\) is square-free modulo \(q\) and factors
as two irreducibles of degree 64.  Hence

\[
R/qR\simeq\mathbb F_{q^{64}}\times\mathbb F_{q^{64}}.
\]

If nonzero \(\Gamma\in R\) is not a unit modulo \(q\), its principal ideal is
divisible by a prime ideal of norm \(q^{64}\), so

\[
q^{64}\mid |N_{K/\mathbb Q}(\Gamma)|.
\tag{GL.7}
\]

Parseval and AM--GM give

\[
|N_{K/\mathbb Q}(\Gamma)|
\le\|\Gamma\|_2^{128}.
\tag{GL.8}
\]

Consequently

\[
0\ne\Gamma,\quad\|\Gamma\|_2<\sqrt q
\quad\Longrightarrow\quad
\Gamma\bmod q\in R_q^\times.
\tag{GL.9}
\]

This is a modulo-\(q\) unit conclusion.  The selected \(\Gamma\) need not be
an algebraic unit associate of a preferred generator.

## 6. Certified scalar-moment envelope

For height \(h\in\{1,2,3\}\), put \(p_h=2^{-h}\).  For exact signed deficit
\(e\), let \(M_h(e)\) upper-bound

\[
\frac1{64}\sum_s Q_T(s)^{p_h}
\]

over every height-\(h\) tree with that deficit.  For a local branch, let

\[
a_{h,\theta,j}
=\left(
 \frac1{64}\sum_s|\sigma_s(\lambda_{\theta,j})|^{4p_h}
 \right)^{1/2}.
\]

Subadditivity for \(p_h\le1\) followed by Cauchy--Schwarz gives

\[
M_h(e)
\le
\max_{\substack{\theta,e_1,e_2,e_3\\
 e=\max_j(\delta_{\theta,j}+e_j)}}
\sum_j a_{h,\theta,j}\sqrt{M_{h-1}(e_j)}.
\tag{GL.10}
\]

Zero local weights are omitted.  Exhaustive integer checks over all
\(\binom{256}{3}=2{,}763{,}520\) triples additionally verify that every
nonzero local deficit is even and every local signed maximum is at least 2.
Thus the even, nonnegative exact-deficit state space does not truncate an odd
or negative reachable state.

Enumerating unordered triples is sufficient: sorting an ordered triple only
permutes the three local branches, while (GL.10) ranges over each branch and
quantifies the three child subtrees independently.

At height three, \(p_3=1/8\).  Power-mean/subadditivity gives

\[
D_x(T)
\le
2^{e_T/128}\left(x^{1/4}+M_3(e_T)\right)^4.
\tag{GL.11}
\]

The local trigonometric magnitudes were bounded by 256-bit Arb intervals and
rounded outward to Q40 integers.  Every multiplication, division, and square
root in (GL.10) was then evaluated with upward-rounded integer arithmetic.
The exhaustive program covers all local triples and emits 282 reachable exact
depth-three deficit states.

Frozen artifacts:

- `experiments/bcs23_trig_q40_bounds.bin`, SHA-256
  `37A694EB4317A9384622FC76704A7E1F3215A36BC1A6F6CD5DF7BC6392EA6F10`;
- `experiments/bcs23_local_q40_profiles.tsv`, SHA-256
  `0C9DCCC643E570AA05DFBC8AAEF91894F9B31A83550E794229B63006435C6754`;
- `experiments/bcs23_rho13_q40_states.tsv`, SHA-256
  `C018BF5188C9D699DDC2C37C22507DF2504B5CC785031D94E07C877EBFABF636`.

The C++ generator was rebuilt from source with GCC 13.3.0 and reproduced the
state file byte-for-byte.  The run checked 2,763,520 triples, used 219,860 KB
peak RSS, and took 16.61 seconds with five OpenMP threads.  A structurally
independent NumPy implementation reproduced the 67/183/282 reachable-state
counts and the same floating-point worst state \(e=382\); it is a diagnostic
cross-check, not the directed-rounding proof.

Clang 18.1.3 was also used without OpenMP.  Its single-threaded 61.76-second
run used 219,620 KB peak RSS and produced the same state-file SHA-256.  Thus
the frozen state table is byte-identical across GCC/OpenMP and
Clang/single-thread execution.

Two further verifiers do not reuse the source DP data flow. A 320-bit Arb
program independently recomputes all 16,384 sine lower and 16,384 cosine
upper Q40 endpoints. A gap-ordered streaming C++ program reconstructs all
2,763,520 triples, proves that each maps to the frozen set of 83,810 local
profiles, and proves that every frozen profile is attained. Finally, an
inverse Bellman implementation scatters from an exact child state and
maximum-witness branch. It reconstructs the 67/183/282 state counts and emits
the frozen state file byte-for-byte in 11.51 seconds with 14,852 KB peak RSS.

This separates trig endpoint validation, local profile coverage, and global
DP recurrence from the discovery/generation implementation. Reproduction
commands are in `docs/REPRODUCTION.md`.

## 7. Fixed Q50 certificate

Take the integer graph weight

\[
x=365.
\]

The independent 256-bit Arb gate verifier applies (GL.11) to every emitted
exact deficit state and proves

\[
\max_T
\frac{
 \sqrt{128}\sqrt{(98/365)^2+27\cdot784^2}\;c_{128}D_{365}(T)
}{\lfloor q/2\rfloor}
<0.211672992482550,
\]

with worst state \(e_T=382\).  Equivalently the certified complete-cost upper
is

\[
119{,}161{,}301{,}258{,}530
<562{,}949{,}953{,}420{,}974.
\tag{GL.12}
\]

It also proves

\[
\max_T\frac{c_{128}D_{365}(T)}{365\sqrt q}
<0.211100640275647,
\]

and in absolute terms

\[
\|\Gamma\|_2
<7{,}083{,}363
<\sqrt q=33{,}554{,}431.999\ldots .
\tag{GL.13}
\]

Combining (GL.5), (GL.9), (GL.11), (GL.12), and (GL.13) proves (GL.1).

Reproduce the final gate with

```text
python experiments/verify_bcs23_weighted_graph_lattice_gate_arb.py
```

The final verifier checks the hashes of the trig, local-profile, and state
certificates before evaluating any inequality.

## 8. Claim contract

### PROVED

- the exact all-tree ideal formula used as the domain lattice;
- a directed-rounding scalar-moment upper envelope for all fully
  heterogeneous depth-three trees;
- existence, for every such tree, of a nonzero clearing tag that is a unit
  modulo Q50 and has complete subtraction cost below \(q/2\);
- positive closure of the optimized independent-bounded-leaf minimax value
  in (GL.1).

### FALSE / SUPERSEDED ROUTES

- the canonical sparse tag is not a universal Q50 selector;
- the maximum-deficit path-inverse tag is not a universal Q50 selector;
- the radius-15 sparse-or-potential dichotomy is false;
- a uniform radius-13 bound on \(\Psi(T)\) is not obtained by the scalar-moment
  relaxation.  The graph-lattice proof uses that relaxation differently.

### NOT CLAIMED / OPEN

- a polynomial-time or practically efficient algorithm for finding the
  Minkowski tag;
- that the tag is an algebraic unit associate of the canonical generator;
- variable-tag WEE extraction with a PPT extractor;
- accepting-tree probability, Fiat--Shamir, QROM, concrete Module-SIS
  hardness, or a complete PCS theorem;
- any result outside the fixed ring, challenge family, depth, cap, and Q50
  line above.
