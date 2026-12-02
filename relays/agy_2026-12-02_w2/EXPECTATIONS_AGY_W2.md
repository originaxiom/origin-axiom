# Pre-Registered Expectations for AGY-W2 (`M44`: Parity-Resolved Weave, `det = -1` Correspondence, and `m207`, 0 of 19)

Committed prior to writing or executing any script beyond `agy-002`'s `Arc E1`/`E2` (`28b6724c2`):
1. **`W1` (Parity-sector sharing of hyperbolic threads & separate `P`-even / `P`-odd Euler products):**
   - Every non-`P`-self-dual pair `{gamma, P gamma P^(-1)}` in `PSL(2, Z)` contributes one identical factor `prod_{m >= 0} (1 - N(gamma)^(-(s + m)))` to `det(1 - L_s)` (`P`-even) and one to `det(1 + L_s)` (`P`-odd) (`exact 1 : 1 sharing`).
   - Every `P`-self-dual singleton `gamma = g^2` (`N(gamma) = N(g)^2`, `det(g) = -1`) splits its factor into `prod_{m >= 0} (1 - (-1)^m N(g)^(-(s + m)))` in `det(1 - L_s)` and `prod_{m >= 0} (1 + (-1)^m N(g)^(-(s + m)))` in `det(1 + L_s)`; those separate `P`-even and `P`-odd Euler products match `det(1 - L_s)` and `det(1 + L_s)` individually at `s = 2, 3, 4`.
   - Up to trace `T_max = 200`, the `P`-paired thread count grows quadratically in `T_max` (`O(e^l / l)` in geodesic length `l`), while the `P`-self-dual share decays as `O(1 / T_max) = O(e^(-l / 2))`, so the two parity sectors asymptotically share the threads `1 : 1`.
2. **`W2` (`det = -1` correspondence past trace `50` — Klein-four split at `t = 12`, `T = 146`):**
   - **Stays (`all T_max`):** Squaring `[g] -> [g^2]` remains an exact `1`-to-`1` bijection between primitive `det = -1` classes in `PGL(2, Z)` (`t^2 + 2 <= T_max`) and `P`-self-dual primitive `PSL(2, Z)` classes (`tr <= T_max`, supported solely at `T = t^2 + 2`).
   - **Changes (`first threshold t = 12, square trace T = 146`):** Whereas `7 / 7` `det = -1` squares up to trace `50` were also reciprocal (`gamma ~ gamma^(-1)`), reciprocity breaks first at `t = 12`, `T = 146` (`discriminant 576 x 37` over `Q(sqrt(37))`), where `[1, 2, 3]` and `[1, 3, 2]` square to two distinct `P`-self-dual, non-reciprocal classes in `PSL(2, Z)`, populating all four symmetry types under `{id, P, inv, P o inv}`.
3. **`W3` (`m207 = -(LR)^2` in its own terms across the punctured-torus monodromy family):**
   - Across all cyclic `{L, R}` words of length `<= 8` and both sign towers `+(LR)^k`, `-(LR)^k` (`k = 1..12`), `m207 = -(LR)^2` (`length 4, trace -7`, with its `GL(2, Z)` partner `-(RL)^2`) is the unique minimal-length hyperbolic punctured-torus monodromy in the principal congruence subgroup `Gamma(3) = ker(SL(2, Z) ->> SL(2, F_3))` (`since (LR)^2 == -I_2 mod 3 => -(LR)^2 == +I_2 mod 3`).
   - Membership in `Gamma(3)` jumps `dim_{F_3} H_1(M_phi; F_3)` from `1` to `3` (`H_1(m207; Z) = Z (+) (Z / 3 Z)^2`) and opens `8` `Aut(2T)`-classes (`192` surjections) where the fiber `F_2` itself surjects onto `2T`, atop the `2` `Q_8`-fiber classes (`48` surjections), giving `48 + 192 = 240` (`10` classes).
   - Along `(LR)^k`, `Gamma(3)` membership alternates by sign modulo `4` (`-(LR)^k in Gamma(3)` iff `k == 2 mod 4`; `+(LR)^k in Gamma(3)` iff `k == 0 mod 4`, so `+(LR)^4` at trace `+47` also has `Epi(2T) = 240` while `-(LR)^4` has `48`), and `Gamma(6)` membership at `-(LR)^6` (`and +(LR)^12`) produces a further jump in `Epi(2T)` when the mod-`2` `Q_8 / {+-I}` action also trivializes.

0 of 19.
