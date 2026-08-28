# Information-chronology separation for depth-three linear extraction

Last updated: 2026-08-24 (Asia/Shanghai)

## Classification

> **PROVED — MATCHING PRECHALLENGE VERSUS POST-REALIZATION SEPARATION ON THE
> SAME HOMOGENEOUS DEPTH-THREE LINEAR EXTRACTOR CLASS.**

> **PROVED — EXACT INFORMATION-PARTITION MINIMAX CRITERION FOR ALL
> UNIVERSALLY CORRECT CENTRAL-SCALAR \(R\)-LINEAR LEAF EXTRACTORS ON THE
> DECLARED SQUARE EVALUATION SYSTEM AND BOUNDED-LEAF DOMAIN.**

**P47/P48 OVERRIDE.** The homogeneous theorem below remains correct, but it is
now a strict subtheorem. P47 closes the post-realization value for every
node-wise heterogeneous depth-three tree, and family-enlargement monotonicity
lifts the homogeneous prechallenge lower witness to the same complete
heterogeneous family. The resulting full-family statement is

\[
\mathsf V_{\rm lin}(\Pi_{\rm pre}^{\rm het})>q,
\qquad
\mathsf V_{\rm lin}(\Pi_{\rm post}^{\rm het})
\le119{,}161{,}301{,}258{,}530<\lfloor q/2\rfloor.
\]

The proof and scope audit are in
[FULL_PROOF_AUDIT.md](FULL_PROOF_AUDIT.md). The post theorem is
computer-assisted and existential; efficient tag finding remains open.

The theorem compares the same challenge family, homogeneous 27-point grids,
fractional interpolation row, target functional, leaf bounds, ring, and
modulus. The only changed quantifier is when the clearing tag may depend on
the realized challenge triple.

It is not a lower bound for nonlinear extractors, endomorphism-valued tags,
overdetermined grids, non-full-rank authenticated restricted leaf sets, or
polynomial commitments in general.

## 1. Fixed algebraic model

Let

\[
R=\mathbb Z[X]/(X^{128}+1),\qquad
K=\operatorname{Frac}(R),\qquad
q=2^{50}-675.
\]

The challenge family is

\[
\mathcal C=\{X^j:0\le j<256\},
\]

and \(\Theta\) is the set of all
\(\binom{256}{3}=2{,}763{,}520\) unordered distinct triples.

For \(\theta\in\Theta\), let \(T_\theta\) be the complete depth-three
homogeneous tree that uses \(\theta\) at every internal node. Let

\[
\Lambda(T_\theta)=(\Lambda_p(T_\theta))_{p\in[3]^3}\in K^{27}
\]

be the unique fractional row for the fixed degree-\((2,2,2)\) target
functional on the corresponding 27-point square grid.

For a global tag \(\Gamma\in R\), define

\[
I_{T_\theta}
=\{\Gamma\in R:
  \Gamma\Lambda_p(T_\theta)\in R\ \text{for every }p\}.
\tag{1}
\]

Let \(U_q\subset R\) denote the elements whose residues are units in
\(R/qR\).

## 2. Exact fixed-tree linear criterion

Let \(M=R^d\), \(d\ge1\), let \(E_T\in R^{27\times27}\) be the square
evaluation matrix, and let \(\tau_T\in R^{1\times27}\) be the target
functional, so that

\[
\Lambda(T)=\tau_TE_T^{-1}.
\]

Initially allow an arbitrary \(R\)-linear leaf extractor

\[
F_T:M^{27}\to M
\]

with central scalar tag \(\Gamma\in R\). Require universal relaxed correctness
on a coefficient domain whose image spans \(K\otimes_RM^{27}\):

\[
F_T\bigl((E_T\otimes\operatorname{Id}_M)x\bigr)
=
\Gamma(\tau_T\otimes\operatorname{Id}_M)x.
\tag{2a}
\]

### Lemma 0 (linear representation)

Every map satisfying (2a) is forced to have the form

\[
\mathcal E_{T,\Gamma}(w)
=\sum_{p=1}^{27}\Gamma\Lambda_p(T)w_p.
\tag{2}
\]

Moreover, it maps \(M^{27}\) into \(M\) exactly when
\(\Gamma\Lambda_p(T)\in R\) for every \(p\), equivalently
\(\Gamma\in I_T\).

### Proof

Write \(F_T(w)=\sum_pF_{T,p}(w_p)\), allowing each block to be an arbitrary
element of \(\operatorname{End}_R(M)\). Equation (2a) gives

\[
(F_{T,1},\ldots,F_{T,27})E_T
=
\Gamma\tau_T\otimes\operatorname{Id}_M.
\]

After scalar extension to \(K\), multiply by \(E_T^{-1}\). This forces

\[
F_{T,p}^K
=
\Gamma\Lambda_p(T)\operatorname{Id}_{K^d}.
\]

Since \(F_{T,p}\) preserves \(R^d\), applying it to one standard basis vector
shows \(\Gamma\Lambda_p(T)\in R\). The converse follows by substitution.

Thus direct-global weighting is a representation-theorem conclusion for the
central-scalar linear class, not an assumed implementation. Arbitrary
elimination order, block-coordinate mixing, and linear preprocessing are
covered. The fully typed proof, including heterogeneous-tree invertibility,
is mapped in [PROOF_MAP.md](PROOF_MAP.md) and proved in the manuscript
representation appendix.

The 27 leaves are independently selectable coefficient-\(\ell_\infty\)
bounded ring vectors. The honest reference opening is independently bounded.
Use the fixed specialized caps

\[
B_{\rm leaf}=784,\qquad B_{\rm hon}=98.
\]

Define

\[
L_T(\Gamma)
=\sum_p\|\Gamma\Lambda_p(T)\|_1
\tag{3}
\]

and the universal-box subtraction cost

\[
\mathsf C_T(\Gamma)
=784L_T(\Gamma)+98\|\Gamma\|_1.
\tag{4}
\]

### Theorem 1 (fixed-tree iff criterion)

For the class above:

1. the map (2) has integral coefficients exactly when
   \(\Gamma\in I_T\);
2. the relaxed root evaluation can be cancelled modulo \(q\) exactly when
   \(\Gamma\in U_q\);
3. over the independent coefficient boxes, \(784L_T(\Gamma)\) is the exact
   coefficient-\(\ell_\infty\) operator norm of the extracted opening map;
4. over the product of the leaf and honest-reference boxes,
   \(\mathsf C_T(\Gamma)\) is the exact operator norm of
   \(\mathcal E_{T,\Gamma}(w)-\Gamma y\).

Consequently, this linear universal-box extraction certificate satisfies the
centered Q50 gate if and only if

\[
\Gamma\in I_T\cap U_q
\quad\text{and}\quad
\mathsf C_T(\Gamma)<\lfloor q/2\rfloor.
\tag{5}
\]

### Proof

The 27-point evaluation matrix is a tensor product of three invertible
three-by-three Vandermonde matrices over \(K\). The fractional row for the
target functional is therefore unique. Every correct relaxed linear identity
has coefficients \(\Gamma\Lambda_p(T)\), proving item 1.

If the extracted opening equals \(\Gamma y\), the two evaluation equations
give \(\Gamma u=\Gamma P(r)\). Cancellation for every residue is equivalent
to multiplication by \(\Gamma\) being invertible in \(R/qR\), proving item 2.

For any ring multiplier \(a\), negacyclic multiplication has
\(\ell_\infty\)-operator norm \(\|a\|_1\): the triangle inequality gives the
upper bound, and the signs of one output row attain it. Because the 27 leaf
blocks are independent, their row-aligned witnesses can be selected
independently and the operator norms add. The omitted root-coordinate
challenge factors are signed monomials, so they only permute/sign coefficients
and do not change this norm. The same argument applies to the independent
honest-reference block. This proves items 3 and 4, hence (5).

The iff concerns a universal norm certificate in this declared linear class.
It is not a cryptographic iff for arbitrary accepting transcripts.

## 3. Information partitions

Let \(\mathcal T\) be any finite family of realized trees. An information
policy is a partition \(\Pi\) of \(\mathcal T\). Before choosing a tag, the
extractor learns the cell \(C\in\Pi\) containing the realized tree, but not
which member of \(C\) occurred. A tag policy assigns one
\(\Gamma_C\) to each cell.

Define

\[
\mathsf V(\Pi)
=
\max_{C\in\Pi}
\inf_{\Gamma\in U_q\cap\bigcap_{T\in C}I_T}
\ \sup_{T\in C}\mathsf C_T(\Gamma),
\tag{6}
\]

with infimum \(+\infty\) if the admissible set is empty.

### Theorem 2 (information-partition characterization)

There exists a tag policy whose universal-box linear extraction certificate
is centered-Q50 valid for every \(T\in\mathcal T\) if and only if

\[
\mathsf V(\Pi)<\lfloor q/2\rfloor.
\tag{7}
\]

Moreover, if \(\Pi'\) refines \(\Pi\), then

\[
\mathsf V(\Pi')\le\mathsf V(\Pi).
\tag{8}
\]

### Proof

Within one cell, integrality for every possible tree forces
\(\Gamma_C\in\bigcap_{T\in C}I_T\), cancellation forces
\(\Gamma_C\in U_q\), and Theorem 1 forces the supremum cost. Minimizing over
the allowed tag proves necessity and sufficiency in (7). A refinement only
relaxes the requirement that the same tag serve multiple trees, proving (8).

Thus information chronology enters as an exact minimax quantifier, not as an
informal implementation detail.

Theorem 2 is an algebraic existence criterion. A cryptographic extractor
additionally needs an efficiently computable cell-to-tag map and an efficient
modulo-\(q\) inverse certificate. The positive policy below supplies an
explicit deterministic finite rule; no efficiency statement is inferred for
an arbitrary minimizer in (6).

## 4. Strict matching separation

Specialize \(\mathcal T\) to all homogeneous trees
\(\{T_\theta:\theta\in\Theta\}\).

### Prechallenge policy

The prechallenge policy has one partition cell. A single global tag must
serve every \(\theta\). P29 proves

\[
\bigcap_{\theta\in\Theta}I_{T_\theta}
=(1-X)^{570}R
\tag{9}
\]

and, for every nonzero such tag, finds a homogeneous witness grid with

\[
784L_{T_\theta}(\Gamma)
\ge
3{,}663{,}768{,}229{,}751{,}392
>q.
\tag{10}
\]

Since the honest-reference term in (4) is nonnegative,

\[
\boxed{
\mathsf V(\Pi_{\rm pre})
\ge3{,}663{,}768{,}229{,}751{,}392
>q.
}
\tag{11}
\]

The prechallenge-universal certificate therefore fails even the
single-opening \(q/2\) gate.

### Post-realization policy

The post-realization policy is the discrete partition: the realized
\(\theta\) is known before choosing the tag. P30 chooses a local scalar
\(\gamma_\theta\) and uses the global tag
\(\Gamma_\theta=\gamma_\theta^3\). It gives an explicit
rule-or-repair map

\[
\theta\longmapsto\Gamma_\theta
\in I_{T_\theta}\cap U_q
\tag{12}
\]

for all 2,763,520 triples. Exact exhaustive arithmetic proves

\[
\boxed{
\mathsf V(\Pi_{\rm post})
\le562{,}817{,}163{,}182{,}848
<\lfloor q/2\rfloor
}
\tag{13}
\]

with margin 132,790,238,126.

Every scalar used by the rule is a sparse/literal power of \(1-X\) or a
reduced product of signed-monomial differences. Its algebraic norm is a power
of two. Since \(q\) is odd, \(\Gamma_\theta\bmod q\) is a unit, so the
cancellation requirement in Theorem 1 is met.

Combining (11) and (13):

\[
\boxed{
\mathsf V(\Pi_{\rm pre})>q
\qquad\text{while}\qquad
\mathsf V(\Pi_{\rm post})<\lfloor q/2\rfloor.
}
\tag{14}
\]

This is a strict separation on the same extractor class and tree family.
The changed resource is exactly realized-challenge information.

## 5. Authenticated geometry for the forced direct-global row

For an authenticated accepting tree, fix the canonical honest leaf tuple
\(W_T^\star\) for the same root instance and define the anchored difference
set

\[
\Delta^\star\mathcal A_T
=\{W-W_T^\star:W\in\mathcal A_T\}.
\tag{15}
\]

The tagged identities give
\(\mathcal G_{T,\Gamma}(W_T^\star)=\Gamma y_{\rm hon}\). Hence the actual
Module-SIS subtraction is

\[
\mathcal G_{T,\Gamma}(W)-\Gamma y_{\rm hon}
=\mathcal G_{T,\Gamma}(W-W_T^\star).
\tag{16}
\]

Define the exact authenticated cost

\[
\mathsf C_T^{\rm auth}(\Gamma)
=
\sup_{Z\in\Delta^\star\mathcal A_T}
\|\mathcal G_{T,\Gamma}(Z)\|_\infty.
\tag{17}
\]

If the extractor remains the direct-global row already forced by universal
correctness on the full-\(K\)-rank domain, Theorem 2 remains valid after
replacing \(\mathsf C_T\) by \(\mathsf C_T^{\rm auth}\). Thus, for that
fixed representation, the authenticated tag policy is certified exactly
when

\[
\boxed{
\text{the forced-row authenticated certificate is Q50-valid}
\iff
\mathsf V_{\rm auth}(\Pi)<\lfloor q/2\rfloor.
}
\tag{18}
\]

This is not a representation theorem for all linear maps that are correct
only on \(\mathcal A_T\). If the authenticated domain has non-full
\(K\)-span, Lemma 0 does not exclude another linear map agreeing with the
target on that restricted domain. Necessity among all such restricted-domain
maps therefore remains open unless full-\(K\)-rank is proved separately.

The previously isolated leaf-difference norm

\[
\rho_T(B,\Gamma)
=
\sup_{Z\in\Delta\mathcal A_T}
\|\mathcal G_{T,\Gamma}(Z)\|_\infty
\tag{19}
\]

gives the safe upper bound because
\(\Delta^\star\mathcal A_T\subseteq\Delta\mathcal A_T\):

\[
\mathsf C_T^{\rm auth}(\Gamma)
\le\rho_T(B,\Gamma).
\tag{20}
\]

Equality in (20) is not claimed; the anchored difference set may be strictly
smaller than the full pairwise difference set.

What remains open is not the form of the criterion. It is the protocol-specific
evaluation of \(\rho_T\) for all fully heterogeneous accepting trees. No
strict contraction below the independent-box norm has yet been proved, and
no P28/P29 row-sign witness has been shown reachable by a polynomial-time
accepting prover.

## 6. Consequences and limits

### Proved consequence

Extraction feasibility in this class is not determined by interpolation
degree or the lattice assumption alone. The information partition changes
the minimax value from above \(q\) to below \(q/2\) on the homogeneous
family.

### Matching necessity and sufficiency

The minimax criterion is necessary and sufficient for:

- universally correct central-scalar \(R\)-linear leaf extraction on the
  square evaluation system;
- the fixed target functional and challenge family;
- a tag constant on each information cell;
- modulo-\(q\) cancellable tags; and
- universal coefficient-box norm certificates; and
- after the representation has already been forced on a full-rank domain,
  its restriction to a declared authenticated-difference set.

It is not necessary or sufficient for arbitrary nonlinear cryptographic
extractors, nor for all linear extractors defined only on a non-full-rank
authenticated domain.

### Fully heterogeneous algebraic boundary

For the discrete information policy on fully heterogeneous trees, (6)
specializes to

\[
\sup_T\inf_{\Gamma\in I_T\cap U_q}
\left(784L_T(\Gamma)+98\|\Gamma\|_1\right).
\tag{21}
\]

Whether (21) is below \(q/2\) remains open.  Sparse-associate failures do not
lower-bound the infimum over all units.  P44's path-deficit DP is only a lower
relaxation and does not settle this value.

## Final headline

> **Within the full-rank square-evaluation, independent-bounded-input,
> source-central-scalar \(R\)-linear class, norm-certificate feasibility is
> characterized by an information-partition minimax. On the complete
> homogeneous challenge family, prechallenge-universal clearing fails above
> \(q\), whereas post-realization clearing succeeds below \(q/2\).**
