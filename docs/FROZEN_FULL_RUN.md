# Frozen full independent run

Date: 2026-08-28 (Asia/Shanghai)

## Environment

- WSL2 Ubuntu 24.04
- Python 3.12.3
- Clang 18.1.3
- python-flint 0.9.0
- sympy 1.13.1

The repository was invoked with `python run_all.py`. The generated outputs
directory is deliberately ignored. This document records the stable result
without publishing machine-specific absolute paths.

## End-to-end result

~~~text
MODE=FULL
RESULT=PASS
compile_local_verifier_SECONDS=1.035348
compile_inverse_dp_verifier_SECONDS=0.672248
trig_independent_SECONDS=0.167683
local_profiles_independent_SECONDS=97.124376
inverse_dp_independent_SECONDS=11.766010
q50_prime_order_SECONDS=0.019655
weighted_graph_lattice_gate_SECONDS=0.672697
p50_p52_corollaries_SECONDS=0.059514
submission_core_identities_SECONDS=5.300689
TOTAL_SECONDS=116.818221
~~~

## Independent local reconstruction

~~~text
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
~~~

## Independent inverse Bellman reconstruction

~~~text
depth_1_finite_exact=67
depth_2_finite_exact=183
depth_3_finite_exact=282
unique_local_profiles_read=83810
dp_dataflow=INVERSE_WITNESS_BRANCH_SCATTER
arithmetic=EXACT_UNSIGNED_FIXED_POINT_UPPER
~~~

The independently regenerated state table was byte-identical to the frozen
table, with SHA-256

~~~text
c018bf5188c9d699ddc2c37c22507df2504b5cc785031d94e07c877ebfabf636
~~~

## Final gates

The same run verified:

- the Lucas primality certificate for \(q=2^{50}-675\);
- \(\operatorname{ord}_{256}(q)=64\);
- the weighted graph-lattice cost bound below \(\lfloor q/2\rfloor\);
- the tag norm bound below \(\sqrt q\);
- the modulo-\(q\) unit conclusion;
- the exact factor-\(4.72\) selector tolerance; and
- the numerical parts of the depth and parameterized corollaries.

## Independent analytic/integer regression

The full runner now also invokes `verify_submission_core_identities.py`, which
does not read the frozen Bellman tables. It symbolically verifies the three
quadratic interpolation identities, independently enumerates all 2,763,520
local triples from exponent gaps, and replays the Q50, analytic lower-bound,
unit, nonwrap, and selector arithmetic. The frozen result is

~~~text
SUMMARY passes=36 failures=0
~~~
