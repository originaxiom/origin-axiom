# Pre-Declared Expectations for Card AGY-C110 (Refile of Q0155 per M40: Kempner 3-Adic Tower Law with Complete Inline Group-SLP and GF(3)-RREF Certificate Stated on the Card, 0 of 19)

Committed prior to authoring or running any `AGY-C110` script in the branch (`identifications: none`, `imports: none`, zero Standard
Model nouns, strictly `0 of 19`). Refiles `Q0155` (`AGY-C99`) per `M40` (`4ebe19606`) by stating the complete Straight-Line-Program
(`SLP`), `24` Schreier coset words of `G_2 ~= S_4`, and Gauss-Jordan `GF(3)`-RREF Kempner layer certificate directly inside
`- definitions:` on the claim card (`with zero external JSON or branch certificate files read`), so that any banking seat under `K2`
can replay every layer `k = 3..11` directly from the card text alone using allowed packages.

## Single Theorem & Hypotheses Tested

1. **Self-Contained Inline Group-SLP & Gauss-Jordan `GF(3)`-RREF Certificate (`k = 3..11`):**
   - Embeds verbatim on the card (and in `c110_kempner_inline_slp_producer.py`, with zero external data files):
     * All `24` Schreier coset words `u_0..u_23` of `G_2 = <L, R> <= Sym(O_9)` in `{L, R, l, r}` (`l = L^(-1), r = R^(-1)`),
     * All `68` polycyclic basis recipes `g_0..g_67` across `L_k = ker(G_k -> G_{k-1})` (`k = 3..11`) built from Schreier generators
       `u_{c, w} = u_{w(c)}^(-1) w u_c`, cubes `g_i^3`, `G_k`-conjugates `w g_i w^(-1)`, basis commutators `[g_i, g_j]`, left-sifting
       multipliers, and intra-layer Gauss-Jordan `GF(3)`-RREF back-substitution steps, together with all `9` sorted Kempner pivot lists
       and nonzero `GF(3)`-RREF layer coordinates.
   - Replaying the inline certificate verifies exact forward/inverse group identities `(a b)^(-1) = b^(-1) a^(-1)`, triviality modulo
     `3^(k-1)`, exponent `3` modulo `3^k`, strict Gauss-Jordan `GF(3)`-RREF identity submatrices on the `9` pivot sets of dimensions
     `d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14]` (`proving |G_11| >= 24 * 3^68`), and direct `Sym(52488)` permutation verification on
     the full unquotiented orbit `O_729` (`confirming exact fiber GF(3) ranks [2, 2, 3, 7] for k = 3..6 with zero Hensel or V_4 chart`).
2. **Matching Upper Bound via Complete Hall Polycyclic Sifting & Cubing Ranks:**
   - Complete Reidemeister-Schreier + Hall polycyclic closure (`all 96 Schreier words, all 272 G_k-conjugates, all 68 cubes across
     k = 3..11, and all 2,278 unordered basis commutators`) sifts to the identity with `0` unsifted residuals through the `68` inline
     `GF(3)`-RREF generators, proving `d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14]`, injective cubing ranks
     `rank(x -> x^3 : L_k -> L_{k+1}) = [2, 2, 3, 7, 7, 7, 12, 14]`, `L_4` pure mod-`9` translation structure, and exact group order
     `|G_11| = 24 * 3^68 = 6675081346648644270174858629562264`, verified independently on the disjoint Klein-four chart `S'_11` without
     Stirling numbers in `c110_countercheck.py` and tested against `3` planted faults in `c110_control.py` (`exit 1`).
