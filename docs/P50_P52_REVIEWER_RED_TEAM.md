# P50–P52 reviewer red-team audit

Date: 2026-08-28 (Asia/Shanghai)

## Outcome

**PROVED / AUDITED:** no new mathematical blocker was found in P50, P51, or
P52.  The three statements remain derived or structural results under their
printed quantifiers; none becomes a new headline contribution or a complete
PCS/security theorem.

The audit found one presentation-level improvement: the independent local
enumerator should state explicitly that the largest reconstructed branch
deficit is 190.  The verifier now asserts and prints that fact in addition to
the analytic upper bound and the explicit attaining triple.

## P50 — selector tolerance

### Attack 1: can a nonzero graph vector have zero tag component?

**RESOLVED.**  The first graph block is (365\Gamma).  Since the coefficient
ring is an integral domain of characteristic zero, (365\Gamma=0) implies
(\Gamma=0).  Thus every nonzero graph vector has a unique nonzero tag.

### Attack 2: does the approximation ratio apply only to the Minkowski vector?

**RESOLVED.**  The inequalities

\[
\mathsf C_T(\Gamma)\le K_{\rm cost}\|v\|_2,
\qquad
\|\Gamma\|_2\le\|v\|_2/365
\]

hold for every graph vector.  Minkowski is used only for
(\lambda_1(\mathcal L_{T,365})\le R_T).  Hence an output satisfying
(\|v\|_2\le\alpha\lambda_1) also satisfies
(\|v\|_2\le\alpha R_T), which is the direction needed by the corollary.

### Attack 3: is the factor 4.72 obtained by rounding toward the unsafe side?

**RESOLVED.**  The two decimal inputs are upward rational bounds on the
hash-bound Arb intervals.  Exact rational multiplication gives

\[
4.72r_{\rm cost}=0.999096524517636<1,
\qquad
4.72r_{\rm unit}=0.99639502210105384<1.
\]

The cost inequality is limiting.  Equality (alpha=4.72) is allowed because
both products are strict.

### Attack 4: is the claimed exact-SVP input really an integral full-rank lattice?

**RESOLVED.**  Multiplication by (\pi^{e_T}) sends the power basis of (R)
injectively to a (mathbb Z)-basis of (I_T=\pi^{e_T}R).  By the definition
of the clearing ideal, every product
(\pi^{e_T}X^i\Lambda_p(T)) is integral.  Stacking the integer coefficient
vectors of the 365-tag block and 27 path blocks gives an integer rank-128
basis; the first block proves rank.

The positive-definite integral Gram form has finitely many lattice points
under any nonzero basis-vector norm.  Exhaustion with deterministic tie
breaking therefore defines a total exact selector.  No polynomial-time or
practical-runtime claim follows.

### Attack 5: does the unit gate cover a tag congruent to zero modulo (q)?

**RESOLVED.**  Any nonzero (\Gamma\in R) whose reduction is a nonunit,
including the zero residue, lies in a prime ideal above (q).  In the fixed
line this forces (q^{64}\mid |N(\Gamma)|).  The strict bound
(\|\Gamma\|_2<\sqrt q), together with
(|N(\Gamma)|\le\|\Gamma\|_2^{128}), contradicts this divisibility.

## P51 — depth-(h) scaling

### Attack 6: does a homogeneous height-(h) tree really attain (he_\theta)?

**RESOLVED.**  Every root-to-leaf path has (h) local branches, so its
deficit is at most (he_\theta).  Completeness of the ternary tree supplies
the path selecting a maximizing nonzero local branch at every level, giving
equality.  This does not assume that different branches maximize
simultaneously.

### Attack 7: is the full heterogeneous intersection larger than
((\pi)^{190h})?

**RESOLVED.**  Every heterogeneous path has at most (h) contributions, each
at most 190, so (e_T\le190h).  The homogeneous tree repeating the explicit
attaining triple is a member of the heterogeneous family and has exponent
exactly (190h).  Intersecting powers of the same prime takes the maximum
exponent, hence the intersection is exactly ((\pi)^{190h}R).

The independent all-triple verifier now additionally asserts
`maximum_local_deficit=190`; the analytic proof and attaining branch remain
the theorem justification.

### Attack 8: are the large embedding and the bad tree chosen under compatible
quantifiers?

**RESOLVED.**  The tag is universal and therefore belongs to every realized
ideal.  After the tag is fixed, its algebraic norm selects an embedding with
large magnitude; the symmetric-triple covering lemma then selects a
homogeneous tree matched to that same embedding.  This is the required

\[
\forall\Gamma\in I_{{\rm pre},h}\setminus\{0\}\
\exists T\in\mathcal T_h^{\rm hom}
\]

order.  Tensor factorization gives the (g^h) row sum.  The honest leaf cap
(B_{\rm leaf}^{(h)}) remains symbolic, so the depth-three value 784 is not
exported to general depth.

## P52 — parameterized graph-lattice criterion

### Attack 9: is the complete-cost coefficient missing a block factor?

**RESOLVED.**  Coefficient (\ell_1\)-to-(\ell_2) conversion contributes
(\sqrt n).  Cauchy--Schwarz over (m) path blocks contributes
(\sqrt m B_{\rm leaf}), and the tag/path pair produces

\[
\sqrt n\sqrt{(B_{\rm hon}/x)^2+mB_{\rm leaf}^2}.
\]

There is no additional factor (m) or (x).

### Attack 10: is the Minkowski constant correctly normalized?

**RESOLVED.**  In the rank-(n) real graph span, Minkowski's convex-body
theorem applied to the Euclidean ball gives

\[
\lambda_1\le
2\operatorname{vol}(B_2^n)^{-1/n}
\operatorname{covol}(\mathcal L)^{1/n}
=c_nD_x(T).
\]

The graph span, rather than the ambient block dimension, is the relevant
dimension.

### Attack 11: does the residue-degree argument need a split algebra or miss
ramification?

**RESOLVED.**  If nonzero (\Gamma) has nonunit reduction, some prime above
(q) divides ((\Gamma)); its ideal norm (q^{f_i}) divides the absolute
algebraic norm.  Thus (f_{\min}) alone supplies the sufficient gate.  The
main statement assumes an unramified rational prime, which safely covers the
fixed odd Q50 prime; no product-field decomposition is needed for the
implication.

### Attack 12: are the power-basis norm constants silently exported?

**RESOLVED.**  The parameterized theorem states the norm-compatible-basis
assumptions.  Its general-basis form explicitly replaces (\sqrt n) by
(\kappa_{1,2}) and adds (\kappa_N) to the unit gate.  The specialization
(\kappa_{1,2}=\sqrt{128}), (\kappa_N=1) is confined to the unitary
two-power cyclotomic power basis.

## Final claim contract

- **PROVED:** fixed-Q50 factor-4.72 selector tolerance.
- **PROVED / COMPUTABLE:** deterministic fixed-rank exact-SVP selector.
- **PROVED:** universal prechallenge exponent (190h) and symbolic depth
  lower bound.
- **PROVED:** parameterized graph-lattice cost/unit criterion under its basis
  hypotheses.
- **OPEN:** a practical or growing-parameter polynomial-time factor-4.72
  selector.
- **NOT IMPLIED:** complete PCS, concrete Module-SIS security, Fiat--Shamir,
  or QROM closure.
