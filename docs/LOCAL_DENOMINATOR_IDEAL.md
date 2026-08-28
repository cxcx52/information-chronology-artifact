# All-triple denominator ideals for the signed-monomial challenge family

## Result

Fix

\[
R=\mathbb Z[X]/(X^{128}+1),\qquad
C=\{X^a:0\le a<256\},\qquad \pi=1-X.
\]

For every distinct challenge triple \(\theta=(X^a,X^b,X^c)\), the
denominator ideal of the unique quadratic LF interpolation row is an explicit
power

\[
I_\theta=\pi^{e_\theta}R.
\]

Across all \(\binom{256}{3}\) triples,

\[
\boxed{\max_\theta e_\theta=190},
\qquad
\boxed{\bigcap_\theta I_\theta=\pi^{190}R}.
\]

Thus a challenge-independent ring relaxation scalar exists.  This removes the
previous “fixed homogeneous grid only” qualification at one fold.  It does
not by itself close recursive depth three.

## 1. Fractional quadratic weights

For

\[
F(T)=f_0+f_1T+f_2T^2,
\qquad
\Lambda_1(F)=f_0+f_2,
\]

and distinct \(c_1,c_2,c_3\), ordinary Lagrange interpolation over
\(K=\operatorname{Frac}(R)\) gives the unique weights

\[
\lambda_j
=\frac{1+c_kc_l}{(c_j-c_k)(c_j-c_l)},
\qquad \{j,k,l\}=\{1,2,3\},
\]

such that

\[
\sum_{j=1}^3\lambda_jF(c_j)=\Lambda_1(F).
\]

If \(c_kc_l=-1\), the corresponding numerator and weight are zero and impose
no denominator constraint.

## 2. The unique prime above two

**PROVED.**  The prime 2 is totally ramified in the 256th cyclotomic ring:

\[
(2)=(\pi)^{128}.
\]

For nonzero \(d\bmod256\), write \(d=2^vu\) with \(u\) odd.  Then

\[
1-X^d=\pi^{2^v}u_d
\]

for a unit \(u_d\in R^\times\).  One way to see the unit statement is that
the algebraic norm of \(1-X^d\) is \(2^{2^v}\), exactly the norm of
\(\pi^{2^v}\).  Therefore define

\[
d(r,s):=2^{v_2(r-s\bmod256)}
\]

for distinct exponents.  This is the exact \(\pi\)-valuation of
\(X^r-X^s\).

Likewise,

\[
1+X^{r+s}=1-X^{r+s+128}.
\]

If this element is nonzero, its valuation is

\[
n(r,s):=2^{v_2(r+s+128\bmod256)}.
\]

No odd prime occurs in these numerator or denominator ideals.

## 3. Exact ideal exponent for one triple

For branch \(j\) with complementary branches \(k,l\), put

\[
e_j(\theta)
=d(j,k)+d(j,l)-n(k,l)
\]

when \(1+c_kc_l\ne0\).  A negative value imposes no denominator, and a zero
weight imposes no constraint.  Hence

\[
\boxed{
e_\theta
=\max\bigl(0,\{e_j(\theta):1+c_kc_l\ne0\}\bigr).
}
\]

This proves

\[
I_\theta=\pi^{e_\theta}R.
\]

The statement is ideal-theoretic and does not depend on a choice of
elimination order or pseudoinverse representatives.

## 4. Symbolic maximum 190

For a fixed branch \(j\), at most one of its two challenge differences can
have valuation 128.  If one does, the other has valuation at most 64; if
neither does, both are at most 64.  Thus

\[
d(j,k)+d(j,l)\le192.
\]

When the sum is 192, all three exponents have the same parity, so the nonzero
numerator valuation is at least two.  Consequently

\[
e_j(\theta)\le190.
\]

Equality is attained, for example, by \((a,b,c)=(1,65,129)\): for branch
\(j=1\), the two denominator valuations are 64 and 128, while the numerator
valuation is two.  Therefore

\[
\max_\theta e_\theta=190.
\]

Since powers of the same principal prime are nested, their intersection is
the largest power:

\[
\bigcap_\theta I_\theta=\pi^{190}R.
\]

## 5. Exhaustive verification

`experiments/bcs23_all_triple_ring_scalar.py` enumerates all

\[
\binom{256}{3}=2{,}763{,}520
\]

unordered triples using exact integer arithmetic.  It finds 128 triples at
exponent 190 and checks every branch constraint.  The computation is a
fixed-parameter verification of the symbolic theorem, not its sole proof.

## Claim ledger

| claim | status | scope |
|---|---|---|
| formula for \(I_\theta\) | **PROVED** | every distinct triple in \(C\) |
| maximum exponent 190 | **PROVED** | symbolic bound plus attaining triple |
| all-triple intersection \(\pi^{190}R\) | **PROVED** | fixed challenge family |
| a challenge-independent ring scalar exists | **PROVED** | one-fold integrality |
| one scalar closes arbitrary recursive depth | **OPEN** | not implied by ideal membership |
