# Relay Report — Card `A2-W1`: Data-Free Second Derivations (`B2035`, `B2041`, `B2040`)

- **Seat / Directive:** `agy-002` (`P-885`, `P-888`, `P-889`), Directive **`M100`** (`origin/main:docs/seats/agy-002.md` @ `ed4d6cbe0`)
- **Scope / Constraints:** Strictly **`0 of 19`** (zero physics data, zero `19`-ledger arguments), zero `main` `verification/*.py` scripts read (`FINDINGS.md` statements only), expectations pre-registered and committed **before** each execution, **`ZERO_NON_RELAY_DIFFS`**.
- **Summary Verdict:** **All three parts (`B2035`, `B2041`, `B2040`) independently CONFIRMED** from first principles.

---

## Part 1 (`B2035`, exact) — Odd Theta Wave & Exact Figure-Eight Stabilizer

- **Pre-registration:** [`EXPECT_A2_W1_B2035.md`](./EXPECT_A2_W1_B2035.md) (`2c9b6007a`)
- **Derivation:** [`a2_w1_b2035.py`](./a2_w1_b2035.py) · **Report:** [`REPORT_A2_W1_B2035.md`](./REPORT_A2_W1_B2035.md)
- **Key Verified Facts:**
  - Direct `H^3` evaluation of the `6` odd spinor theta series (`phi(-x) = -phi(x)` on `O/4O`, `O = Z[w]`) solves `D_{H^3} Psi = 0` (`3.48e-10` vs wrong-orientation control `1.94e+00`) and transforms with weight-0 `SU(2)` automorphy factor `U_D = (c q + d)/|c q + d|` (`S_6` extraction residual `6.00e-16`, `conj_y=True, phase=-1` Fourier match `3.03e-15`; `T1_6`, `Tw_6`, `b0_6`, `E_w_6` `<= 3.84e-15`; `S_6^2 = (S_6 T1_6)^3 = -I_6` `<= 5.53e-15`).
  - The linear Weil representation `G_6 = <S_6, T1_6, Tw_6>` of `SL(2, Z[w])` has order **`61440`** (`-I_6 in G_6`, `|G_6 / {+-I}| = 30720`, index-`4` quotient of `SL(2, Z[w]/8)` because `T_1, T_w` carry eighth-root phases).
  - Among all `4` spin-sign pairs `(+-a, +-b_0)`, ONLY **`(+a, +b_0)`** fixes an odd wave (`sv_min = 1.39e-15`, next `9.47e-01`; flipped-sign pairs `>= 1.01e+00`): `phi_w` supported on `{(1,0): +1, (1,2): +1, (3,0): -1, (3,2): -1}`.
  - **`phi_w`'s exact `(sign+phase)` `SL(2, Z[w])`-orbit has size `24`** (`6` projective `C^*`-lines `{+1,-1,+i,-i}`), and its exact pointwise stabilizer **`Stab_{G_6}(phi_w)` equals `H_6 = <a, b_0>` identically** (`|H_6| = 2560`, `-I_6 not in H_6`, symmetric difference **`0`**, **`index 24` in `SL(2, Z[w])`**, **`12` in `PSL(2, Z[w])`**).
  - **Controls:** Sister `m003` (`Gamma(2) <= pi_1(m003)`) rotates `phi_w` by exact quarter turns (`U(2w) phi_w = +i phi_w`, residual `1.69e-15`; `L(2) phi_w = -i phi_w`, `3.38e-15`). None of the `10` even scalar theta waves is kept (`min_sv >= 0.6294` across all `4` sign pairs; `1_{2O/4O}` signed orbit = `40`).

---

## Part 2 (`B2041`, numerical) — 140-Bundle `D_{H^3}` Zero-Mode Census

- **Pre-registration:** [`EXPECT_A2_W1_B2041.md`](./EXPECT_A2_W1_B2041.md) (`ed8569893`)
- **Solver & Data:** [`a2_w1_b2041.py`](./a2_w1_b2041.py) · [`b2041_140_bundles_results.json`](./b2041_140_bundles_results.json) · [`b2041_140_bundles_plate.json`](./b2041_140_bundles_plate.json) (`plate.py` `0` problems) · **Report:** [`REPORT_A2_W1_B2041.md`](./REPORT_A2_W1_B2041.md)
- **Key Verified Facts:**
  - Built `H_4` (`320`, `20` irreps `4x1, 4x2, 12x5`) and `2T = SL(2, F_3)` (`24`, `7` irreps `1, 1', 1'', 2, 2', 2'', 3`) from first principles and solved `D_{H^3} Psi = 0` via an independent exact-PDE cusp-Fourier collocation solver (`C2` PDE residual `1.29e-11`), enforcing `(a, l)` peripheral periodicity analytically and `b_0`-automorphy at two refinement levels (`K_1=2.2, M_1=72` -> `K_2=2.8, M_2=120`) plus `30` unseen out-of-sample `H^3` points.
  - Across all `140` bundles (`D = 1..15`), zero modes lie in **exactly `8` bundles (`10` zero modes total, `0` ambiguous)**:
    - `1 x 1(lvl2)` (`D=1`, rank **`2`**, `sv2 = 6.89e-06`, `OOS = 4.19e-05`),
    - `3 x 5(i=8)` (`D=15`, rank **`2`**, `sv2 = 4.66e-06`, `OOS = 3.52e-05`),
    - `2'' x 5(i=18)` & `2' x 5(i=7)` (`D=10`, rank **`1` each**, `sv2 = 4.50e-06`, `OOS = 3.82e-05`),
    - `2 x 5(i=15)` (`D=10`, rank **`1`**, `sv2 = 4.91e-06`, `OOS = 3.80e-05`),
    - `2 x sign(lvl2)` (`D=2`, rank **`1`**, `sv2 = 4.81e-06`, `OOS = 3.15e-05`),
    - `2' x 1s_l4(i=9)` & `2'' x 1s_l4(i=19)` (`D=2`, rank **`1` each**, `sv2 = 4.04e-06`, `OOS = 3.14e-05`).
  - Level-2 (`28` bundles, `B2038`): **`2` bundles (`3` zero modes)**.
  - Non-hitting floor across the other `132` bundles: `sv1 >= 2.53e-02`, `sv2 >= 5.89e-03`, `OOS >= 5.15e-01`; wrong-spin control `C1` gives `sv2 = 7.18e-03`, `OOS = 1.56e+00`.

---

## Part 3 (`B2040`, closed form) — `Q(zeta_12)` Hecke-Character Second Wave

- **Pre-registration:** [`EXPECT_A2_W1_B2040.md`](./EXPECT_A2_W1_B2040.md) (`dd0cdcef6`)
- **Derivation:** [`a2_w1_b2040.py`](./a2_w1_b2040.py) · **Report:** [`REPORT_A2_W1_B2040.md`](./REPORT_A2_W1_B2040.md)
- **Key Verified Facts:**
  - Derived all factorizations `a^2 + b^2 = kappa` in `Z[zeta_12]` modulo `<i, 2+sqrt(3)>` up to `|kappa| <= 36` (`272` non-zero `c(kappa)`), and determined the unique surviving order-`8` character `chi` on `F_9^*` x mod-2 sign from unit consistency `chi(u) = u/|u|` + `b_0` automorphy.
  - Second-generator `b_0` automorphy residual on `H^3`: **`1.76e-11`** (`|alpha| = 1.000000`, `D_{H^3}` residual `2.67e-10`; wrong mod-2 sign control `5.39e-01`).
  - Cross-checking against `B2041`'s completely independent numerical `2 x sign(lvl2)` PDE eigenvector gives normalized `H^3` wavefunction discrepancy **`2.82e-05`** (`8.03e-05` on leading `(1, +2)` Fourier mode).

**`0 of 19`.**
