# Reproducing the P47 weighted graph-lattice certificate

Last updated: 2026-08-28 (Asia/Shanghai)

## Scope

This package reproduces the computer-assisted finite component of P47:

\[
\forall T\in\mathcal T_{\rm het}\ \exists\Gamma_T\in I_T\setminus\{0\}:
\quad
\Gamma_T\bmod q\in R_q^\times,
\qquad
\mathsf C_T(\Gamma_T)<\lfloor q/2\rfloor.
\]

It does not produce the promised \(\Gamma_T\), prove that tag finding is
efficient, or instantiate WEE/Fiat--Shamir/QROM/a complete PCS.

No LaTeX build is part of this reproduction.

## One-command reproduction

The cross-platform driver executes all independent layers below, checks byte
equality of the Bellman state file, and writes separate logs under the ignored
`outputs/` directory:

```bash
python run_all.py
```

The driver compiles only temporary verifier binaries. It does not regenerate
or modify the frozen certificate artifacts.

## 1. Frozen inputs and hashes

| artifact | role | SHA-256 |
|---|---|---|
| `experiments/bcs23_trig_q40_bounds.bin` | Arb-directed local trig endpoints | `37A694EB4317A9384622FC76704A7E1F3215A36BC1A6F6CD5DF7BC6392EA6F10` |
| `experiments/bcs23_local_q40_profiles.tsv` | 83,810 unique local transition profiles | `0C9DCCC643E570AA05DFBC8AAEF91894F9B31A83550E794229B63006435C6754` |
| `experiments/bcs23_rho13_q40_states.tsv` | 282 exact depth-three deficit states | `C018BF5188C9D699DDC2C37C22507DF2504B5CC785031D94E07C877EBFABF636` |
| `experiments/bcs23_weighted_graph_lattice_gate_arb.out` | final frozen Arb output | `93997856E0ABEFE33C838565DE452386974B95CC8B3A83FC9D246D8C11358120` |

The frozen independent-verifier outputs have hashes:

| artifact | SHA-256 |
|---|---|
| `experiments/bcs23_trig_q40_independent.out` | `44292F515F001C72574FB09DB821A927B118D8748A22226CCF5A464137D2EBF7` |
| `experiments/bcs23_local_q40_independent.out` | `635D8D5DE76C3CF24284074B9DBE02BB543F088DCDE39D44547CB3518A65CF07` |
| `experiments/bcs23_inverse_dp_independent.out` | `AB9350337BFA2AC865862EE9DABCD9E6242BB67FFC8631B38CA6E5CDEE383642` |

## 2. Required tools

The recorded environment is:

- Windows Python 3.12 with `python-flint` and `sympy`;
- WSL2 Ubuntu 24.04;
- GCC 13.3.0 and Clang 18.1.3;
- GNU coreutils (`sha256sum`, `cmp`) and `/usr/bin/time`.

All C++ verifiers use standard integer arithmetic and require no cryptographic
library.

## 3. Verify every Arb-to-Q40 endpoint independently

From the workspace root in PowerShell:

```powershell
python experiments/verify_bcs23_trig_q40_bounds_independent.py
```

The verifier does not import the generator. At 320-bit precision it parses the
binary format and independently recomputes all 16,384 sine lower endpoints
and all 16,384 cosine upper endpoints. Expected terminal lines:

```text
entries_checked_per_function=16384
binary_format=PROVED
all_q40_endpoints=PROVED_BY_INDEPENDENT_ARB_RECOMPUTATION
```

## 4. Independently reconstruct every local transition profile

Enter a Linux/WSL shell at the repository root:

```bash
cd /path/to/information-chronology-artifact
clang++ -O3 -std=c++20 \
  experiments/verify_bcs23_local_q40_profiles_independent.cpp \
  -o /tmp/verify_bcs23_local
/usr/bin/time -v /tmp/verify_bcs23_local \
  experiments/bcs23_trig_q40_bounds.bin \
  experiments/bcs23_local_q40_profiles.tsv
```

This implementation enumerates triples by two positive gaps and streams one
profile at a time. It does not reuse the generating program's first-coordinate
layout, 221 MB in-memory profile vector, sorting code, or DP. It proves:

```text
all_triples_reconstructed=2763520
unique_profiles_verified=83810
minimum_profile_multiplicity=1
maximum_profile_multiplicity=816
maximum_local_deficit=190
first_attaining_triple=1,65,129
first_attaining_branch=0
every_triple_maps_to_certificate=PROVED
every_certificate_profile_is_attained=PROVED
local_q40_moment_profiles=PROVED_BY_INDEPENDENT_DATAFLOW
```

Recorded full-run time for this step: 97.124376 seconds.

## 5. Independently reconstruct the three Bellman layers

Still in WSL:

```bash
clang++ -O3 -std=c++20 \
  experiments/verify_bcs23_q40_dp_inverse.cpp \
  -o /tmp/verify_bcs23_dp_inverse
/usr/bin/time -v /tmp/verify_bcs23_dp_inverse \
  experiments/bcs23_local_q40_profiles.tsv \
  /tmp/bcs23_states_inverse.tsv
sha256sum /tmp/bcs23_states_inverse.tsv
cmp -s /tmp/bcs23_states_inverse.tsv \
  experiments/bcs23_rho13_q40_states.tsv
```

Unlike the source DP's target-state outer loop, this verifier scatters forward
from a selected maximum-witness branch and an exact child state. Expected
output:

```text
depth_1_finite_exact=67
depth_2_finite_exact=183
depth_3_finite_exact=282
unique_local_profiles_read=83810
dp_dataflow=INVERSE_WITNESS_BRANCH_SCATTER
arithmetic=EXACT_UNSIGNED_FIXED_POINT_UPPER
```

The emitted SHA-256 must be

```text
c018bf5188c9d699ddc2c37c22507df2504b5cc785031d94e07c877ebfabf636
```

Recorded full-run time for this step: 11.766010 seconds.

## 6. Verify the final Minkowski, cost, and unit gates

Back in PowerShell:

```powershell
python experiments/verify_bcs23_weighted_graph_lattice_gate_arb.py
```

The verifier checks all three frozen certificate hashes, primality of Q50,
`ord_256(q)=64`, all 282 exact states, and 256-bit Arb inequalities. The
critical output is:

```text
worst_cost_ratio_interval=0.2116729924825494... +/- 6.75e-77
worst_cost_upper_interval=119161301258529.369... +/- 6.18e-62
worst_unit_ratio_interval=0.2111006402756465... +/- 7.86e-77
worst_gamma_l2_upper_interval=7083362.07928352... +/- 3.44e-69
sqrt_q_interval=33554431.99998994... +/- 3.23e-69
complete_cost_below_q_half=PROVED_BY_ARB
gamma_l2_below_sqrt_q=PROVED_BY_ARB
gamma_mod_q_unit=PROVED_BY_NORM_DIVISIBILITY
fully_heterogeneous_short_unit_tag_existence=PROVED
efficient_tag_algorithm=OPEN
```

The fixed modulus typing also has a separate library-free integer verifier:

```powershell
python experiments/verify_q50_prime_order.py
```

It reconstructs the complete factorization of \(q-1\), checks a Lucas
primality certificate with base 2, and recomputes
\(\operatorname{ord}_{256}(q)=64\).

## 7. Verify the independent analytic/integer regression

The final runner also executes a verifier that does not consume the frozen
Bellman tables:

```powershell
python experiments/verify_submission_core_identities.py
```

It symbolically verifies the quadratic interpolation row, directly enumerates
all 2,763,520 local triples from exponent gaps, and replays the Q50,
prechallenge-lower-bound, post-realization, unit, and factor-4.72 integer
inequalities. Expected final output is:

```text
SUMMARY passes=36 failures=0
```

## 8. Optional regeneration with the source DP

This is not one of the independent verifiers, but regenerates both frozen
tables from the original fixed-point implementation:

```bash
g++ -O3 -std=c++20 -fopenmp \
  experiments/bcs23_rho13_fixedpoint_dp.cpp -o /tmp/bcs23_dp
OMP_NUM_THREADS=5 /tmp/bcs23_dp \
  experiments/bcs23_trig_q40_bounds.bin \
  /tmp/bcs23_states.tsv \
  /tmp/bcs23_local_profiles.tsv
sha256sum /tmp/bcs23_states.tsv /tmp/bcs23_local_profiles.tsv
```

Expected hashes are the state and local-profile hashes in Section 1.

## 9. Evidence boundary

The finite certificate has three separately implemented checks:

1. independent Arb recomputation of every trigonometric endpoint;
2. independent gap-ordered reconstruction of every local profile;
3. independent inverse-dataflow reconstruction of every Bellman state; and
4. independent symbolic/integer replay of the analytic constants entering the
   finite gate.

The final Arb gate then consumes only hash-bound frozen artifacts. This is
intended to prevent one discovery implementation from certifying itself.

The proof remains computer-assisted. The code establishes the finite
inequalities in the theorem; the algebraic graph-lattice, covolume,
Minkowski, and norm-divisibility arguments must still be read and checked as
mathematics in `docs/WEIGHTED_GRAPH_LATTICE_THEOREM.md` and
`docs/FULL_PROOF_AUDIT.md`.

The frozen end-to-end WSL run, including exact per-stage timings and the
independent data-flow outputs, is summarized in
[FROZEN_FULL_RUN.md](FROZEN_FULL_RUN.md).
