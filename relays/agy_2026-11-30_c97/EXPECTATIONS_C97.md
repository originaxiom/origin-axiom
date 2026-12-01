# Pre-Declared Expectations for Card AGY-C97 (Single-Statement Refile of Q0051: Q_6 = O_27 / N_3 Goursat Composite Halving-Defect Theorem, 0 of 19)

Committed prior to authoring or running any `AGY-C97` script in the branch (`identifications: none`, `imports: none`, zero Standard
Model nouns, strictly `0 of 19`). Splits out Statement 3 (`B2003` Open #3, `B2010` Open #1, `B2011`) of returned bundled card `Q0051`
per `M36` (`- card id: refiles Q0051`).

## Single Theorem & Hypotheses Tested

1. **CRT + Goursat Product Decomposition `O_{3^k p} ~= O_{3^k} x O_p` (`p in {5, 7}`, all `k >= 3`):**
   - Because `|O_{9 p}| = 8 |O_p|` and `|G_p / [G_p, G_p]| = 2` is coprime to `3` (`verified via Schreier-Sims for p = 5, 7`), Goursat's
     lemma forces `G_{3^k p}` to have no `3`-torsion cross-quotient between `G_{3^k}` (`order 24 * 3^a`) and `G_p`, giving `O_{3^k p} ~=
     O_{3^k} x O_p` for every `k >= 3`.
2. **Order-`12` Normal Subgroup `N_3 = (V_4 K_3) cap [G_3, G_3]` & `6`-Point Quotient `Q_6 = O_27 / N_3`:**
   - Proves `|N_3| = 12`, `|Q_6| = 6`, `|Fix_{Q_6}(C)| = 3`, and verifies the exact character identity `chi_{B_k}(g) = |Fix_{O_{3^k}}(g)|
     - |Fix_{Q_6}(g)| == 0` for all `g notin pi_k^(-1)(N_3)` across `G_3` (`204` elements, with all `48` fix-`3` elements conjugate to
     `{C, C^(-1)}`) and `G_4` (`1836` elements), collapsing the `2 x` halving defect of `W_tot` on `O_{3^k p}` for every `k >= 3` to the
     fixed `6`-point quotient `Q_6 x O_p`:
     * On `O_45` (`k = 2`), `4` `H_1` eigenvalues pair; on `O_63` (`k = 2`), `8` `H_1` eigenvalues pair; on `O_189 = O_27 x O_7` (`k = 3`,
       `2016` sites), `663` of `671` `H_1` eigenvalues pair and exactly `8` remain unpaired, matching `Q_6 x O_7` polynomial-by-polynomial.
     * For ALL `k >= 3`, `Q_6 x O_5` yields `10` unpaired `H_1` eigenvalues (`4` linear + `3` quadratic) and `Q_6 x O_7` yields `8`
       unpaired `H_1` eigenvalues (`2` linear + `1` quadratic + `1` quartic), whereas the counterfactual unshifted bare `S_3` module
       `1 (+) sgn (+) E_2` tensored with `O_5` yields `52 != 10` (`caught by standalone c97_control.py, exiting 1`).
