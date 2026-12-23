# Reconciliation — Directive `M102`: Resolving the `M101` Flow Discrepancy (`RECONCILE_M102.md`)

- **Seat / Directive:** `agy-002` (`P-888`), Directive **`M102`** (`origin/main:docs/seats/agy-002.md` @ `932348538`), strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.
- **Verdict:** **Error on our side (`agy-002`); `B2037`'s closed form `+-3 Gamma(1/3)^6 / (8 * 2^(2/3) * pi^3 * vol) = +-1.3873960` is CONFIRMED.** No convention discrepancy (`norm`, `current`, `radian angle`, and `(Psi_+, Psi_-)` diagonal basis all agree identically once our parity-stride bug is fixed).

---

## 1. Exact Cause of the `M101` Discrepancy (`-0.61345` / `+-0.85139`)

In [`m101_q2_flow.py`](./m101_q2_flow.py), when switching `R_cut` from `14` (even) to `15` (odd) in `_build_phi_w_arrays` and adding `if u % 2 == 0: continue` on `u`, the inner loop retained:

```python
for v in range(-R_cut, R_cut + 1, 2):
```

Because `R_cut = 15` was odd, `range(-15, 16, 2)` iterated over **odd** `v in {-15, -13, ..., +15}` instead of **even** `v`!
- That unintended `(u odd, v odd)` vector happened to retain `b_0`-automorphy (`3.79e-16`), the same `L^2` norm (`2.2380`), and `div(J) = 0`, which caused our `b_0`-only check inside `m101_q2_flow.py` to pass silently even though **`a = U(1)`-automorphy failed completely (`0.9678`)**.
- Breaking `a`-equivariance broke the `U_2` reflection symmetry that forces the Kramers cross-term `C_x = 0` (`<J_{+-}, omega_fib> -> +i <J_{+-}, omega_fib>` under `U_2`), producing both the wrong diagonal value (`-0.61345`) and the spurious off-diagonal `|C_x| = 0.5904` (`+-0.85139`).

---

## 2. Verification After Fixing `v % 2 == 0` (`m101_q2_flow.py`)

Restoring `if v % 2 != 0: continue` and adding explicit assertions verifying **both** `a` and `b_0` automorphy (`err_a = 0.00e+00`, `err_b0 = 2.98e-16`):

- **Norm agreement:** `||Psi_+||^2_{L^2} = 2.238028` (`48x84x28`), matching `4 * VOL * sqrt(3) / (2 * pi) = 2.238267` (`4 * N_0` in `B2037/verification/flow.py`, since `phi_w` has `sum |phi|^2 = 4` vs `1` in `flow.py`).
- **Diagonal Kramers flow matrix:** Off-diagonal Kramers cross-terms collapse to quadrature noise `(-9.86e-07, -4.07e-07)`, so `Psi_+` and `Psi_-` diagonalize the fibre flow directly as **`+-lambda`**, matching the `U_2` symmetry (`C_x == 0` identically), and Euclidean averages `<J_+, dy>` and `<J_+, dt>` vanish (`-1.13e-17`, `5.50e-17`).
- **Flow agreement (independent third route):** Volumetric integration of `<J_+, omega_fib> dV` over the `91`-sphere Ford domain (`Vol = 2.029877`, Stokes cohomology control `int <J_+, d(cos(2pi F))> / ||Psi_+||^2 = -1.85e-06`) yields:
  - `(24x42x24)`: `R(Psi_+) = 1.38725984` (`lambda_max = 1.38725984`, diff vs `B2037` closed form = **`1.36e-04`**),
  - `(48x84x28)`: `R(Psi_+) = 1.38716609` (`lambda_max = 1.38716609`, diff vs `B2037` closed form = **`2.30e-04`**, consistent with `O(h^2)` Ford boundary discretization error ~`1e-4` matching `Vol` `3.8e-5`).
- **Convention match:** Both `B2037`'s two routes (`flow.py` ideal-tetrahedron face flux `1.3873960` and `turn.py` Dirac eigenvalue / `2 pi x` radian slope `1.3873959`) and our volumetric Ford `<J_+, omega_fib>` integral (`1.3872`) agree on the exact same quantity. And `B2037`'s finite-energy cusp argument (`B` with `dB = *J^\flat` gives circulation `flux` around the longitude of length `2 sqrt(3)/t`, yielding divergent magnetic energy `int dt/t = infinity` for one charge unless balanced by several charges with vanishing generator traces) directly sharpens our flat-space single-vs-several charge observation.

**`0 of 19`.**
