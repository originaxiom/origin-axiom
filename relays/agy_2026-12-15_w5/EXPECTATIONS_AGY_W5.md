# Pre-Registered Expectations — `AGY-W5` (Roadmap Step 5 Closure: Joined Mirror-Wall Pairing & Scale-Class Obstruction, `0 of 19`)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Status:** Committed **prior** to authoring or executing any `w5_*.py` script (`expectations committed first`, no claim card, strictly `0 of 19`, zero Standard-Model vocabulary).
- **Direct continuation of:** `AGY-W4` (`7a414492d`), `AGY-C109` (`Q0180 VERIFIED`), `AGY-C93`, and `AGY-C83`.

---

## Pre-Registered Tests and Falsifiable Predictions

### `M1` — Joined Mirror-Wall Test on `Q_216 x Weil(5, r)` and `Q_216 x Q0008`
- **Context:** `AGY-W4` proved that `P: (L, R) <-> (R, L)` normalizes `K_27`, descends to an exact involution `qP` on `Q_216 = O_243 / K_27`, fixes `W_6`'s Schur complement, and conjugates `AGY-C109`'s directed operator `Y_1` by `P Y_1 P^-1 = Y_1^T` (reversing `Im(mu_1)`). Meanwhile, `AGY-W4` proved that `SL(2, F_25)` has `0`-dim commutant in `so(13)`, leaving `T_3 = sigma_3` as the sole unbroken charge operator on `Q0008 + Q0183` Kramers shells.
- **Exact construction:**
  1. On `Weil(5, r)` (`r in {1, 2, 3, 4}` over `Q(zeta_5)`), build the exact `5 x 5` unitary Weil matrices `W_r(L)` and `W_r(R)` (`det(W_r(g)) = 1`, exact algebraic identities `S^2 = -I` or `+I` on even/odd and `(S T)^3 = S^2` checked directly). Check the exact action of `P_gl = [[0, 1], [1, 0]]` (`det = -1`, swapping `L <-> R`) on `W_r(L)` and `W_r(R)`: verify whether `W_r(P_gl g P_gl^-1)` is unitarily equivalent to `W_{-r}(g)` (conjugate complex representation `zeta_5 -> zeta_5^-1`) or `W_r(g)^T` / `W_r(g)^dagger`.
  2. Form the joined directed operator `Y_join(r) = sum_{m in Y_1} M_{Q_216}(m) tensor W_r(m)` on `Q_216 x C^5` (`dim = 1,080`) and its exact `Fix(C) x C^5` (`15 x 15`) boundary Schur complement `S_join(r) = Sigma_DN(6 I - Y_join(r))` over `Q(zeta_5)`.
  3. Form the joined Kramers spinor operator `Y_spin = Y_1 tensor T_3` on `Q_216 x C^2` (`J = i sigma_2 K`, `J T_3 J^-1 = -T_3`).
- **Pre-registered predictions:**
  - `M1a`: Because `P` sends `Y_1 -> Y_1^T` while `P_gl` acts as complex conjugation (`r -> -r mod 5`, preserving quadratic class `{1, 4}` vs `{2, 3}`), there exists an explicit exact unitary/anti-unitary intertwiner `P_join` mapping `Y_join(r)` to `Y_join(r)^dagger` (or `Y_join(-r)^T`) and reversing the skew-Hermitian spectrum of `S_join(r)` identically (`0` residual over `Q(zeta_5)`).
  - `M1b`: On `Y_1 tensor T_3`, `(qP tensor J)` anti-conjugates `T_3 -> -T_3` while transposing `Y_1 -> Y_1^T`, leaving the coupled chiral-charge sign strictly paired with orientation `P` (no intrinsic mirror-wall break without an explicit orientation bit).
  - **Falsifier:** Any nonzero discrepancy preventing exact `P_join` intertwining on `S_join(r)` or `Y_1 tensor T_3`, or any failure of `U(3) x U(5)` basis-scrambling invariance (`< 10^(-12)` / exact rational).

### `M2` — Multi-Step Resolvent & Schur Spectral Ceiling Across `O_27`, `O_81`, `Q_216`
- **Exact construction:** Compute exact `Fraction` boundary Schur complements `Sigma_DN(z I - W_6)` and `Sigma_DN(z I - Y_1)` on `Fix(C)` (`3 x 3`) across integer spectral parameters `z in {6, 7, 8, 9, 10, 12}` on all three tower levels `O_27`, `O_81`, and `Q_216`, plus exact `k`-step powers `T^k` (`k = 1..8`) of the normalized boundary transfer operator `T = I - Sigma_DN(6 I - W_6) / 6`.
- **Pre-registered predictions:**
  - `M2a`: On all three levels (`O_27`, `O_81`, `Q_216`) and all integer `z >= 6`, `Sigma_DN(z I - W_6)` is real symmetric circulant (`0` skew part) with positive spectrum and condition ratio `kappa < 12`, strictly decreasing toward `1` as `z` increases.
  - `M2b`: On `Q_216`, `Sigma_DN(z I - Y_1)` has exact nonzero rational skew part `|c_1 - c_2| > 0` for all `z >= 6`, yet its singular-value ratio `kappa(Sigma_DN(z I - Y_1))` stays strictly bounded (`< 12`) at every integer `z >= 6`.
  - `M2c`: Iterating `T^k` on `Fix(C)` scales the subleading mode as `lambda_sub^k` (`0 < lambda_sub < 1`), showing that multi-decade ratios from graph/Schur operators require either tuning continuous `z` into the spectral pole or choosing an explicit integer step count `k`.
  - **Falsifier:** Any integer `z >= 6` yielding singular-value ratio `>= 12` on `O_27`, `O_81`, or `Q_216`, or nonzero skew part on flat `O_27` / `O_81`.

### `M3` — Class-Wide Monotonic Modular Potential Obstruction on `SL(2, Z) \ H`
- **Exact construction:** Evaluate high-precision (`dps = 50`, zero embedded target coordinates) `SL(2, Z)`-invariant potentials `V_{a,b,c}(tau) = a * F_1loop(tau) + b * E*(tau, 2) + c * E*(tau, 3)` (where `F_1loop(tau) = -ln(y^(1/2) |eta(tau)|^2)` and `E*(tau, s)` is the completed non-holomorphic Eisenstein series) across `5` non-negative combinations `(a, b, c) in {(1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,1,1)}` on `Re(tau) = 0` and `Re(tau) = 1/2` at heights `y in {1, 3/2, 2, 3}`, plus the inverse-balanced family `S_gamma(tau) = F_1loop(tau) + gamma / E*(tau, 2)` for `gamma in {1, 2, 5, 10}`.
- **Pre-registered predictions:**
  - `M3a`: On all `5` non-negative combinations, `|dV/dx| < 10^(-35)` on `Re(tau) in {0, 1/2}`, `dV/dy > 0` for all `y >= 3/2`, `d^2 V/dx^2 < 0` on `Re(tau) = 0` (`universal horizontal ridge`) and `d^2 V/dx^2 > 0` on `Re(tau) = 1/2` (`universal horizontal valley`).
  - `M3b`: For every `gamma in {1, 2, 5, 10}`, `S_gamma(tau)` attains a strictly `2D`-stable minimum (`both Hessian eigenvalues > 0`) exclusively on the mirror boundary `Re(tau) = 1/2` (`never on Re(tau) = 0`), with strictly monotonic height `y*(1) < y*(2) < y*(5) < y*(10)`, proving 1-for-1 trade of depth `y*` against the free continuous parameter `gamma`.
  - **Falsifier:** Any non-negative `(a, b, c)` showing `d^2 V/dx^2 > 0` on `Re(tau) = 0` at `y >= 1`, or any `S_gamma` achieving a `2D`-stable interior minimum off `Re(tau) in {0, 1/2}`.

0 of 19.
