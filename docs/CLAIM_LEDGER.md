# Public claim ledger

## Formal claims supported by this repository

| claim | evidence | classification |
|---|---|---|
| all conductor-256 directed Q40 endpoints are valid | independent 320-bit Arb recomputation | PROVED BY FINITE CERTIFICATE |
| the frozen local table covers all 2,763,520 triples and contains no unattained profile | independent gap-ordered C++ enumeration | EXACT EXHAUSTIVE |
| the frozen 282 depth-three states follow from the local profiles | inverse-dataflow exact fixed-point verifier | PROVED BY FINITE CERTIFICATE |
| `q=2^50-675` is prime and has order 64 modulo 256 | library-free Lucas/order verifier | PROVED |
| the uniform graph-lattice cost is below `floor(q/2)` | analytic reduction plus 256-bit Arb gate | PROVED, COMPUTER-ASSISTED |
| the selected nonzero tag is a unit modulo `q` | norm-divisibility lemma plus certified norm gate | PROVED, COMPUTER-ASSISTED |
| factor `4.72` is tolerated by both fixed-Q50 gates | exact rational arithmetic from upward certificate bounds | PROVED, DERIVED |
| fixed-rank exact SVP defines a deterministic selector | positive-definite integral graph lattice and finite exact SVP | PROVED, COMPUTABLE |
| the universal prechallenge exponent at height `h` is `190h` | local maximum/attainment plus ideal intersection | PROVED, ANALYTIC |
| the parameterized graph-lattice inequalities imply cost and unit feasibility | Minkowski and algebraic norm argument | PROVED, ANALYTIC |

## Experimental or engineering observations

The runtime and memory figures in `docs/REPRODUCTION.md` describe the recorded
machine.  They are measurements, not theorem statements and not performance
claims for an extractor.

## Open algorithmic question

The exact-SVP selector proves computability on the frozen rank-128 family.
The artifact does not establish a practical selector or a polynomial-time
factor-`4.72` approximation as rank or depth grows.

## Claims outside this artifact

This repository does not establish concrete Module-SIS security, a complete
polynomial commitment scheme, Fiat–Shamir or QROM security, or end-to-end
proof-size/runtime measurements.
