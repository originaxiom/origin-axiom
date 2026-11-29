# SCOPE CARD — `A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK` (Pre-Registration, `fam3-v1-high-03`, `0 of 19`)

- **Card ID:** `A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK`
- **Seat / Branch:** `agy-002` (`fam3-v1-high-03`) on `agy-002/verify`
- **Scope:** Strictly `0 of 19`, Rungs 1–3 only, `imports: none`, `relays/` edits only.

## Pre-Registered Hypotheses (`S1`–`S5`)

1. **`S1` (Canonical Metaplectic Pullback & All-`k` `2O`-vs-`2T` Obstruction):**
   - Pulling back `G_k ->> S_4` (`k = 3, 4, 5`; `|G_k| = 216, 1944, 52488`; `3`-group kernels `|K_k| = 9, 81, 2187`) along the binary octahedral double cover `2O -> S_4` (`|2O| = 48`, `Q_S = (i+j)/sqrt(2)`, `Q_C = (1+i+j+k)/2`, `Q_S^2 = Q_C^3 = (Q_S Q_C)^4 = -1`) constructs non-split central `Z/2` extensions `\tilde{G}_k = G_k x_{S_4} 2O` of exact orders `(432, 3888, 104976)` with central `z = \tilde{\sigma}^2 = \tilde{C}^3 = -1` and abelian stabilizers `\tilde{H}_3, \tilde{H}_4 = <\tilde{C}> ~= Z_6` and `\tilde{H}_5 = <\tilde{C}, \tilde{K}_p> ~= Z_6 x Z_3` (`\tilde{K}_p = (K_p, +1)`, order `3`).
   - Dual-prime exact rank over `GF(1009)` and `GF(1033)` at `mod 27` proves `dim Hom_{SL(2,Z)}(H_3^+(L_15), \tilde{B}_j) = dim Hom_{SL(2,Z)}(H_3^+(L'_15), \tilde{B}_j) = [0, 0, 0]` (and `Hom(H_3^-, \tilde{B}_j) = [0, 0, 0]`), matching the all-`k` group-theoretic obstruction (`G_k` has no quotient `A_4`, so `\tilde{G}_k` has no quotient `2T = SL(2, F_3)`). Meanwhile, Frobenius reciprocity and direct character inner products prove exact `2O` spinor multiplicities `Hom(2_s, \tilde{B}_j) = [0, 1, 1]`, `Hom(2_s', \tilde{B}_j) = [0, 1, 1]`, `Hom(4_s, \tilde{B}_j) = [2, 1, 1]` at `m = 0` (and `[0, 0, 0]` for curved `m != 0` at `mod 243`).

2. **`S2` (Single-Tick Factorization, `90`-Degree Walk Swap, & Spinorial Lichnerowicz–Weitzenbock Identity):**
   - For the `\tilde{C}`-commuting Hermitian single-tick spinorial Dirac operator `\tilde{D}_\sigma = i sum_{a=0}^2 \tilde{C}^a \tilde{\sigma} \tilde{C}^{-a}`, verify identically on all `\tilde{B}_j` (`mod 27`):
     `\tilde{W}_+ = (-i \tilde{D}_\sigma) \tilde{C}`, `[\tilde{W}_6, \tilde{W}_ch] = 0`, `\tilde{W}_6|_{q=0} == 0`, `\tilde{W}_6|_{q=1} = -sqrt(3) \tilde{D}_\sigma`, `\tilde{W}_6|_{q=2} = +sqrt(3) \tilde{D}_\sigma`, `\tilde{W}_ch|_{q=0} = +2 \tilde{D}_\sigma`, `\tilde{W}_ch|_{q=1,2} = -\tilde{D}_\sigma`,
     `\tilde{D}_\sigma^2 = 3 I + \tilde{T}_cat` (`M_gold = -\tilde{\sigma} \tilde{C} \tilde{\sigma} \tilde{C}^{-1}`), and `\tilde{W}_6^2 + \tilde{W}_ch^2 = 4 \tilde{D}_\sigma^2 = 12 I + 4 \tilde{T}_cat` (all `< 1e-12`), plus exact `2O` spinor spectra `\tilde{D}_\sigma|_{2_s} = {+-sqrt(6)}` (`q = 1, 2`) and `\tilde{D}_\sigma|_{4_s} = {+-sqrt(3)}_{q=0} (+) {0}_{q=1} (+) {0}_{q=2}`.

3. **`S3` (Bipartite Chiral Grading `\Gamma`, All-`k` McKean–Singer Index, & Anti-Unitary Mirror `\tilde{T}^2 = +I`):**
   - `O_{3^k}` (`mod 27, 81, 243`) is exactly bipartite under `\Gamma = sgn_{S_4}` (`36+36, 324+324, 2916+2916`), obeying `[\Gamma, \tilde{C}] = 0` and `{\Gamma, \tilde{\sigma}} = {\Gamma, \tilde{D}_\sigma} = {\Gamma, \tilde{W}_6} = {\Gamma, \tilde{W}_ch} = 0`, with exact McKean–Singer index `Tr_q(\Gamma) = [+2, -1, -1]` (shifted cyclically to `q = j`) at all three levels `mod 27, 81, 243`, matching explicit zero-mode kernel indices at `mod 27` (`ker_dim = [2, 3, 3]` on `\tilde{B}_0`).
   - Lifted mirror `\tilde{M} = (M_pt, Q_M)` (`Q_M = (i - j)/sqrt(2) in 2O`, `Q_M^2 = -1`, `Q_M Q_C Q_M^{-1} = Q_C^{-1}`, `Q_M Q_S Q_M^{-1} = -Q_S`, `M K_p M^{-1} = K_p^{-1}`) defines an anti-unitary bundle symmetry `\tilde{T} = U_M K` preserving every `\tilde{B}_j` and sector `q` with `\tilde{T}^2 = +I` (not `-I`) and `[\tilde{T}, \tilde{D}_\sigma] = 0`.

4. **`S4` (Exact `Z[\omega]` Trace Towers Across `mod 27, 81` and All `9` Curved `\tilde{B}_{j,m}` at `mod 243`):**
   - Compute exact `Z[\omega]` traces `Tr_q(\tilde{D}_\sigma^r)` (`r = 0..6`, plus `r = 8, 10` on `\tilde{B}_{0,1}`):
     * Level-independent `m = 0` spinorial marker `M_spin = {+-sqrt(6), +-sqrt(3)} (-) {0}` (`\Delta_r = [3, 0, 18, 0, 90, 0, 486]` for `\tilde{D}_\sigma`, `[3, 0, 54, 0, 810, 0, 13122]` for `\tilde{W}_6`).
     * Exact `Z_3` spectral-flow cyclicity across `j = 0, 1, 2` and conjugation duality `\Delta_r(\tilde{B}_{-j,-m}) = -\Delta_r(\tilde{B}_{j,m})` across all `9` curved spinorial bundles `\tilde{B}_{j,m}` (`mod 243`) with universal curvature quantum `C_spin = [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560]`.

5. **`S5` (Exact `mod 243` Spinorial Curvature Multiplet & Chiral Gap-vs-Gapless Splitting):**
   - Exact `1,943 x 1,943` `C`-orbit diagonalization of `\tilde{B}_{0,1}` (`q = 1` vs `q = 2`) proves `1,935` matched eigenvalues and an exact `8` vs `8` unmatched curvature multiplet in `u = \tilde{D}_\sigma^2`:
     * `q = 1` (gapped above `3 - sqrt(3)`): `(u^2 - 6u + 6)^2` (`r = 4` moment `96`, `0` zero modes),
     * `q = 2` (gapless with `2` extra zero modes): `u(u - 3)(u^2 - 9u + 12)` (`r = 4` moment `132`),
     * Exact polynomial difference `(u^2 - 6u + 6)^2 - u(u - 3)(u^2 - 9u + 12) = +9 (u - 2)^2`, exact match to all 6 integer moments `r = 0..10`, and zero-external-phase spinorial curvature ratio `\kappa_spin = (96 - 132)/(96 + 132) = -3/19`.
   - Verified with 10 random Haar `U(72)` basis-scrambling trials (`< 1e-12`), `5/5` internal planted faults, `0` AST/JSON floats, standalone `0`-stderr `python3 -I` exit-1 control, and disjoint Cold-Room Zero-Trust Referee (`0` discrepancies).
