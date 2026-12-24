# M112 — Hostile Referee Audit of `agy-exp` M87 & Hands Counted Per Charge (7D Symplectic Reality)

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M112` (`origin/main` @ `e8a3510f5`, P-892)  
**Target Audited:** `agy-exp`'s `M87` (`agy/self-consistent-loop-2026-11-11 @ 758b6b1f2:relays/m87_protected_wave_hands/FINDINGS_M87.md`) plus `main`'s added point on hands per charge and the 7D symplectic reality condition.  
**Pre-Registration:** [`EXPECT_M112.md`](./EXPECT_M112.md) committed first at `e840bab03` (`sha256: 3528c9dd1bc28f227329050439f115b666728095c2e917524481cf50b2eaf81d`) prior to fetching or opening `758b6b1f2`.

---

## 1. Executive Verdict

1. **`agy-exp` M87 — CORE GROUP-THEORY COUNTS CONFIRMED, TWO CATCHES ON "FOUR FREE SIGNS":**
   - Independently reproduced from our own complete Level-8 Clifford engine (zero `agy-exp` code or `reps.npz`) in [`m112_audit.py`](./m112_audit.py):
     - **Exactly two Gieseking extensions** $(E, \pm X)$ per mirror-kept irreducible bundle (by Schur's lemma, $X^2 = \rho(a)$ fixes $X$ up to $\pm 1$, differing by $\chi_{\text{or}}$).
     - **Exact conjugation partition** among the `24` protected Level-8 bundles: **`6` self-conjugate + `9` conjugate pairs** (`8` turn circles of sizes `[1, 1, 3, 3, 3, 3, 5, 5]`, with the two rank-`10` level-`8` circles — `Circles 2 and 3` — complex conjugates of each other).
     - **Opposite hands on all `9 / 9` conjugate pairs** under the conjugate lift: $S(\bar E, \bar X) = -S(E, X)$.
   - **Two hostile catches on `agy-exp`'s "four free signs":**
     1. **`4` vs `6` on self-conjugate bundles:** Reducing `6` self-conjugate signs to `4` requires an **extra** convention locking the `2T` lifts of `1` and `3` via $\det(X_1) = \det(X_3) = +1$ (so `1 x s` and `3 x s` share a sign for `s in {19, 163}`); as independent flat bundles on $M/T$, there are `6` free signs.
     2. **Missing `9` charge-chirality signs on conjugate pairs:** Because `agy-exp` only sums naive $n_R - n_L$ (ignoring charge), it misses that each of the `9` conjugate pairs still carries one free $\pm 1$ sign ($X_E \mapsto -X_E$), which flips whether its single chiral left-handed Weyl fermion carries charge $E$ or $\bar E$.

2. **`main`'s Added Point (Hands Per Charge & 7D Symplectic Reality) — HOLDS AND IS EVEN STRONGER THAN STATED:**
   - **7D symplectic-Majorana condition (`Cl(1,6)`, verified to `0.00e+00`):** $B_4^* B_4 = +I_4$ (4D Majorana) and $B_3^* B_3 = -I_2$ (3D Kramers) give **$B_7^* B_7 = -I_8$** (symplectic — no single Majorana spinor exists in 7D without a symplectic bundle form $J^* J = -I$).
   - **Exact compatibility on conjugate pairs $E \oplus \bar E$:** With canonical $J = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix}$ ($J^* J = -I$), $\mathcal{C}_7 = (B_7 \otimes J)\circ\text{conj}$ satisfies $\mathcal{C}_7^2 = +I$, preserves $D_7$ (`< 1e-14`), has a **non-vanishing** symmetric Grassmann kinetic matrix (`||M_A^T - M_A|| = 0.00e+00` for $A = 0..6$), and satisfies:
     $$\mathcal{C}_7 (\gamma_5 \otimes m) \mathcal{C}_7^{-1} = \eta\,(\gamma_5 \otimes m) \qquad \text{for } X_{E\oplus\bar E} = \mathrm{diag}(X_E, \eta \bar X_E).$$
     - **Conjugate lift ($\eta = +1$):** `||C7 s - s C7|| = 0.00e+00` — **ALLOWED**, reducing each conjugate pair to **exactly one chiral 4D Weyl fermion**!
     - **Anti-conjugate lift ($\eta = -1$):** `||C7 s + s C7|| = 0.00e+00` — **FORBIDDEN** on $\gamma_5 m = +1$!
   - **New theorem on all `6 / 6` self-conjugate protected bundles (why the 4/6 self-conjugate signs vanish completely):**
     - We computed the exact Frobenius–Schur indicator $\nu_2(\rho) = C^* C$ on all `6` self-conjugate protected bundles: **ALL `6 / 6` are PSEUDOREAL ($\nu_2 = -1$)**, so on $M$ each admits a single-copy $\mathcal{C}_7$ with $\mathcal{C}_7^2 = +I$ — **HOWEVER**, because $S \neq 0$, **ALL `6 / 6` satisfy $C \bar X C^{-1} = -X$**, which forces $\mathcal{C}_7 (\gamma_5 \otimes m) = -(\gamma_5 \otimes m) \mathcal{C}_7$!
     - Thus **the 7D symplectic-Majorana condition is OBSTRUCTED on a single copy of EVERY self-conjugate protected bundle on $M/T$**. Making them real in 7D forces doubling to $\widetilde E_+ \oplus \widetilde E_-$, which is **vector-like** ($S_{\text{tot}} = 0$) with **zero** net chirality and **zero** free signs!
   - **One refinement to `main`'s closing sentence:** The chirality of charge indeed sits **exclusively on the `9` conjugate pairs** (fixed by the group, with the `4` self-conjugate signs completely eliminated by 7D symplectic reality); however, each conjugate pair still retains one free $\pm 1$ sign ($X_E \mapsto -X_E$) choosing whether its single left-handed Weyl fermion has charge $E$ or $\bar E$.

---

## 2. Independent Verification Details ([`m112_audit.py`](./m112_audit.py) / [`m112_audit_run.txt`](./m112_audit_run.txt))

### 2.1 Part 1 — Explicit 7D `Cl(1,6)` Symplectic-Majorana Algebra
- `||B4^* B4 - I_4|| = 0.00e+00` (4D Majorana, flips $\gamma_5 \mapsto -\gamma_5$).
- `||B3^* B3 + I_2|| = 0.00e+00` (3D symplectic/Kramers, flips $\sigma_y \mapsto -\sigma_y$).
- `||B7^* B7 + I_8|| = 0.00e+00` (7D symplectic); `B7 (i Gamma^A d_A)^* B7^-1 == +(i Gamma^A d_A)` for $A = 0..6$ (`< 1e-14`).
- Double-sign cancellation on spinors: `||B7 (g5 (x) sy)^* B7^-1 - (g5 (x) sy)|| = 0.00e+00`.
- Grassmann kinetic matrix $M_A = C_7^T (\gamma^0 \otimes I_2 \otimes I)\Gamma^A$: `max ||M_A^T - M_A|| = 0.00e+00` (symmetric $\implies$ non-vanishing Grassmann kinetic term).
- Conjugate pair $E \oplus \bar E$:
  - Conjugate lift `(X, +X_bar)`: `||C7 s - s C7|| = 0.00e+00`, `||C7 s + s C7|| = 1.84e+00`.
  - Anti-conjugate lift `(X, -X_bar)`: `||C7 s - s C7|| = 1.84e+00`, `||C7 s + s C7|| = 0.00e+00`.

### 2.2 Part 2 — Complete Independent Level-8 Protected Bundle Table & Frobenius–Schur Indicators
- Total protected bundles: `24` (`6` at $L \le 4$, `18` at $L = 8$).
- Conjugation partition: **`6` self-conjugate + `9` conjugate pairs** (`9 / 9` satisfy $S(\bar E, \bar X) = -S(E, X)$).
- Turn circles: `8` circles, sizes `[1, 1, 3, 3, 3, 3, 5, 5]`: `6` self-conjugate circles + **`1` conjugate circle pair** (size `3`, rank `10` = `Circles 2 & 3`).

| Self-Conjugate Bundle (`2T x H_8`) | Level | Rank | $S$ | $\nu_2 = C^* C$ | $C \bar X C^{-1}$ | 7D Symplectic-Majorana on $M/T$ ($\gamma_5 m = +1$) |
|---|---:|---:|---:|---:|---:|---|
| `2 x H4[17]` (`2 x 0`) | 4 (2) | 2 | `-2` | **`-1` (pseudoreal)** | **`-X`** | **OBSTRUCTED** ($\mathcal{C}_7^2 = +I$, $\mathcal{C}_7 s = -s \mathcal{C}_7$) |
| `2 x H4[15]` (`2 x 25`) | 4 | 10 | `-2` | **`-1` (pseudoreal)** | **`-X`** | **OBSTRUCTED** ($\mathcal{C}_7^2 = +I$, $\mathcal{C}_7 s = -s \mathcal{C}_7$) |
| `1 x H8s1_7_2` (`1 x 19`) | 8 | 4 | `+2` | **`-1` (pseudoreal)** | **`-X`** | **OBSTRUCTED** ($\mathcal{C}_7^2 = +I$, $\mathcal{C}_7 s = -s \mathcal{C}_7$) |
| `3 x H8s1_7_2` (`3 x 19`) | 8 | 12 | `-2` | **`-1` (pseudoreal)** | **`-X`** | **OBSTRUCTED** ($\mathcal{C}_7^2 = +I$, $\mathcal{C}_7 s = -s \mathcal{C}_7$) |
| `1 x H8s5_6_12` (`1 x 163`) | 8 | 20 | `-2` | **`-1` (pseudoreal)** | **`-X`** | **OBSTRUCTED** ($\mathcal{C}_7^2 = +I$, $\mathcal{C}_7 s = -s \mathcal{C}_7$) |
| `3 x H8s5_6_12` (`3 x 163`) | 8 | 60 | `+2` | **`-1` (pseudoreal)** | **`-X`** | **OBSTRUCTED** ($\mathcal{C}_7^2 = +I$, $\mathcal{C}_7 s = -s \mathcal{C}_7$) |

---

## 3. Files Delivered

- [`EXPECT_M112.md`](./EXPECT_M112.md) (committed first at `e840bab03`)
- [`m112_audit.py`](./m112_audit.py) & [`m112_audit_run.txt`](./m112_audit_run.txt) — independent 7D `Cl(1,6)` symplectic-Majorana audit + complete Level-8 conjugation & Frobenius–Schur audit
- [`REPORT_M112.md`](./REPORT_M112.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
