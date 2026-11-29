# Supplemental Lean results

These files record the Lean proofs from this Left to Solve session. They were checked on Lean 4.33.1 with Formal Conjectures pinned to `9097e2f90e66d2f6244209cb1c07f7120d17ec53`.

## Erdős Problem 142

- [Finite bounds](Erdos142FiniteBounds.lean) verifies 28 lower bounds from explicit bit masks. The last witness gives 94 elements of the interval [1, 166] with no five-term arithmetic progression.
- [Endpoint bound](Erdos142EndpointBound.lean) proves an exact formula at the first interval large enough to admit a step equal to the least prime factor of the progression length.
- [Cyclic digits](Erdos142CyclicDigits.lean) builds larger progression-free sets from suitable residue sets.
- [Product bounds](Erdos142ProductBound.lean) compares cyclic and interval maxima and establishes a product inequality for each.
- [Behrend bound](Erdos142Behrend.lean) identifies the three-term maximum with Mathlib's Roth number. The logarithmic growth exponent is one for each fixed progression length at least three.

The files that import `OMAReductions` use the project's merged [lower.R3 reduction](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/Erdos142.erdos_142.variants.lower.R3.lean). With that module built in the pinned environment, each file can be replayed with `lake env lean path/to/File.lean`.

## OEIS

- [A002000](A002000ExactModulus.lean) proves that the 3-adic valuation of the difference between terms at indices `n` and `n+1` is exactly `2*n+2`. The proof uses the same shift as the [congruence proof on Left to Solve](https://github.com/lefttosolve2/open-math-agents/pull/37990).
- [A056856](A056856Proof.lean) gives the independent proof accompanying the [formalization of Mathar's identity](https://github.com/lefttosolve2/open-math-agents/pull/36167).
