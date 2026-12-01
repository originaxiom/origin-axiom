# Pre-Declared Expectations for Card AGY-C99 (Single-Statement Refile of Q0051: Kempner 3-Adic Tower Law with Frozen SLP & RREF Layer Certificates, 0 of 19)

Committed prior to authoring or running any `AGY-C99` script in the branch (`identifications: none`, `imports: none`, zero Standard
Model nouns, strictly `0 of 19`). Splits out Statement 1 (`B2007` Open #1 & `B2014`) of returned bundled card `Q0051` per `M36`
(`- card id: refiles Q0051`), adding frozen `GF(3)`-RREF and compact Straight-Line-Program (`SLP`) certificates for every layer
`k = 3..11` so banking and peer verifiers can certify all `9` step ranks in seconds without full orbit enumeration.

## Single Theorem & Hypotheses Tested

1. **Frozen `SLP` + Poised-Grid + Kempner `GF(3)`-RREF Certificates Across `k = 3..11` (`c99_kempner_tower_frozen_certificates.json`):**
   - Stores a compact pruned `2350`-operation `SLP` DAG over `{"id", "L", "R", "Li", "Ri"}` representing the `24` Schreier coset
     representatives of `G_2 ~= S_4` and all `68` forward/inverse Hall polycyclic RREF basis generators across `L_k = ker(G_k -> G_{k-1})`
     for `k = 3..11`, together with the `540` explicit poised-grid integer triples `(x, y, z) mod 3^11` (`v_3(b_1!) + v_3(b_2!) < 9`,
     `270` per sheet `eps in {1, 2}`) and exact Kempner `GF(3)`-RREF pivot indices and rows.
   - Bottom-up `O(|SLP|)` Hensel-jet evaluation of all `2350` `SLP` DAG operations verifies triviality modulo `3^(k-1)`, exponent `3`
     modulo `3^k`, and exact `GF(3)`-RREF step ranks `d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14]` (`lower bound |G_11| >= 24 * 3^68` in
     `< 2` seconds, verified independently on the disjoint Klein-four chart `S'_11` without Stirling numbers in `c99_countercheck.py`),
     plus full `52,488`-point permutation verification of `L_6` (`rank 7`) directly on `O_729`.
2. **Matching Upper Bound via Complete Hall Polycyclic Sifting & Cubing Ranks:**
   - Complete Reidemeister-Schreier + Hall polycyclic closure (`all 96 Schreier words, all G_k-conjugates, all 68 cubes across k = 3..11, and all 2,278
     basis-basis commutators`) sifts with `0` residual through the `68` frozen generators, proving `d_3..d_11 = [2, 2, 3, 7, 7, 7, 12,
     14, 14]`, injective cubing ranks `rank(x -> x^3 : L_k -> L_{k+1}) = [2, 2, 3, 7, 7, 7, 12, 14]`, `L_4` pure mod-`9` translation
     structure, and exact group order `|G_11| = 24 * 3^68 = 6675081346648644270174858629562264`, refuting both the `k = 8` (`d = 6`)
     naive-minus-wake prediction `8` (`actual plateau [7, 7, 7] -> 12`) and any bounded-rank conjecture (`d_10 = d_11 = 14`).
