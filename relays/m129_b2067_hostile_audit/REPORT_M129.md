# M129 Hostile Referee Report — `B2067` (`P-911`) (`origin/main @ e2381057d`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M129.md`](./EXPECT_M129.md) committed prior to fetching/opening `B2067` at `167164228` (`sha256: 48866d10c08214c50812a74b87d9cf755661cdb1f3623aa4e72c8135b8db6e4d`).
- **Independent verifier:** [`m129_audit.py`](./m129_audit.py) and raw output [`m129_audit_run.txt`](./m129_audit_run.txt) (zero `main` code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `P-905` untouched; `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict (All Six Items of `M129` on `B2067`)

### 1. Sections 1 & 2 — Versions kept up to signs, `T`'s phase, and "exactly one wave"
- **Versions kept up to signs — EXACT (`m129_audit.py` `[1.1]`):** Because $Q_8$ absorbs signs on $(x, y)$, versions form the torus $(x^2, y^2) \in T^2$, and $H$ ($\det H = -1$) fixes $|\det(H^T - I)| = t$ points. On $H_6 = L L P L P L P$ ($t = 6$), all `6` points split into `3` with order-3 phases (effective turn $b = 1/8$, hand $\pm 1$) and `3` requiring a perpendicular quaternion unit ($q_a, q_{ab}$), which turns $u(H_6)$ into a half-turn (`tr(q u) = 0`, hand `0`).
- **Does `T` act with no phase of its own? What if it may have one?**
  - Flatness $T a T^{-1} = H(a), T b T^{-1} = H(b)$ fixes `T` only up to an overall $U(1)$ phase $e^{2\pi i \gamma}$. On an order-$n$ axis ($n = 2$ for trace 6), closing $T^{2n} = -1$ allows any $2n$-th root of unity $\gamma \in \{0, 1/4, 1/2, 3/4\}$.
  - Verified in `[1.1]`: on the `3` half-turn versions, $S = 0$ for all four $\gamma$; **on the `3` quarter-turn versions, $S(\gamma = 0, 1/4, 1/2, 3/4) = [+2, 0, -2, 0]$!** Thus allowing an independent closing-compatible $T$-phase $\gamma_i$ on each version changes the net hand from `+3` to **any integer in `{-3, -2, -1, 0, +1, +2, +3}`** (`0` if $\gamma = 1/4, 3/4$; flipped if $\gamma = 1/2$). Setting $\gamma = 0$ is an explicit premise (*"the moves carried exactly, so that $T$ has the quarter and no phase of its own"*).
- **Is "exactly one wave" (§2) right for the state's own flat connection too, or ONLY for forms?**
  - **ONLY FOR LEVI-CIVITA FORMS (`d + d*`), NOT FOR THE FLAT CONNECTION ON CURVED RUNS!**
  - §2's twisted de Rham cohomology proof ($H^{\text{even}} = \mathbb{C}$, $H^{\text{odd}} = 0$) is sound for **forms** (`d + d*` with Levi-Civita curvature) on every closed run.
  - However, on a **curved** closed orbifold (such as trace 6!), deforming from the **flat** connection on $S \otimes E_{\text{cp}} \otimes \chi$ to the curved **Levi-Civita** connection preserves only the **index** ($n_L - n_R = 1$), NOT the individual kernel dimensions $(n_L, n_R)$: the flat connection can carry extra vector-like zero-mode pairs $(1 + k, k)$ that lift away under Levi-Civita curvature. §2 overstates its conclusion when it claims *"exactly one wave on every closed run"* without restricting to forms (or flat runs).

### 2. Section 3 — Is "the own level is **exactly** five" fair, or chosen because it leaves so few?
- **CHOSEN BECAUSE IT LEAVES SO FEW (ARTIFICIAL SQUARE-FREE FILTER).**
- The Diophantine proof that $\operatorname{odd}(t^2 + 4) = 5 \iff t \in \{1, 4, 6\}$ is airtight.
- **However**, `B2065` §3's actual condition for level `5` ($r^2 \equiv -1 \pmod 5$) is **$5 \mid (t^2 + 4)$** ($t \equiv \pm 1 \pmod 5$, infinitely many traces with unbounded version counts!).
- **Sharp counterexample (`m129_audit.py` `[2.1]`–`[2.2]`):** Even if one demands that **ONLY the prime `5`** divide $\operatorname{odd}(t^2 + 4)$ (no other odd primes!), **$t = 11$** ($11^2 + 4 = 125 = 5^3$, `11` versions) and **$t = 14$** ($14^2 + 4 = 200 = 8 \times 5^2$, verified explicitly on $L^{14} P$: quarter turn $b = 1/8$, **closes with `k = 4` at 4**, and has **`7` versions with a hand**, NOT `3`!) both pass! The bound `<= 3` relies entirely on excluding $5^2$ and $5^3$, which has zero justification in `B2065` §3.

### 3. Section 4 — Must the five things close at all if the field on the five is off (`B2065`)?
- **NO.** Once `B2065` §1 & §4 establish that the gauge field on `T` is off ($V_T = I_5$, *"the five... is not carried round by it"*), nothing in the closed theory requires the $k = 4$ Fibonacci group $F(2, 4) = \mathbb{Z}_5 \rtimes \mathbb{Z}_4$ to be a quotient of $\pi_1(N_{\text{closed}})$.
- Without that unused closing condition, **nothing singles out trace 6** (trace 1 and trace 4 are flat and simpler; and if $5^2$ is not artificially excluded, $t = 14$ ALSO closes at `4`!).

### 4. Section 5 — "Six above and three below" with the split laid on (sign vs order-3 phase)
- Verified in `m129_audit.py` `[3.1]`:
  - **On the $\mathbb{Z}_6 = \mathbb{Z}_2 \times \mathbb{Z}_3$ cover (`T = 1`):** `6` whole generations stand (`12` special points, all 6 characters of $\mathbb{Z}_6$ have $T = +1$ and hand `+1`).
  - **Split by the $\mathbb{Z}_2$ sign `P = diag(1, 1, 1, -1, -1)`:** Dividing the $\mathbb{Z}_6$ cover by $\mathbb{Z}_2$ leaves the $\mathbb{Z}_3$ cover with **`3` whole generations** (all 3 $\mathbb{Z}_3$-characters have hand `+1` on both `u, d, e, nu` and $\chi_{\text{kept}}$-twisted `Q, L`). **Holds.**
  - **Split by the $\mathbb{Z}_3$ phase `W = diag(w, w, w, 1, 1)`:**
    - If you divide the $\mathbb{Z}_6$ cover by $\mathbb{Z}_3$ (putting `W` on $\mathbb{Z}_3$), you land on the $\mathbb{Z}_2$ cover, where **ONLY `2` generations stand — NOT `3`**!
    - If instead you lay `W` on the `3` base versions `{1, w, w^2}` of the closed space itself, **`3` whole generations still stand**, and `W` cyclically permutes `{1, w, w^2}` across `Q` vs `u, d` vs `L, e, nu` (so each generation now gets a constant wave on one sector and flux waves on the others, rather than one all-constant generation + two conjugate flux generations!).

### 5. Section 6 — What speaks against that is missing, and is "what speaks for it" too warm?
- **Three objections missing from §6's list of 7:**
  1. **The $t = 14$ ($5^2$) counterexample:** Even restricting to pure powers of `5` in $\operatorname{odd}(t^2 + 4)$ gives $t = 14$ (quarter turn closing at `4`, **`7` versions with a hand**), breaking the `<= 3` bound.
  2. **Unused $k = 4$ closing:** Because `V_T = I_5` (`B2065`), "the state and the five close together at trace 6" plays no dynamical or topological role in the closed theory.
  3. **Flat connection vs forms on curved trace 6:** §2 proves "exactly one wave" only for Levi-Civita forms, not for the flat connection on curved trace 6.
- **Is "what speaks for it" said too warmly?** Slightly — saying *"5 and 3... come together from one number, 6, and at the one place among the five histories where the state and the five close together"* glosses over both the artificial square-free exclusion of $t = 14$ ($5^2$) and the fact that the $k = 4$ closing of the five is unused once $V_T = I_5$.

### 6. Section 7 — Is the count of premises a trade called a saving again?
- **YES — TWO HIDDEN COSTS DROPPED FROM THE COUNT:**
  1. Replacing the numbers `5` and `3` by the single number `6` still relies on **`SE3`** (the rule *"level = odd part of $t^2 + 4$"*) **plus** the artificial square-free rule (*"exact `5`, not $5^2$"*) — otherwise `6` alone does not produce `5`!
  2. Hand-picking `t = 6` **gives up "no run chosen"** (picking `t = 6` out of infinitely many traces, and still leaving **two** distinct trace-6 runs `L L P L P L P` and `L L L L L L P` unchosen — or else adding two extra yes/no premises: *"odd part is square-free `5`"* AND *"unused $k = 4$ five-group closes"*).
