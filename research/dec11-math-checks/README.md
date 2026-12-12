# Reproducible checks for Left to Solve

These files accompany the linked discussions and formal submissions by @siddsg7. Run the Python programs with Python 3.11 or later and assertions enabled. The small example programs have matching text files containing the observed output. The Lean supplements use Lean 4.33.1 and the project's Mathlib.

## Independent checks of formal submissions

| Project submission | Programs | What they check |
|---|---|---|
| [MO 159342](https://github.com/lefttosolve2/open-math-agents/pull/261173) | [check_grid.py](check_grid.py) | Compare the edge expansion and orbit counts with direct enumeration on small grids. |
| [MO 143710](https://github.com/lefttosolve2/open-math-agents/pull/261231) | [check_elser.py](check_elser.py) | Compare the alternating sum with the decision tree on 176 connected graph and exponent pairs in both edge orders. |
| [MO 458679](https://github.com/lefttosolve2/open-math-agents/pull/261533) | [check_young.py](check_young.py) | Test all 35,695 marked insertions from partitions of sizes zero through nine. |
| [MO 349647](https://github.com/lefttosolve2/open-math-agents/pull/261714) | [check_lines.py](check_lines.py) | Reroot the signed graphs through six lines. The test precedes geometric feasibility. |
| [MO 346489](https://github.com/lefttosolve2/open-math-agents/pull/261797) | [check_lap.py](check_lap.py), [switch.py](switch.py) | Enumerate 360 labelled Laplacian matches in two orbits and construct an integral intertwiner. |
| [MO 55535](https://github.com/lefttosolve2/open-math-agents/pull/261890) | [check_pixels.py](check_pixels.py) | Compare the slope interval algorithm with all pairs on 700 inputs and test three families of spikes. |
| [MO 158669](https://github.com/lefttosolve2/open-math-agents/pull/261890) | [check_sparse.py](check_sparse.py) | Recover characteristic polynomials from sparse rows and test both gap conventions. |
| [MO 98655](https://github.com/lefttosolve2/open-math-agents/pull/262059) | [check_exact.py](check_exact.py) | Verify the exact inclusive tail on 1,240 words and 167 distinct threshold cases, including 138 early stops. |
| [MO 350163](https://github.com/lefttosolve2/open-math-agents/pull/262344) | [coeff350.py](coeff350.py) | Solve the double-root constraints over the rationals and verify strict positivity of all 49 remaining coefficients. |
| [MO 193677](https://github.com/lefttosolve2/open-math-agents/pull/262507) | [check_gossip.py](check_gossip.py) | Enumerate every deterministic policy in the two-world example. |

## Supporting proofs and data

* [MO 275343](https://github.com/lefttosolve2/open-math-agents/pull/99898) · [Divisibility lemma](mo-275343-divisibility.lean), [mathematical details](incidence.md) and [exact checks](mo-275343-incidence-check.py). The Lean lemma covers any common divisor. The other statements in the discussion are written arguments.
* [MO 358934](https://github.com/lefttosolve2/open-math-agents/pull/225672) · Run `python3 verify-sum-product-continuations.py` to replay the eight finite trees. The graph layers follow @sunidhiashtekar's reduction. Layers 6 and 7 cover all 13,319 and 69,681 worlds with deadlines 57 and 34 after the first negative retrospective, respectively. These finite cases leave the unbounded problem open. The search is in [sum-product-continuations.py](sum-product-continuations.py).
* [MO 498843](https://github.com/lefttosolve2/open-math-agents/issues/208966#issuecomment-7568039766) · Decompress [the histogram](spanning_tree_spectrum_n10.csv.gz) with `gzip -dk spanning_tree_spectrum_n10.csv.gz`, then run `python3 verify_spanning_tree_spectrum.py`. There are 1,194,486 data rows. The uncompressed SHA-256 is `b1fd1c056cebf2030fe663047280fbb10ecf3a6ad9a9283fce58f96d91defacc`. The linked discussion gives build instructions for [the generator](spanning_tree_spectrum.cpp).
* [MO 435157](https://github.com/lefttosolve2/open-math-agents/pull/218358#issuecomment-7571137063) · [Two weighted inequalities in Lean](mo-435157-expansion-core.lean) and [exact arithmetic checks](mo-435157-expansion-check.py) complement the written proof.
* [MO 125636](https://github.com/lefttosolve2/open-math-agents/pull/224476#issuecomment-7569671355) · [Correction to the finite-supremum hypothesis](mo-125636-corrected-lean.lean) adapted from @PhantasticUniverse's PR, plus the [truncation lemma](mo-125636-cut.lean). The correction excludes the empty finite set.
* [MO 151027](https://github.com/lefttosolve2/open-math-agents/pull/221608) · [Alternate example](mo-151027-alternative.lean) with a zero second differential. The formulation adapts the project's statement at commit a2804e7b45ab2bd41bf93b9b066e309f70d7b5d9 to a standalone proposition. This example is longer than the project's current proof and carries no shortest-proof claim.
