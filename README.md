# Information Chronology in Lattice Extraction — Reproducibility Artifact

This repository contains the computer-assisted proof artifact for the
fully heterogeneous, depth-three post-realization part of the information-
chronology separation.  It also contains exact regression checks for the
depth-scaling, parameterized graph-lattice, and selector corollaries.

The central certified statement is the following fixed-parameter result. Let

$$
R=\mathbb Z[X]/(X^{128}+1),\qquad q=2^{50}-675,
$$

and let `T` range over all node-wise heterogeneous depth-three trees whose
local challenges are distinct signed monomials.  For every realized tree,
the artifact supports the theorem that there exists a nonzero clearing tag
`Gamma_T` in its exact clearing ideal such that

$$
\Gamma_T\bmod q\in(R/qR)^\times,
\qquad
784\sum_{p=1}^{27}\|\Gamma_T\Lambda_p(T)\|_1
 +98\|\Gamma_T\|_1<\lfloor q/2\rfloor.
$$

The finite certificate covers all `2,763,520` local challenge triples and all
`282` reachable exact depth-three deficit states.  The final certified worst
cost is

```text
119,161,301,258,529.369... < 562,949,953,420,974 = floor(q/2).
```

## What is original in this artifact

The code implements and independently verifies a cancellation-preserving
finite certificate for the weighted graph-lattice proof:

1. Arb-directed trigonometric endpoints for all conductor-256 embedding
   directions;
2. exact reconstruction of every local challenge profile;
3. a three-layer directed-rounding Bellman certificate with a separately
   implemented inverse data flow;
4. the final Minkowski cost and modulo-`q` unit inequalities;
5. the fixed-line `4.72` approximate-selector tolerance and the numerical
   parts of the depth-`h` and parameterized graph-lattice corollaries.

The algebraic proof is not replaced by the computation.  The realized
clearing ideal, graph-lattice covolume formula, Minkowski step, coefficient
norm conversion, and algebraic-norm unit argument are mapped to the code in
[docs/PROOF_MAP.md](docs/PROOF_MAP.md).

## Quick start

The supported reference platform is 64-bit Ubuntu 24.04 or WSL2 Ubuntu 24.04
with Python 3.12 and GCC or Clang.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run_all.py
```

The full run independently enumerates all local triples and normally takes a
few minutes.  To check only the frozen hashes and the final arithmetic:

```bash
python run_all.py --quick
```

The quick mode is a regression test.  Only the full mode rederives the local
profiles and Bellman states through independent implementations.

Equivalent wrappers are available:

```bash
make verify
bash run_all.sh
```

and from PowerShell in a shell that can invoke a GCC/Clang compiler:

```powershell
.\run_all.ps1
```

## Verification layers

| layer | independent verifier | certified fact |
|---|---|---|
| directed endpoints | `verify_bcs23_trig_q40_bounds_independent.py` | all 16,384 sine and 16,384 cosine endpoints |
| local profiles | `verify_bcs23_local_q40_profiles_independent.cpp` | all 2,763,520 triples map to exactly the frozen 83,810 profiles |
| Bellman states | `verify_bcs23_q40_dp_inverse.cpp` | 67/183/282 reachable states and byte-identical final state table |
| modulus | `verify_q50_prime_order.py` | primality of `q` and `ord_256(q)=64` |
| final gates | `verify_bcs23_weighted_graph_lattice_gate_arb.py` | complete cost below `q/2` and tag norm below `sqrt(q)` |
| corollaries | `verify_p50_p52_corollaries.py` | factor `4.72`, local deficit `190`, and the Q50 residue-degree specialization |
| analytic/integer regression | `verify_submission_core_identities.py` | symbolic interpolation row, complete local-deficit family, Q50 arithmetic, analytic lower integer, and both final thresholds |

The discovery implementation is included as
`experiments/bcs23_rho13_fixedpoint_dp.cpp`, but the full verifier does not
trust its local-profile construction or Bellman loop.

## Evidence levels

- **PROVED (analytic + finite certificate):** the fixed-Q50 fully
  heterogeneous existence theorem stated above.
- **PROVED (derived):** any returned nonzero graph vector within factor
  `4.72` of the shortest vector passes both fixed-Q50 gates.
- **PROVED (computable, fixed rank):** deterministic exact SVP with fixed tie
  breaking defines a selector for the frozen rank-128 family.
- **PROVED (analytic):** the prechallenge universal clearing exponent is
  `190h` at height `h`, with the leaf bound kept symbolic.
- **PROVED (parameterized criterion):** the weighted graph-lattice cost and
  residue-degree conditions in `docs/P52_PARAMETERIZED_CRITERION.md`.
- **OPEN:** a practical or growing-parameter polynomial-time factor-`4.72`
  selector for these structured graph lattices.

The artifact does not claim a complete PCS, concrete Module-SIS security,
Fiat–Shamir/QROM closure, or a benchmarked efficient tag finder.

## Repository layout

```text
.
|-- README.md
|-- run_all.py                 # cross-platform orchestration
|-- requirements.txt
|-- experiments/
|   |-- verify_*.py/.cpp       # independent verifiers
|   |-- bcs23_*_q40_*          # frozen certificate artifacts
|   `-- bcs23_rho13_fixedpoint_dp.cpp  # optional source generator
|-- docs/
|   |-- README.md
|   |-- PROOF_MAP.md
|   |-- FROZEN_FULL_RUN.md
|   |-- CLAIM_LEDGER.md
|   `-- P50/P51/P52 and full proof audits
`-- .github/workflows/verify.yml
```

## Frozen artifact hashes

The four proof artifacts are hash-bound by every final run.  Their expected
SHA-256 values are recorded in `ARTIFACTS.sha256` and hard-coded in the
verifiers.  See [docs/REPRODUCTION.md](docs/REPRODUCTION.md) for the detailed
recorded environment and expected terminal output.

## Publishing note

This repository is published at
[github.com/cxcx52/information-chronology-artifact](https://github.com/cxcx52/information-chronology-artifact).
Generated run logs remain under the ignored `outputs/` directory and are not
part of the public source tree. Before a tagged archival release, the owner
should add the intended identity metadata, software/data license, and final
paper or preprint link. The remaining steps are listed in
[PUBLISHING_CHECKLIST.md](PUBLISHING_CHECKLIST.md).
