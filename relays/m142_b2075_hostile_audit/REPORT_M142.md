# M142 Hostile Referee Report — `B2075` (`P-917`, `origin/main @ 5c57e138c`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M142.md`](./EXPECT_M142.md) committed prior to fetching/opening `B2075` at `c8f81783a` (`sha256: bbd524c8217ca1fe74ddd384c606f0a27af73816bc2c7583976a9539290bf4c7`).
- **Independent verifier:** [`m142_audit.py`](./m142_audit.py) and raw output [`m142_audit_run.txt`](./m142_audit_run.txt) (zero `main`/builder/SM code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (All Five Questions of `M142`)

### 1. Section 1a — Is Theorem 1a right for every axis and every $D$? (Separate vanishing of degrees $D/2+1, D/2-1, \dots$ and the step from 4th powers)
- **Core algebraic theorem HOLDS (`m142_audit.py` `[M142-1]`–`[M142-2]`):**
  - Separate vanishing of $\operatorname{ch}_{D/2 + 1 - 2r}(F)$ for every $r = 0, 1, \dots$ is sound (when no Green–Schwarz form fields are present), because $\int_{(K3)^r} \hat{A}(R) = (-2)^r \neq 0$ isolates each degree on $M_{D+2-4r} \times (K3)^r$.
  - Verified exact ranks of the 15 charged power polynomials $\{w_a(x)^m\}$ on $\sum x_i = 0$: `m = 1` rank `4` (11 relations), `m = 2` rank `10` (5 relations), `m = 3` rank `14` (1 relation), **`m = 4, 5, 6` rank `15 / 15` (`0` relations)** — explicitly, the coeff of $x_1 x_2 x_3 x_4$ is `24 a_5` (killing all $a_i$) and then $x_1^2 x_2 x_3$ is `12 b_{45}` (killing all $b_{ij}$), valid for all integers/reals on every axis (even with multi-version matter!).
- **Three real catches in §1a:**
  1. **Neutral $\nu^c$ skipped in *"from the fourth powers: no hand is left"*:** $P_4 = 0$ kills only the **15 charged hands** (`a_i = b_{ij} = 0`). The 16th neutral state $\nu^c \in \Lambda^0$ (`hand = +1`) is killed only by the **degree-0 pure gravitational anomaly** ($n_L - n_R = 1 \neq 0$) in $D = 6, 10, 14, \dots$ (and in $D = 8, 12, \dots$, $\nu^c$ is excluded only by *"something charged stands"*).
  2. **In $D = 2$, §1a forgets the pure gravitational anomaly ($n_L - n_R = 0$) AND misses the $n \ge 2$ family (including `3 + 2`!):**
     - §1a writes *"In $D = 2$ only the squares are asked"* (omitting the $F^0$ pure gravitational anomaly $n_L - n_R = 0$ — though exhaustively across $n = 1..7$, every $F^2 = 0$ solution also satisfies $n_L - n_R = 0$!).
     - More sharply, `4 + 1` (`diag(1, -1, -1, -1, -1)`) is unique **only at $n = 1$**! For $n \ge 2$, an entire 1-parameter family **`diag(-1, -1, -1, e^{i\theta}, -e^{-i\theta})`** (`3, 3, 5, 5, 7, 7` solutions for $n = 2..7$) passes BOTH $F^2 = 0$ AND $n_L - n_R = 0$ — including **`3 + 2`** (`diag(-1, -1, -1, i, i)` at $n = 2$, unbroken **$SU(3) \times SU(2) \times U(1)_Y$** with `u^c, nu^c` left-handed and `d^c, e^c` right-handed, `Q, L` gapped!).
  3. **Unstated abelian assumption:** As in `B2071` §2, Theorem 1a assumes $V_A = V_B = I_5$ (so $U(1)^4$ stays gauged).

### 2. Shutting out $D = 2$ by the word "spin" (`E06`) — fair, or one more choice ("not two")? Count it.
- **NOT FAIR AS FREE — IT IS ONE MORE CHOICE (`+1`: "not two" / "spatial rotations exist", $D \ge 3$):**
  - 1+1D ($D = 2$) **already has Weyl spinors** ($\mathrm{Spin}^+(1, 1)$ boost spin $\pm 1/2$; Euclidean $\mathrm{Spin}(2) \to \mathrm{SO}(2)$ double cover with spin $\pm 1/2$ and $-1$ under a $2\pi$ rotation), which `B2075` itself used to define the 2D chiral hand and compute the 2D anomaly!
  - In `E06` (*"in which matter has a spin"*), *"spin"* previously meant *"matter is a spacetime spinor (not a scalar or form)"* — satisfied in $D = 2$. Reinterpreting *"spin"* post-hoc to mean *"spatial rotations exist ($\mathrm{SO}(D - 1) \neq \{1\}$, i.e. $D \ge 3$)"* adds **`+1` binary choice ("not two")**.
  - **Count:** **`15`** choices (+ `1` whole number, `3`) on `B2071`'s list — or **`16`** on the scoreboard (with `S01` flat fields), and **`16`/`17`** if *"no Green–Schwarz form field"* is counted separately (see §4 below).

### 3. Sections 1 and 3 — Anything left proved in 4D and used for $D$? (And the history's own 3)
- **DIRECT REFUTATION OF SECTION 3 ROW 1 FOR `D = 6` — §3 STILL USED `T = 1` (PROVED ONLY IN $D = 4$!) (`m142_audit.py` `[M142-3]`):**
  - §3's table claims for `2, 6, 10, 14, ...`: *"no field of forms can save it: gravity's own part is no product"*.
  - **THAT ASSUMED `T = 1`!** Once $V_T$ is left open as §1a requires (before $D = 4$ is fixed!), take **`V_T = P_{3+2} = diag(+1, +1, +1, -1, -1)`** (valid even with **no axis, $n = 1$**, unbroken **$SU(3) \times SU(2) \times U(1)_Y$**!) in **$D = 6$**:
    - Pure gravitational anomaly: **$n_L - n_R = 8 - 8 = 0$** $\implies$ **gravity's own part `(7 p_1^2 - 4 p_2)` VANISHES IDENTICALLY!**
    - Irreducible $SU(3)^3 \times U(1)_Y$ anomaly: **`0.000000`**!
    - **And the ENTIRE 6D 8-form anomaly polynomial $I_8$ factorizes EXACTLY into ONE single product $X_4 \wedge Y_4$ (`rel err = 5.27e-15`):**
      $$I_8 = \frac{1}{12}\big(18 F_Y^2 - \operatorname{tr}_2 F_2^2\big) \wedge \big(3 \operatorname{tr}_3 F_3^2 + \operatorname{tr}_2 F_2^2 + 54 F_Y^2 - p_1(R)\big)!$$
    - **ONE single 6D Green–Schwarz 2-form field $B_2$ cancels the ENTIRE 6D anomaly of `V_T = P_{3+2}`** (giving the 12 Standard Model forces in $D = 6$ with $Q, L$ opposite-handed to $u^c, d^c, e^c, \nu^c$)! Thus §3's row for $D = 6$ is **FALSE** once $V_T$ is left open!
  - *(Verified §3's other rows for `T = 1`: `D = 8` $e_5 = (u_1 u_2 u_3)(v_1 v_2)$ to `2.49e-13`; `D = 12` $s_7 = -105\,e_5 \sum x_i^2$ to `1.27e-11`.)*
- **Three further 4D / `(D + 3)`-dimensional points:**
  1. `ONE_ALGEBRA` (§5) relies on 4D Weyl conjugation $\overline{S_{D,R}} \cong S_{D,L}$, which holds only for $D \equiv 0 \pmod 4$ (fails in $D = 2, 6, 10, \dots$).
  2. Odd $D = 1, 3, 5, \dots$ have zero perturbative anomalies and are excluded purely by demanding a chiral hand in the further dimensions.
  3. **The history's own 3 dimensions ($D + 3$ total):** `B2075` checks only $D$-dimensional perturbative anomalies (ignoring $(D+3)$-dimensional bulk global/parity anomalies, and ignoring that on $N_{\text{closed}}$ with $b = (1,0,0,0)$ a bulk $(D+3)$-dimensional $p$-form field descends straight to §3's $D$-dimensional Green–Schwarz $p$-form!).

### 4. Section 4 — "A number goes and nothing comes in": is it so?
- **NO — IT IS A GENUINE SIMPLIFICATION (TRADING AN UNBOUNDED INTEGER `4` FOR 1–2 BINARY CHOICES), NOT "NOTHING COMES IN":**
  1. **`"not two"` / spatial rotations exist (`+1`, Question 2).**
  2. **`"no Green–Schwarz form field"` (`+1`, or charged under `"nothing else is there"`):** While `"no extra fermions"` was already implicit in `B2071` §2, excluding Green–Schwarz $p$-form fields was **never** needed in 4D `B2071` (no 4D form field cancels non-abelian $SU(5)^3$), yet §3 — and our new $D = 6$ `P_{3+2}` factorization! — proves it is strictly load-bearing to exclude $D = 6, 8, 12, 16, \dots$.

### 5. Does the page say anywhere more than *"if this matter has a hand and a spin in further dimensions, there are four of them"*?
- **YES — THREE SPECIFIC OVERCLAIMS TO TRIM:**
  1. **Title:** Still says *"all of it with one hand, is free of anomalies in four further dimensions and in no other number of them"* — omits §1a's $D = 2$ branch (and the spatial-spin requirement that shuts it out).
  2. **"Not claimed":** Says *"only that, if this matter has a hand in any, there are four"* — omits **both** *"and a spatial spin (not two)"* **and** *"and nothing else is there (no Green–Schwarz form fields)"*.
  3. **Section 3 table (`2, 6, 10, 14, ...`):** Overclaims *"no field of forms can save it: gravity's own part is no product"* — refuted in **$D = 6$** by `V_T = P_{3+2}` (`n_L - n_R = 0`, exact single-field Green–Schwarz factorization!).
