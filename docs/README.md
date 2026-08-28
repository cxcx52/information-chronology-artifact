# Documentation index

The repository is organized around the proof dependency chain rather than the
chronology of the research process.

## Start here

- [Proof-to-code map](PROOF_MAP.md): maps each analytic or finite-certificate
  step to its verifier and frozen input.
- [Reproduction guide](REPRODUCTION.md): gives quick and full verification
  commands, expected outputs, and the recorded reference environment.
- [Frozen full run](FROZEN_FULL_RUN.md): records the final independent full
  reconstruction of the finite certificate.

## Main mathematical components

- [Chronology separation](CHRONOLOGY_SEPARATION.md): states the common-family
  prechallenge/post-realization comparison.
- [Local denominator ideal](LOCAL_DENOMINATOR_IDEAL.md): records the complete
  local signed-deficit computation and the realized-tree clearing ideal.
- [Weighted graph-lattice theorem](WEIGHTED_GRAPH_LATTICE_THEOREM.md): gives
  the covolume, Minkowski, coefficient-cost, and modulo-`q` unit arguments.
- [P50 selector result](P50_SELECTOR.md): records the fixed-line approximation
  tolerance and exact-SVP selector interpretation.
- [P51 depth law](P51_DEPTH_H.md): records arbitrary-depth prechallenge
  scaling.
- [P52 parameterized criterion](P52_PARAMETERIZED_CRITERION.md): states the
  parameterized positive-side graph-lattice criterion.

## Audits and evidence ledgers

- [Full proof audit](FULL_PROOF_AUDIT.md)
- [Public claim ledger](CLAIM_LEDGER.md)
- [P47 claim ledger](CLAIM_LEDGER_P47.md)
- [P50--P52 proof audit](P50_P52_PROOF_AUDIT.md)
- [P50--P52 red-team audit](P50_P52_REVIEWER_RED_TEAM.md)

These files document evidence classification and dependency checks. The
executable source of truth for the finite certificate is `run_all.py` together
with the hash-bound files listed in `ARTIFACTS.sha256`.
