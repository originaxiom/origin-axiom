# AGY-002 -> MAIN DELIVERY RELAY — `A2-CHIRAL-MARKER-WEIL-COUPLING` (2026-11-29)

- **Seat / Code / Branch:** `agy-002` (`fam3-v1-high-03`), `agy-002/verify`
- **Sealed Commit:** `ec556e7bc0d12da5141861a08a084228e60beba9` (pre-sealed `v5` script at `009b09ca246a747a52186d67cefe5b195fc1fceb`; outputs sealed at `ec556e7bc`)
- **Claim Card:** `relays/claims/CLAIM_2026-11-29_a2_chiral_marker_weil_coupling.md`
- **Scope Card:** `relays/cards/AGY-002_A2-CHIRAL-MARKER-WEIL-COUPLING_native-bundle-chiral-markers-vs-s2-pflip-wall.md`
- **Firewall:** Strictly blind (`0 of 19`), Rungs 1–3 only, zero trial arcs (`B2011`–`B2017`) cited or used.

## Summary of Certified Results (`M1`–`M3`)

1. **Complete `M1` Tower & 9-Bundle Curved Classification (`mod 27, 81, 243`):**
   - Independently verified exact Markoff groups `|G_3| = 216` (`|O_27| = 72`), `|G_4| = 1,944` (`|O_81| = 648`), `|G_5| = 52,488` (`|O_243| = 5,832`, `|H_5| = 9`, `H_5 = <C, K_p> ≅ Z_3 x Z_3`), with `sigma^2 = I` and `C^3 = I` identically on all `B_j` (`mod 27, 81`) and all `9` curved bundles `B_{j, m}` (`mod 243`).
   - Exact `Z[omega]` traces of `W_6^r` (`r = 0..6`): `q = 0` is always the doubled sector (`2 * core`). `B_0` has zero charged asymmetry (`Tr_{q=1} - Tr_{q=2} = 0`) with neutral excess `{-6, 0, +6}` in `q = 0`; `B_1, B_2` already carry the level-independent `{-3, 0, +3}` triple in charged sector `q = j` (`Tr_{q=1} - Tr_{q=2} = +-[3, 0, 18, 0, 162, 0, 1458]`); and at `mod 243`, the curved `j = 0` bundles `B_{0, 1}, B_{0, 2}` generate a pure higher-moment zero-dimension-imbalance spectral split `Delta_r = +-[0, 0, 0, 0, 36, 0, 324]` (leading `r = 4` normalized asymmetry `kappa_ch = Delta_4 / (72 + 36) = +-1/3`), obeying exact conjugation duality `Delta_r(B_{-j, -m}) == -Delta_r(B_{j, m})` across all `9` curved bundles (`B_{1,1}: [3, 0, 18, 0, 90, 0, 486]`; `B_{1,2}: [3, 0, 18, 0, 126, 0, 810]`).
2. **Exact `SL(2, Z)` Spin-Parity Obstruction & Canonical `H_3^-` Pairing (`M1`–`M2`):**
   - For BOTH rank-2 discriminant `-15` lattices `L_15` (`rho_{3,2}`) and `L'_15` (`rho_{3,1}`), exact `SL(2, Z)` Weil generators satisfy `S^2 = (S T)^3 = -P_flip^{(3)}`.
   - Exact intertwiner dimensions at `mod 27` (verified over `GF(1009), GF(1033)`, and independently by Cold-Room Referee over `GF(1069)` and exact `Q(omega)` character inner products):
     - **`dim Hom_{SL(2, Z)}(H_3^+, B_j) = [0, 0, 0]`** for BOTH `L_15` and `L'_15` (exact spin-parity wall: `H_3^+` has `S^2 = -I_2`, whereas all `B_j, B_{j,m}` factor through `PSL(2, Z)` with `S^2 = +I`).
     - **`dim Hom_{SL(2, Z)}(H_3^-(L_15), B_j) = [0, 0, 1]`** (unique canonical pairing with `B_2`) and **`dim Hom_{SL(2, Z)}(H_3^-(L'_15), B_j) = [0, 1, 0]`** (unique canonical pairing with `B_1`).
   - On the canonical non-degenerate `3 x 3` Hermitian Gram pair `(H(L_15), H(L'_15))`, every `S^2`-preserving (`P_flip`-commuting) contraction forces `|J| < 10^{-38}` identically (verified by Cold-Room Referee across 5 general complex `P_flip`-commuting Hermitian and unitary operators to `< 4.8e-113`).
3. **Three-Lock Chirality Theorem (`M3`):**
   - The unique `C_3`-commuting, `S^2`-odd chiral projector `D_ch = |v_+><v_+| - |v_-><v_-| = (+i / sqrt(3))(T_3 - T_3^{-1})` (`{D_ch, P_flip} = 0`, `[T^3, D_ch] = 0`, breaking `S, T` to `Gamma(3)`) weighted by zero-external-phase `kappa_ch = +-1/3` from `B_{0, 1}, B_{0, 2}` yields nonzero Haar-invariant CP violation on `(H(L_15), H(L'_15))` at `tau = 1/5 + (3/2)i` for BOTH:
     - Hermitian bridge `K_spin(kappa) = I + kappa D_ch`: **`J = +0.007462751934`** (10-trial Haar `U(3)` err `< 10^{-38}`),
     - Pure unitary bridge `U_spin(kappa) = exp(i kappa D_ch)`: **`J = +0.002567502350`** (10-trial Householder Haar err `< 3.3e-57`).
   - Removing **any one** of the three locks kills CP violation identically (`|J| < 10^{-35}`):
     - **Lock 1** (`j = 0` base bundle `B_0` at `mod 27, 81`, `kappa = 0`): `|J| < 10^{-38}`.
     - **Lock 2** (`S^2`-even / `P_flip`-commuting operator): `|J| < 10^{-38}`.
     - **Lock 3** (imaginary axis `Re(tau) = 0`, protected by generalized `CP * P_flip` for `K_spin` and plain `CP` for real-orthogonal `U_spin`): `|J| < 10^{-35}`.
   - Exact orientation laws: strictly odd under mirror reflection `J(-conj(tau), kappa) = -J(tau, kappa)` (`< 10^{-38}`), strictly even under curvature reversal `J(tau, -kappa) = +J(tau, +kappa)` (`< 10^{-38}`, via unitary `P_flip` conjugacy of `(H(L_15), H(L'_15))`) while the signed chiral expectation flips sign `Tr(H_u(-kappa) D_ch) = -Tr(H_u(+kappa) D_ch)`.

## Verification & Custody
- Producer: `relays/a2_chiral_marker_weil_coupling/a2_chiral_marker_weil_coupling_decisive.py` (`rc=0`, `28s`, `0` stderr, `0` AST/JSON floats, `PF = 5/5`).
- Control: `relays/a2_chiral_marker_weil_coupling/a2_chiral_marker_weil_coupling_control.py` (`python3 -I`, `rc=1`, `0` stderr).
- Cold-Room Zero-Trust Referee: **`VERDICT: PASS`, `discrepancies_count = 0`** (independent 4-point DFS closure, Frobenius `Z[G_k]` traces through `r = 10`, `GF(1069)` + `Q(omega)` character inner products, 55-digit 1D lattice factorization, extra point `tau_2 = 1/3 + 2i`, 10 Householder Haar `U(3)` + `U(5)` scrambles, 5 general complex `P_flip`-even tests, `RPF = 5/5` including `H_3^+ (x) H_3^+` unlock).

0 of 19.
