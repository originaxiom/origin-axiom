# Cold-Room Zero-Trust Referee Verdict — `A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK`

**VERDICT: PASS**

- **Card ID:** `A2-METAPLECTIC-SPIN-TOWER-SINGLE-TICK`
- **Seat / Branch:** `agy-002` (`fam3-v1-high-03`) on `agy-002/verify`
- **Scope:** Strictly `0 of 19`, `relays/a2_metaplectic_spin_tower_referee/` edits only
- **Discrepancies Count:** `0` (`50/50` cross-diff fields matched identically)
- **Blind Referee Runtime:** `26,161 ms` (`python3 -I`)
- **AST Float/Complex Literals:** `0` (`referee_a2_metaplectic_spin_tower.py` and `cross_diff_a2_metaplectic_spin_tower.py`)
- **JSON Float Literals:** `0` (`referee_blind_results.json`, `referee_cross_diff.json`, and Producer `a2_metaplectic_spin_tower_results.json`)

## Cold-Room Chain of Custody & Hashes

| Stage | Artifact / Event | Commit SHA | SHA256 |
|---|---|---|---|
| 1. Pre-seal v1 script | `referee_a2_metaplectic_spin_tower.py` + `SCRIPT_SHA256.txt` (before run) | `74fd7fb57855ce39558110cd86cd538b9c3d8e7a` | `48db9734aebeef3b6863a5b1ae9c113257289a01e8ad914c84363aee21c5f7bb` |
| 2. Pre-seal v2 script | Relative `r=0..6` + spectrum Haar `U(72)` metric (before run; Producer JSON untouched) | `f3697ec6982405ee216096316dc216456d9a2075` | `19dd480d8708c65d8b5bfc71796ec820cfa349be16d24e558bc7273396ba4f5b` |
| 3. Sealed blind output | `referee_blind_results.json` + `OUTPUT_SHA256.txt` (committed UNREAD before opening Producer JSON) | `681fe792792fea854d57ac6105bf5cf3eb309320` | `48e1cd52c44cc9ace3740c4b5c4682d6c79d65f0e57f91716b40271d0473583d` |
| 4. Producer JSON read | `relays/a2_metaplectic_spin_tower/a2_metaplectic_spin_tower_results.json` (Producer code NEVER opened) | `1cff28543` (upstream) | `acf048ef4dd3f53f05f748b9c139283a841f22effa4f39a64e8afc749d418e49` |
| 5. Cross-diff JSON | `referee_cross_diff.json` (`50/50` matched, `0` discrepancies) | this commit | `44e179ba5a2d6e6aace8b6361b591cb73d1a2ebb44e4f05a118a9ba69a0aec68` |

## Disjoint Independent Methods Verified

1. **`S1` (Exact `2O` over `(1/2) Z[\zeta_8]`, 3-Point DFS Pullback `\tilde{G}_k`, Normal Subgroup Lattice, `GF(1069)`, & Direct Character Sums):**
   - Realized `2O` as exact `2 x 2` `SU(2)` matrices with entries in `(1/2) Z[\zeta_8]` (integer 4-tuples mod `\zeta_8^4 + 1 = 0`), verifying `|2O| = 48`, `Q_S^2 = Q_C^3 = (Q_S Q_C)^4 = -I`, `Q_M \in 2O`, and exact `Q(\sqrt{2})` character orthonormality for `2_s, 2_s', 4_s`.
   - Constructed `\tilde{G}_k` (`N = 27, 81, 243`) via independent LIFO **DFS** on the 3-point Markoff tuple `((3,3,3), (3,3,6), (3,6,15))`: exact orders `(432, 3888, 104976)`, base `|G_k| = (216, 1944, 52488)`, exact `3`-group kernels `|K_k| = (9, 81, 2187)`, central `z = \tilde{\sigma}^2 = \tilde{C}^3 = -I` (non-split verified), abelian stabilizers `|\tilde{H}_k| = (6, 6, 18)` (`Z_6, Z_6, Z_6 \times Z_3`), and `K_p = R^{27} L^2 R^3 L^2 R^4` lifting to `(K_p, +I)` of order `3` commuting with `\tilde{C}` and inverted by `\tilde{M}`.
   - Enumerated the complete normal subgroup lattice of `G_3` (`216`, 10 normal subgroups of orders `{1, 3, 4, 9, 12, 36(x2), 72, 108, 216}`): **0** normal subgroups of index `12` (order `18`), proving no `A_4` quotient and hence no `2T = SL(2, F_3)` quotient.
   - Exact Gaussian elimination over the third independent split prime **`GF(1069)`** confirmed `dim Hom_{SL(2,Z)}(H_3^+, \tilde{B}_j) = [0, 0, 0]` (for both `ST` and `TS` identifications) and `dim Hom_{SL(2,Z)}(H_3^-, \tilde{B}_j) = [0, 0, 0]` for both `L_{15}` (`\rho_{3,2}`) and `L'_{15}` (`\rho_{3,1}`), while verifying the Weil group images have exact order `24`.
   - Direct character inner products summed explicitly over ALL `432` elements of `\tilde{G}_3` (`mod 27`) and ALL `104,976` elements of `\tilde{G}_5` (`mod 243`) in exact `Q(\sqrt{2}, \omega)` arithmetic proved `Hom(2_s) = [0, 1, 1]`, `Hom(2_s') = [0, 1, 1]`, `Hom(4_s) = [2, 1, 1]` at `m = 0` and `[0, 0, 0]` for all curved `m = 1, 2`.

2. **`S2` & `S3` (Operator Algebra, Lichnerowicz, `\Gamma` Index, Mirror `\tilde{T}^2 = +I`, & 10 Householder Haar `U(72)` Scramblings):**
   - Verified every `S2` operator identity on `\tilde{B}_0, \tilde{B}_1, \tilde{B}_2` (`mod 27`) to `<= 2.132e-14` (`< 1e-12`), including the exact signs `\tilde{W}_6|_{q=0} = 0`, `\tilde{W}_6|_{q=1} = -\sqrt{3} \tilde{D}_\sigma`, `\tilde{W}_6|_{q=2} = +\sqrt{3} \tilde{D}_\sigma`, `\tilde{W}_{ch}|_{q=0} = +2 \tilde{D}_\sigma`, `\tilde{W}_{ch}|_{q=1,2} = -\tilde{D}_\sigma`, `\tilde{D}_\sigma^2 = 3 I + \tilde{T}_{cat}`, and `\tilde{W}_6^2 + \tilde{W}_{ch}^2 = 4 \tilde{D}_\sigma^2 = 12 I + 4 \tilde{T}_{cat}`.
   - Verified `2O` irrep spectra directly on `SU(2)` and `Sym^3(SU(2))`: `2_s, 2_s' -> {\pm\sqrt{6}}` (`q = 1, 2`, residual `8.882e-16`), `4_s -> {\pm\sqrt{3}}_{q=0} (+) {0}_{q=1} (+) {0}_{q=2}` (max residual `4.441e-16`).
   - Verified exact bipartite counts `(36, 36)`, `(324, 324)`, `(2916, 2916)`, exact McKean–Singer index `[+2, -1, -1]` (shifted to `q = j`) at all three levels and all 9 `mod 243` bundles, matching explicit zero-mode kernel indices at `mod 27` (`ker_dim = [2, 3, 3]` on `\tilde{B}_0`, `[3, 2, 3]` on `\tilde{B}_1`, `[3, 3, 2]` on `\tilde{B}_2`) and `mod 81` (`ker_dim = [2, 3, 3]` on `\tilde{B}_0`).
   - Verified explicit anti-unitary mirror `U_M` on `\tilde{B}_0, \tilde{B}_1, \tilde{B}_2` (`\tilde{T}^2 = +I`, `[\tilde{T}, \tilde{D}_\sigma] = 0`, `\tilde{T} \tilde{C} \tilde{T}^{-1} = \tilde{C}^{-1}`, `[\tilde{T}, \Gamma] = 0`, max residual `2.831e-15`).
   - Ran 10 independent Diaconis–Shahshahani **Householder-reflection** Haar `U(72)` scramblings (seed `20261129`, no QR): max unitarity err `2.220e-15`, max spectrum err `3.375e-14`, max relative trace err (`r = 0..6`) `3.889e-13`, max abs trace err (`r = 0..2`) `2.984e-13`, max Lichnerowicz err `1.243e-14`, max walk-sum-sq err `1.066e-14`, max McKean–Singer err `6.230e-15`, max `\tilde{T}^2` err `4.219e-15` (all `< 1e-12`).

3. **`S4` & `S5` (Exact Frobenius Group-Ring Traces & Independent DFS-Gauge `scipy.linalg.eigh`):**
   - Computed exact integer Frobenius group-ring traces `Tr(\tilde{C}^c \tilde{D}_\sigma^r)` over `\tilde{G}_k` (`r = 0..6` at `mod 27, 81`; `r = 0..10` across all 9 curved bundles at `mod 243`): exact `m = 0` level-independent marker `[3, 0, 18, 0, 90, 0, 486]` (`\tilde{D}_\sigma`) and `[3, 0, 54, 0, 810, 0, 13122]` (`\tilde{W}_6`), exact `Z_3` spectral-flow cyclicity, exact conjugation duality `\Delta_r(\tilde{B}_{-j,-m}) = -\Delta_r(\tilde{B}_{j,m})`, and universal curvature quantum `C_{spin} = [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560]`.
   - Independently built `mod 243` `\tilde{B}_{0,1}` (`q = 1, 2`) in **DFS coset gauge** and diagonalized via **`scipy.linalg.eigh`** in BOTH chiral blocks (`971 x 971`, `972 x 972`) and full `1,943 x 1,943` cross-check (`chiral_vs_full` max diff `5.226e-14`):
     * `1,935 / 1,943` matched (`967` in `\Gamma = +1`, `968` in `\Gamma = -1`, max diff `2.132e-14`).
     * Exact `8` vs `8` unmatched multiplets: `(u^2 - 6u + 6)^2` (`q = 1`, `u`-root err `9.326e-15`, `r = 4` moment `96`, `7` zeros = `3_+ + 4_-`, `zero_idx = -1`) vs `u(u - 3)(u^2 - 9u + 12)` (`q = 2`, `u`-root err `7.994e-15`, `r = 4` moment `132`, `9` zeros = `4_+ + 5_-`, `zero_idx = -1`), directly confirming the `2` extra zero modes in `q = 2` are an opposite-chirality `(+1, -1)` curvature pair.
     * Exact polynomial difference `+9(u - 2)^2`, exact Newton–Girard match to `[0, 0, -36, -432, -4068, -34560]`, exact `\kappa_{spin} = -3/19`.

4. **`RPF1`–`RPF5` (`5/5` Independent Referee Planted Faults Caught):**
   - `RPF1`: Wrong `S_4` double cover `GL(2, F_3) \cong \tilde{S}_4^-` (`S^2 = +I \neq -I`, order `48`) caught.
   - `RPF2`: Wrong `q = 1` sign `+\sqrt{3} \tilde{D}_\sigma` for `\tilde{W}_6|_{q=1}` caught (`residual = 1.155e+00`).
   - `RPF3`: Wrong quartic candidates (`P_2 + 1` matching `r = 0..6` and failing at `r = 8, 10`; `u(u-3)(u-6)(u-2)`; `u(u-4)(u^2-8u+3)`) all caught.
   - `RPF4`: Wrong `2T` lift assumption (`(-Q_S Q_C)^3 \neq +I`, `0` index-12 normal subgroups in `G_3`, `[0, 0, 0]` `GF(1069)` ranks) caught.
   - `RPF5`: Wrong bosonic `q = 0` vanishing (`norm = 2.000e+00`) and wrong Kramers `\tilde{T}^2 = -I` (`err = 2.000e+00`) both caught.
