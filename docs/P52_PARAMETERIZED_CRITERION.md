# P52 — Parameterized weighted graph-lattice feasibility criterion

Date: 2026-08-27 (Asia/Shanghai)

## Classification

- **PROVED:** a symbolic cost-and-unit criterion follows from any rank-`n`
  weighted graph lattice satisfying the stated coefficient-norm and algebraic-
  norm compatibility assumptions.
- **PROVED:** P47 is the specialization
  `n=128, m=27, B_leaf=784, B_hon=98, x=365, B=floor(q/2), f_min=64`.
- **NOT CLAIMED:** the coefficient constants are basis-independent for an
  arbitrary number ring.

## 1. Norm-compatible setting

Let `R=O_K` have degree and coefficient rank `n`. Fix a coefficient basis in
which

\[
\|a\|_1\le\sqrt n\,\|a\|_2
\quad\text{and}\quad
|N_{K/\mathbb Q}(a)|\le\|a\|_2^n
\tag{P52.1}
\]

for every `a in R`. These identities hold for the power basis of the
two-power cyclotomic rings used by P47, by Cauchy--Schwarz and unitary
negacyclic Parseval. They are assumptions of the parameterized statement,
not automatic facts for arbitrary integral bases.

Let a realized interpolation row have `m` path weights `Lambda_p` and exact
clearing ideal

\[
I_T=\{\Gamma\in R:\Gamma\Lambda_p\in R\ \forall p\}.
\]

For `x>0`, define the rank-`n` lattice

\[
\mathcal L_{T,x}
=\{(x\Gamma,\Gamma\Lambda_1,\ldots,\Gamma\Lambda_m):
       \Gamma\in I_T\}
\]

in its real graph span, and put

\[
D_x(T)=\operatorname{covol}(\mathcal L_{T,x})^{1/n},
\qquad
c_n=2\operatorname{vol}(B_2^n)^{-1/n}.
\]

The first block is injective, so a nonzero graph vector has nonzero tag.

## 2. Generic complete-cost gate

For coefficient caps `B_leaf` and `B_hon`, define

\[
\mathsf C_T(\Gamma)
=B_{\rm leaf}\sum_{p=1}^m\|\Gamma\Lambda_p\|_1
 +B_{\rm hon}\|\Gamma\|_1.
\]

Minkowski gives a nonzero graph vector of norm at most `c_n D_x(T)`. For any
graph vector, (P52.1), Cauchy--Schwarz over the `m` path blocks, and then over
the tag/path pair give

\[
\mathsf C_T(\Gamma)
\le
\sqrt n\sqrt{(B_{\rm hon}/x)^2+mB_{\rm leaf}^2}\,\|v\|_2.
\]

Hence some nonzero `Gamma in I_T` satisfies

\[
\boxed{
\mathsf C_T(\Gamma)
\le
\sqrt n\sqrt{(B_{\rm hon}/x)^2+mB_{\rm leaf}^2}\,
c_nD_x(T).
}
\tag{P52.2}
\]

## 3. Generic modulo-q unit gate

Let `q` be a rational prime, and write the prime-ideal factorization

\[
q\mathcal O_K=\prod_i\mathfrak q_i^{e_i},
\qquad
N(\mathfrak q_i)=q^{f_i},
\qquad
f_{\min}=\min_i f_i.
\]

If a nonzero `Gamma in R` has a nonunit reduction modulo `q` (including the
zero residue), it lies in a maximal ideal above `q`; therefore some
`mathfrak q_i` divides `(Gamma)` and

\[
q^{f_i}\mid |N_{K/\mathbb Q}(\Gamma)|.
\]

The graph norm gives

\[
\|\Gamma\|_2\le c_nD_x(T)/x.
\]

Thus (P52.1) proves the sufficient condition

\[
\boxed{
\frac{c_nD_x(T)}x<q^{f_{\min}/n}
\quad\Longrightarrow\quad
\Gamma\bmod q\in(R/qR)^\times.
}
\tag{P52.3}
\]

No splitting-field product decomposition is required for the implication;
the minimum residue degree is the parameter used by this sufficient gate.

## 4. Feasibility theorem

For a target bound `B`, if

\[
\sqrt n\sqrt{(B_{\rm hon}/x)^2+mB_{\rm leaf}^2}\,
c_nD_x(T)<B
\]

and

\[
c_nD_x(T)/x<q^{f_{\min}/n},
\]

then the realized tree admits a nonzero integral clearing tag that is a unit
modulo `q` and has complete cost below `B`.

This is an existential theorem. Replacing the Minkowski vector by an
algorithmically returned graph vector requires checking the same two
inequalities for that vector; P50 supplies the fixed-Q50 approximation
tolerance.

## 5. P47 specialization

For

\[
n=128,\quad m=27,\quad B_{\rm leaf}=784,\quad B_{\rm hon}=98,
\quad x=365,
\]

the first coefficient in (P52.2) is exactly the coefficient used by P47. For
the prime Q50 modulus,

\[
R/qR\simeq\mathbb F_{q^{64}}\times\mathbb F_{q^{64}},
\qquad f_{\min}=64,
\]

so (P52.3) becomes

\[
c_{128}D_{365}(T)/365<q^{64/128}=\sqrt q.
\]

The frozen directed certificate proves these two inequalities uniformly for
all node-wise heterogeneous depth-three trees with target
`B=floor(q/2)`. Thus P47 is precisely this criterion plus its finite uniform
upper bound on `D_365(T)`.

## 6. General-basis variant

If a different coefficient basis only provides

\[
\|a\|_1\le\kappa_{1,2}\|a\|_2,
\qquad
|N(a)|\le(\kappa_N\|a\|_2)^n,
\]

then replace `sqrt(n)` in (P52.2) by `kappa_(1,2)` and replace (P52.3) by

\[
\kappa_N c_nD_x(T)/x<q^{f_{\min}/n}.
\]

This prevents the specialized unitary-Parseval constants from being silently
exported to an unrelated number-ring basis.

## 7. Claim boundary

**NOT CLAIMED:**

- a uniform bound on `D_x(T)` outside the frozen P47 family;
- efficient construction of the Minkowski vector;
- a general Module-SIS or PCS theorem;
- basis-independent constants for arbitrary number fields.

Regression: `python experiments/verify_p50_p52_corollaries.py`.
