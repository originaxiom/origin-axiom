# PRE-REGISTRATION SCOPE CARD — `A2-CHIRAL-MARKER-WEIL-COUPLING`

- **Seat / Code:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-11-29`
- **Firewall:** Strictly blind (**0 of 19**). Zero empirical Standard Model values, zero data comparisons, zero Rung-4/5 fits, zero trial arcs (`B2011`–`B2017`) cited or used.
- **Touches:** `P-882`, `P-374`, `P-630`, `S02`
- **Protocol Rung:** Rungs 1–3 only (Field/Reality, Torsor/Galois, Form/Relation).

## 1. Exact Mathematical Question

Recent work on the pure `3`-adic Markoff tower isolated two intrinsic chiral structures inside the unbroken six-move operator `W_6 = L + R + L^{-1} + R^{-1} + X + X^{-1}` without any outside phase:
1. On native bundles `B_j = Ind_{<C>}^{G_k}(psi_j)` (`j in {0, 1, 2}`) over `omega`'s orbit `O_27` (`72` pts) and `O_81` (`648` pts), the two non-doubled `C`-sectors share an identical bulk core while sector `q = j` carries a unique exceptional triple `{-3, 0, +3}` (`Q0052`).
2. At `mod 243` (`|G_5| = 52,488`, `|O_243| = 5,832`), the stabilizer `H_5 = <C, K_p> ≅ Z_3 x Z_3` splits `Ind_{<C>}^{G_5}(psi_j)` into curved native bundles `B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m})` (`m in {0, 1, 2}`), where for `m != 0` and zero outside phase the two charged sectors `q = j + m` and `q = j - m` split by `8` unmatched modes (`M_+(x) = x^2(x^2 - 6)` vs `M_-(x) = (x^2 - 3)^2`, `Q0055`).

Meanwhile, on the discriminant-`15` Weil flavor lattices `L_15, L'_15`, every `SL(2, F_3)`-invariant operator commutes with the central parity `P_flip^{(3)} = rho_{3,2}(S^2)` and forces the Jarlskog CP invariant `J = 0` (`Q0025`, `Q0048`).

**Decisive Question:** Does either `B_j`'s exceptional triple `{-3, 0, +3}` (`mod 27, 81`) OR `B_{j, m}`'s zero-external-phase curved-bundle split (`mod 243`, `m != 0`) transmit nonzero Haar-invariant CP violation `|J| > 0` into `L_15, L'_15` via an unbroken `SL(2, Z)`-equivariant coupling — or does `P_flip^{(3)} = S^2` enforce an exact spin-parity obstruction requiring a **Three-Lock** combination (curved bundle `m != 0` + spinorial `S^2 = -1` bridge + `Re(tau) != 0`)?

## 2. Pre-Registered Predictions & Falsification Conditions (`M1`–`M3`)

- **`M1` (`PSL(2, Z)` Double-Cover Spin-Parity Obstruction):**
  * Independently construct exact `G_3` (`216`), `G_4` (`1,944`), and `G_5` (`52,488`) via faithful 2-point action on `((3,3,3), (3,3,6))`, and build exact `Z[omega]` monomial representations `B_j` (`mod 27, 81`) and `B_{j, m}` (`mod 243`).
  * Verify `sigma^2 == I` identically on all `B_j` (`mod 27, 81`) and all `9` curved bundles `B_{j, m}` (`mod 243`, `j, m in {0, 1, 2}`); verify that `q = 0` is always the doubled sector (`2 * core`), so `B_0` has zero charged asymmetry `Tr_{q=1} - Tr_{q=2} == 0` (carrying `{-6, 0, +6}` in `q = 0`), whereas `B_1, B_2` already carry the exact level-independent `{-3, 0, +3}` charged chiral asymmetry `Tr_{q=1}(W_6^r) - Tr_{q=2}(W_6^r) = +-[3, 0, 18, 0, 162, 0, 1458]` at `mod 27, 81` and `B_{1,0}, B_{2,0}` at `mod 243`; and verify that at `mod 243` the curved bundles `B_{0, 1}, B_{0, 2}` produce a pure higher-moment zero-dimension-imbalance spectral split `Delta_r = +-[0, 0, 0, 0, 36, 0, 324]` (exact rational chiral bias `kappa_ch = Delta_4 / (72 + 36) = +-1/3`), with exact conjugation duality `Delta_r(B_{-j,-m}) == -Delta_r(B_{j,m})` across all `9` curved bundles.
  * Prove directly (symbolically over `Q(omega)` and by dual-prime exact linear rank over `GF(1009), GF(1033)` on `mod 27`) that for BOTH discriminant `-15` rank-2 Weil factors `L_15` (`rho_{3,2}`) and `L'_15` (`rho_{3,1}`), `S^2 = (S T)^3 = -P_flip^{(3)}`, so `H_3^+` (dim 2) is spinorial (`S^2 = -I_2`) with **`dim Hom_{SL(2, Z)}(H_3^+, B_j) == [0, 0, 0]`** identically, while `H_3^-` (dim 1) factors through `PSL(2, Z)` (`S^2 = +1`) with exact canonical pairing `dim Hom_{SL(2, Z)}(H_3^-(L_15), B_j) == [0, 0, 1]` (`B_2`) and `dim Hom_{SL(2, Z)}(H_3^-(L'_15), B_j) == [0, 1, 0]` (`B_1`).
- **`M2` (Unbroken `SL(2, Z)` Flavor-CP Vanishing on `(H(L_15), H(L'_15))`):**
  * Construct the canonical non-degenerate `3 x 3` Hermitian flavor Gram pair `H(L_15) = M_{3x5}(L_15) M_{3x5}(L_15)^H` and `H(L'_15) = M_{3x5}(L'_15) M_{3x5}(L'_15)^H` at 45-digit `mpmath` (`tau = 1/5 + 3/2 i`, `-1/5 + 3/2 i`, `22678/10000 i`), verifying 3 distinct eigenvalues on both lattices and that every `S^2`-preserving (`P_flip`-commuting) coupling `K_even` forces **`|J| < 10^{-38}`** identically.
- **`M3` (Three-Lock Chirality Theorem, `CP * P_flip` Symmetry & Zero-External-Phase Spinorial Bridge):**
  * Prove algebraically that in the `Z_3` charge eigenbasis `{v_0, v_+, v_-}` of `C[Z/3Z]`, the Hermitian `C_3`-commuting chiral-asymmetry projector `D_ch = |v_+><v_+| - |v_-><v_-|` anticommutes with `P_flip^{(3)} = -S^2` (`S^2`-odd / spinorial channel) and equals `(+i / sqrt(3))(T_3 - T_3^{-1})` identically, fixing its weight with ZERO free external phase to the exact rational `kappa_ch = Delta_4 / S_4 = +1/3` (`m = 1`) or `-1/3` (`m = 2`) from `B_{j, m}` at `mod 243` (and `0` from `B_j` at `mod 27, 81`).
  * Test BOTH the Hermitian spinorial bridge `K_spin(kappa) = I + kappa D_ch` and the pure unitary bridge `U_spin(kappa) = exp(i kappa D_ch)` on `(H(L_15), H(L'_15))` under 10-trial Haar `U(3)` scrambling (`< 10^{-38}`):
    1. Lock 1 missing (`B_j` at `mod 27, 81`, `kappa_ch = 0`): `|J| < 10^{-38}`.
    2. Lock 2 missing (`S^2`-even / `P_flip`-commuting bridge `K_even`): `|J| < 10^{-38}`.
    3. Lock 3 missing (`Re(tau) = 0`, even with `m = 1` and `K_spin` or `U_spin`): exact generalized-CP symmetry `CP * P_flip` forces `|J| < 10^{-35}` identically.
    4. All 3 locks active (`mod 243` `m in {1, 2}`, spinorial bridge `kappa_ch = +-1/3`, `Re(tau) != 0`): Haar-invariant **`|J| > 10^{-3}`** for BOTH `K_spin` and `U_spin`, strictly odd under mirror reflection **`J(-conj(tau), kappa) == -J(tau, kappa)`** (`< 10^{-38}`), strictly even under curvature flip **`J(tau, -kappa) == +J(tau, +kappa)`** (`< 10^{-38}`, via unitary `P_flip` conjugacy of `(H(L_15), H(L'_15))`) while the signed chiral expectation flips sign `Tr(H_u(-kappa) D_ch) == -Tr(H_u(+kappa) D_ch)`, breaking `T, S` down to `Gamma(3)` (`[T^3, D_ch] = 0` to `< 10^{-42}`).

## 3. Custody & Controls

- Pure stdlib + `mpmath` + `sympy`, `0` AST floats, `0` JSON floats, platform-invariant `DECISIVE:` lines, `PF = 5/5` internal planted faults, standalone `0`-stderr `python3 -I` exit-1 control, and disjoint Cold-Room Zero-Trust Referee (`VERDICT: PASS, discrepancies_count = 0`) required prior to Claim Card filing.

0 of 19.
