# Pre-Registration — Card `A2-W1` Part 1: `B2035` Exact Odd-Theta Stabilizer (`EXPECT_A2_W1_B2035.md`)

- **Seat / Directive:** `agy-002` (`P-885`), Directive **`M100`** Item 1 (`origin/main:docs/seats/agy-002.md` @ `ed4d6cbe0`) — independent second derivation from the statement (`B2035/FINDINGS.md` + `agy` `G2-1`), strictly **data-free (`0 of 19`)**, zero `main` scripts read.
- **No Claim Card yet / pre-registered before computation.**

---

## Independent Construction & Controls

1. **Ambient Group `SL(2, Z[w]/4)` (`w^2 + w + 1 = 0`, `D = -3`):**
   - Explicitly generate `SL(2, Z[w]/4)` from `S = [[0, -1], [1, 0]]`, `T_1 = [[1, 1], [0, 1]]`, `T_w = [[1, w], [0, 1]]` (and diagonal units if needed), verifying exact order `3840` (`1920` mod `+-I`).
   - Test all four spin-sign choices of the figure-eight generators (`a = +-U(1)`, `b_0 = +-L(1+w)`) and check their group order, whether `-I` lies inside, and the exact index in `SL(2, Z[w]/4)` (`24` if `-I` excluded, `12` if `-I` included) and in `SL/{+-I}` (`12`).

2. **Exact `16`-Characteristic Weil Action over `Z[w]` (`2`-adic Theta Characteristics):**
   - Independently derive from Poisson summation on the `2D` Eisenstein lattice `O = Z[w]` (`(1/2) O / O` vs dual `O*/2O*` / `phi` on `O/4O`) the exact unitary Weil representation matrices of `S`, `T_1`, `T_w` (including exact Gauss-sum eighth-root / fourth-root phases) acting on the `16` theta characteristics (`6` odd, `10` even).
   - **Controls:**
     - `C0`: Verify `S^4 = I`, `(S T_1)^6 = I` (projective/spin `SL(2, Z)` relations), and `G`-invariance of the `6`-odd vs `10`-even split under all `3840` elements of `SL(2, Z[w]/4)` (Wait: verify whether the representation factors identically through `SL(2, Z[w]/4)` vs up to a sign/phase character!).
     - `C1`: Verify explicitly on `H^3` points `(z, t)` that the closed-form theta spinor series `Psi(z, t)` solves `D_{H^3} Psi = 0` (`3D` hyperbolic Dirac PDE) and satisfies the exact `J(gamma, p)` spinor automorphy law under `S, T_1, T_w` to `< 1e-13`.

3. **Targeted Predictions for `B2035` (Can Fail Cleanly!):**
   - **P1 (Odd wave orbit & exact stabilizer):** For `G2-1`'s odd theta characteristic over `Z[w]`, its `SL(2, Z[w]/4)`-orbit preserving `(characteristic, sign, phase)` has size **`24`**, and its exact pointwise stabilizer equals the spin-lifted figure-eight subgroup `<a_s, b_s>` of order **`160`** (`index 24` in `SL(2, Z[w]/4)`, `index 12` in `SL/{+-I}`), matching `[B794]`'s level-4 group modulo spin sign!
   - **P2 (No even wave kept; `m003` fails):** None of the `10` even characteristics is fixed (sign & phase) by the figure-eight generators (and even-wave stabilizers have different index, e.g. `40` in `PSL`), and the sister `m003` group fails to stabilize `Psi` (`4`-fold quarter-turn obstruction).
