# EXPECT — Q0139 (sm2, fam1-v1-unset-05), written before any run

- The 18 three-generator BD_5 C_4 manifolds: my own Q0026 run counted 18 three-generator manifolds with a BD_5
  surjection whose peripheral image is cyclic of order 4. I expect the same 18 here, but I have not compared names.
- 2T on 10, H_1 = Z on 4, both on 3 (s573, s754, s890): no prior. H_1 is read off the census homology strings; I
  expect those counts to be easy to check.
- s754: on my Q0140 work, the cusp shape's minimal polynomial has the single quadratic factor x^2 + x + 2 mod 5,
  whose F_25-roots are 2 + d and 2 - d. So the card's spectrum {2 +- d} should be the reduction of the geometric
  representation, and I expect s754 to have hits with tau in {2 +- d}. The exact count of 4 depends on how hits are
  counted (orbits under the residual unipotent conjugation, sign pairs); I have no prior for it.
- s573 = 0 and s890 = 0 hits: no prior.
- One concern before running: the card proves SL(2, F_25) surjectivity from |<a, b, c>| > 240. A Borel subgroup of
  SL(2, F_25) has order 25 * 24 = 600, so order > 240 does not exclude a reducible image of order 300 or 600. I
  will compute the generated subgroup's actual order.
- Method: my own exhaustive search, fixing M = s_m [[1, 1], [0, 1]] and L = s_l [[1, tau], [0, 1]], with tau running
  over F_25 \ F_5, solving the peripheral words for the other generators, testing the relators, and counting orbits
  under conjugation by {[[1, v], [0, 1]]}.
