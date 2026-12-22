# `AGY-L3` Pure-Listening Findings: What the Moves Do at Level `7` Inside the Full Odd-Prime Family (`M47`, `0 of 19`, No Claim Card)

**Date:** `2026-12-22` · **Seat:** `agy` (`agy/cusp-action-2026-11-20`) · **Prompt:** `docs/seats/agy.md` `M47` (`docs/THE_PATH.md` Row `4`) · **Data-free:** `0 of 19` · **No claim card.**

**Custody & check labels:** Whole-family pure-listening exploration across odd primes `p = 3..59`, sealed by a pure-stdlib zero-float cyclotomic producer over $\mathbb{Q}(\zeta_p)$ (`l3_level7_moves_producer.py`), `recomputed independently` by a disjoint cold-room `NumPy`/`SymPy` countercheck (`l3_countercheck.py`, `0` discrepancies, Haar basis-scrambling invariance `< 10^{-12}`), and `tested against planted errors, with the count` (`3` planted faults caught in standalone pure-stdlib `l3_control.py`, exiting `1` with `0` stderr bytes under both `-B` and `-I -B`). Two `M45` `plate-data/1` JSON files are attached beside the outputs (`plate.seat_data_problems == []`). Note on pre-registration: the level-7 patterns below were discovered in pure-listening exploration first and then proved algebraically; this report does not claim `expectations committed first`.

---

## 1. Plain-Terms Summary: What Changes at Level `7`, and What Does Not

The moves $L = \begin{pmatrix}1&1\\0&1\end{pmatrix}$ and $R = \begin{pmatrix}1&0\\1&1\end{pmatrix}$ generate $\mathrm{SL}(2, \mathbb{F}_p)$ for every odd prime $p$, with $S = L^{-1} R L^{-1} = \begin{pmatrix}0&-1\\1&0\end{pmatrix}$, central element $-I = S^2$, order-$6$ element $C_\omega := L R^{-1}$ ($C_\omega^3 = -I$), order-$3$ rotation $C_3 := (-I) C_\omega$ ($C_3^3 = I$), hyperbolic word $A = L R$, outer/inner mirror involution $\tau(L, R) = (R, L)$ ($\tau = \begin{pmatrix}0&1\\1&0\end{pmatrix}$), and the three $C_3$-cycled cusp shears $P_1 = L$, $P_2 = R^{-1} = C_\omega L C_\omega^{-1}$, $P_3 = C_\omega^2 L C_\omega^{-2} = L R^{-1} L^{-1}$. They form the normal stereo walk operators
$$W_+ = P_1 + P_2 + P_3, \qquad W_- = W_+^\dagger, \qquad W_6 = W_+ + W_-, \qquad W_{\mathrm{ch}} = \frac{W_+ - W_-}{i}, \qquad [W_+, W_-] = 0.$$
Listening to these operators on the canonical unitary Weil space $\mathbb{C}^p = \rho_{p, r}^+ \oplus \rho_{p, r}^-$ (`dim (p+1)/2 + (p-1)/2`) across all `16` odd primes $p \in [3, 59]$ (and proved for all odd primes $p \ge 3$ to infinity) gives a sharp four-part report in the object's own terms:

1. **Exact `-I` parity flip, complex simple triplet, and collapse of mirror $\tau$ onto complex conjugation ($p = 7$ vs $p = 5$):**
   - At **$p = 5$** ($p \equiv 1 \pmod 4$, $\left(\frac{-1}{5}\right) = +1$): the even half $\rho_5^+$ (`dim 3`) is projective (`-I = +1`, Frobenius–Schur `FS = +1`, real $\mathrm{PSL}(2, \mathbb{F}_5) \cong A_5$), the odd half $\rho_5^-$ (`dim 2`) is spinorial (`-I = -1`, `FS = -1`, quaternionic $2I$), and $\tau$ is **inner** on both halves (`<tau(rho), rho> = 1`, fixing all `9 / 9` conjugacy classes of $\mathrm{SL}(2, \mathbb{F}_5)$).
   - At **$p = 7$** ($p \equiv 3 \pmod 4$, $\left(\frac{-1}{7}\right) = -1$): $-I$ flips parity. The **odd half $\rho_7^-$ (`dim 3`)** is projective (`-I = +1`, $\det \equiv +1$ across all `336` group elements, embedding the simple Klein group $\mathrm{PSL}(2, \mathbb{F}_7) \cong \mathrm{GL}(3, \mathbb{F}_2)$ of order `168` into $\mathrm{SU}(3)$), while the **even half $\rho_7^+$ (`dim 4`)** is spinorial (`-I = -1`). **Both** halves are genuinely complex and non-self-dual (`FS = 0`), and because $-1 \notin (\mathbb{F}_7^*)^2$, the **mirror involution $\tau$, complex conjugation, and the Weil quadratic-character switch $r \mapsto -r$ collapse into one single outer involution** (`<tau(rho), rho> = 0`, `<tau(rho), rho*> = 1`).
   - Across **all `11` irreducible representations** of $\mathrm{SL}(2, \mathbb{F}_7)$ (`6` projective: `1, 3, 3*, 6, 7, 8`; `5` spinorial: `4, 4*, 6_a, 6_b, 8_s`), $\tau$ fixes `7` of the `11` conjugacy classes and swaps only the `2` parabolic class pairs (`L <-> L^3`, `-L <-> -L^3`, size `24` each). By Brauer's permutation lemma, **only the four Weil irreps `(3, 3*)` and `(4, 4*)` are non-mirror-invariant**; all `7` remaining irreps of $\mathrm{SL}(2, \mathbb{F}_7)$ are $\tau$-invariant with $\operatorname{tr}(W_{\mathrm{ch}}) = 0$ and $\pm$-symmetric $W_{\mathrm{ch}}$ spectra.

2. **All-Primes-to-Infinity Theorem: $W_{\mathrm{ch}}$ is semi-definite on the Weil space if and only if $p \in \{3, 7\}$.**
   - Because $P_1, P_2, P_3$ are conjugate to $L$ in $\mathrm{SL}(2, \mathbb{F}_p)$, exact quadratic Gauss sums give for every odd prime $p \ge 3$:
     - $p \equiv 1 \pmod 4$: $\operatorname{tr}(W_{\mathrm{ch}}|_{\rho_{p,r}^\pm}) = 0$, $\pm$-symmetric $W_{\mathrm{ch}}$ spectrum, and exact $q = 1 \leftrightarrow q = 2$ degeneracy of $W_6$ (`W6_split = 0`).
     - $p \equiv 3 \pmod 4$: $\operatorname{tr}(W_6|_{\rho_{p,r}^\pm}) = \pm 3$ and $\operatorname{tr}(W_{\mathrm{ch}}|_{\rho_{p,r}^\pm}) = 3 \left(\frac{2r}{p}\right) \sqrt{p}$ (positive at $r = 1$ for $p \equiv 7 \pmod 8$, negative for $p \equiv 3 \pmod 8$, flipped by $\tau: r \mapsto -r$), breaking $q = 1 \leftrightarrow q = 2$ pairing even in the mirror-even walk $W_6$.
   - Combining the exact trace-square lower bound $\operatorname{tr}(W_{\mathrm{ch}}^2|_{\rho_p^\pm}) \ge 3p - 24$ ($p \ge 7$) with the operator-norm semi-definiteness ceilings $\operatorname{tr}(W_{\mathrm{ch}}^2) \le 9\sqrt{3p}$ (odd half, impossible for all $p \ge 43$ since $(p - 8)^2 > 27p$) and $\operatorname{tr}(W_{\mathrm{ch}}^2) \le 18\sqrt{p}$ (even half, impossible for all $p \ge 53$ since $(p - 8)^2 > 36p$), together with exact `Fraction`-interval certified positive and negative diagonal entries $(W_{\mathrm{ch}})_{x,x}$ for every $p \equiv 3 \pmod 4$ in $11 \le p \le 47$ (`11, 19, 23, 31, 43, 47`), proves for **every odd prime $p \ge 3$ to infinity** that $W_{\mathrm{ch}}$ is semi-definite on $\rho_p^-$ (and on $\rho_p$) **if and only if $p \in \{3, 7\}$**.
   - At $p = 3$, $\dim \rho_3^- = 1$ is abelian; **`p = 7` is the unique prime where $\rho_p^-$ is non-abelian and $W_{\mathrm{ch}}$ is semi-definite on the entire Weil space** (positive semi-definite on $\rho_{7, +1}$, negative semi-definite on its mirror twin $\rho_{7, -1} = \overline{\rho_{7, +1}}$).

3. **Exact integer level-7 spectra, universal $C_3$-sector phase lock, and an exact zero mode on $\rho_7^+$:**
   - Rescaling by $\sqrt{7}$ brings $\widetilde{W}_{\mathrm{ch}} = \sqrt{7}\, W_{\mathrm{ch}} = -G(1, 7)(W_+ - W_-)$ strictly inside $M_7(\mathbb{Q}(\zeta_7))$. All four characteristic polynomials on $\rho_{7, +1}^\pm$ have pure integer coefficients and share the identical quadratic discriminant **`21 = 3·7`**:
     - $\chi_{W_6|_{\rho_7^+}}(x) = x^2 (x^2 - 3x - 3)$ (roots `0, 0, (3 ± sqrt(21))/2`, $q = 1 \leftrightarrow 2$ split = $\sqrt{21}$),
     - $\chi_{W_6|_{\rho_7^-}}(x) = (x + 4)(x^2 - x - 5) = x^3 + 3x^2 - 9x - 20$ (three **distinct** roots `-4, (1 ± sqrt(21))/2`, $q = 1 \leftrightarrow 2$ split = $\sqrt{21}$ — contrasting with level-5 $\rho_5^+$ where inner $\tau$ forces a `2`-fold degeneracy on $q = 1, 2$),
     - $\chi_{\sqrt{7}\, W_{\mathrm{ch}}|_{\rho_7^+}}(y) = y (y - 14)(y^2 - 7y + 7) = y^4 - 21y^3 + 105y^2 - 98y$ (roots `0, 14, (7 ± sqrt(21))/2 >= 0`),
     - $\chi_{\sqrt{7}\, W_{\mathrm{ch}}|_{\rho_7^-}}(y) = y (y^2 - 21y + 105)$ (roots `0, (21 ± sqrt(21))/2 >= 0`).
   - Both halves share identical first and second moments: $\operatorname{tr}(\sqrt{7}\, W_{\mathrm{ch}}) = +21$ and $\operatorname{tr}(W_{\mathrm{ch}}^2) = 33$ on both $\rho_7^+$ (`dim 4`) and $\rho_7^-$ (`dim 3`).
   - From the exact $\mathrm{SL}(2, \mathbb{Z})$ relation $L = (-I) C_\omega^{-1} S = C_3^{-1} S$, $W_+|_{\Pi_q} = 3 \omega^{-q} \Pi_q S \Pi_q$ locks the $C_3$-sectors identically: on projective $\rho_{7,+1}^-$, $W_{\mathrm{ch}}|_{\Pi_0} = 0$ and $W_{\mathrm{ch}}^2 = 3 W_6^2$ on $q = 1, 2$, with $|W_+| = |W_6|$ locked in the upper half-plane at exact phase $+\pi/3$ on $q = 1$ ($W_+ = \frac{1+\sqrt{21}}{2} e^{+i\pi/3}$) and $+2\pi/3$ on $q = 2$ ($W_+ = \frac{\sqrt{21}-1}{2} e^{+2i\pi/3}$) — flipping to $-\pi/3, -2\pi/3$ on mirror twin $\rho_{7,-1}^-$; on spinorial $\rho_{7,+1}^+$, $W_6|_{\Pi_0} = 0$ and $3 W_{\mathrm{ch}}^2 = W_6^2$ on $q = 1, 2$. Inside the $2$-dimensional $q = 0$ sector of $\rho_7^+$, `W_+` and `W_-` share an **exact `1`-dimensional simultaneous zero mode** $W_+ v_0 = W_- v_0 = 0$ (`ker(W_+) = 1`, absent at `p = 3, 5`).
   - Exact tensor algebra of $\rho_7^-$ (`3`): $\mathbf{3} \otimes \mathbf{3} = \mathbf{6}_S \oplus \overline{\mathbf{3}}_A$ (zero symmetric quadratic invariant `<3 x 3, 1> = 0`; unique cubic determinant invariant `<3^3, 1> = 1`), $\mathbf{3} \otimes \overline{\mathbf{3}} = \mathbf{1} \oplus \mathbf{8}$, $\mathbf{4} \otimes \overline{\mathbf{4}} = \mathbf{1} \oplus \mathbf{7} \oplus \mathbf{8}$, $\mathbf{3} \otimes \overline{\mathbf{4}} = \mathbf{4} \oplus \mathbf{8}_s$, $\mathbf{3} \otimes \mathbf{4} = \mathbf{6}_a \oplus \mathbf{6}_b$.

4. **What does NOT change at level `7` (mirror-even carriers and the mirror bit):**
   - The Weil construction generates both conjugate square classes $\rho_{7, +1}$ and $\rho_{7, -1} = \overline{\rho_{7, +1}} \cong \tau(\rho_{7, +1})$ symmetrically (`tr(sqrt(7) W_ch)` flips from `+21` to `-21`).
   - Every mirror-even native carrier at level `7` stays strictly even under $\tau$:
     - **Twisted quadratic cover `Leg(7)^-` (`dim 8`, odd part of $(\mathbb{F}_7^2 \setminus \{0\}) / (\mathbb{F}_7^*)^2$):** exact `8 x 8` integer characteristic polynomials prove $\chi_{W_6|_{\mathrm{Leg}(7)^-}}(x) = [x^2(x^2 - 3x - 3)]^2$ and $\chi_{i W_{\mathrm{ch}}|_{\mathrm{Leg}(7)^-}}(x) = x^2(x^2 + 28)(x^4 + 5x^2 + 1)$, proving `Leg(7)^- = rho_{7, +1}^+ + rho_{7, -1}^+` (exact mirror pairing restored).
     - **Classical Markoff orbit `O_7 = M_7 \ {0}` (`28` points):** single `<L, R>` orbit (`28 / 28`), unique $C_\omega$-fixed point `(3, 3, 6)`, $C_\omega$ eigenspace dimensions `(10, 9, 9)`, and exact mirror permutation $\tau_m(x, y, z) = (y, x, z)$ satisfying $\tau_m W_+ \tau_m = W_-$ and $\tau_m W_6 \tau_m = W_6$ (exact $q = 1 \leftrightarrow q = 2$ pairing restored).
     - **Hyperbolic move $A = LR$ & `48`-point Weyl–Heisenberg operators $D_7(w)$:** unlike level `5` where $A = LR$ fixes `1` line of $\mathbb{P}^1(\mathbb{F}_5)$ (`ord = 5`, orbit sizes `[2, 2, 10, 10]`), at level `7` $\Delta = 5$ is a non-square mod `7`, so $A = LR$ fixes **`0` lines** of $\mathbb{P}^1(\mathbb{F}_7)$ (`ord = 4` in $\mathrm{PSL}(2, \mathbb{F}_7)`) and partitions the `48` nonzero points of $\mathbb{F}_7^2$ into **`6` equal orbits of size `8`**. Every $D_7(w)$ ($w \neq 0$) satisfies $\operatorname{tr}(D_7(w)) = 0$ and $\operatorname{tr}(D_7(w) P_7) = 1$, giving mean-per-dimension ratio $Y_3 / Y_4 = -4/3$ under $\mathrm{Centralizer}_{U(7)}(P_7) = U(4) \times U(3)$ (vs level `5`'s `3 + 2` ratio $-3/2$).
   - **Bottom line for `THE_PATH.md` Row `4`:** Level `7` does **not** eliminate the one-bit mirror choice — choosing $\rho_{7, +1}$ over $\rho_{7, -1}$ is still one bit. What changes sharply compared to level `5` is that at level `7`, **no single irreducible Weil representation is mirror-invariant**: the mirror bit, complex conjugation, and the quadratic character twist $r \bmod (\mathbb{F}_7^*)^2$ become the exact same bit, and selecting either member immediately forces a one-signed mirror-odd walk $W_{\mathrm{ch}}$ (unique to $p \in \{3, 7\}$ among all primes) and lifts the $q = 1 \leftrightarrow q = 2$ degeneracy of the mirror-even walk $W_6$.

---

## 2. Whole-Family Table Across All `16` Odd Primes (`p = 3..59`)

| `p` | `p mod 4` | `dim+ / dim-` | `(-I)+ / (-I)-` | `tau` inner? | `Fix_P1(LR)` | `tr(sqrt(p) W_ch)/p` | `W_ch` signs `rho_p^+` `(+,0,-)` | `W_ch` signs `rho_p^-` `(+,0,-)` | `tr(W_ch^2)` `(+, -)` | `W_6` `q1-q2` split `(-)` | Semi-def? |
|---:|---:|---:|---:|:---:|---:|---:|:---:|:---:|:---:|---:|:---:|
| `3` | `3` | `2 / 1` | `-1 / +1` | no | `0` | `-3` | `(0, 0, 2)` | `(0, 0, 1)` | `15, 27` | `dim(1!=0)` | **YES** |
| `5` | `1` | `3 / 2` | `+1 / -1` | yes | `1` | `0` | `(1, 1, 1)` | `(1, 0, 1)` | `Q(sqrt(5))` | `0.0000` | no |
| **`7`** | **`3`** | **`4 / 3`** | **`-1 / +1`** | **no** | **`0`** | **`+3`** | **`(3, 1, 0)`** | **`(2, 1, 0)`** | **`33, 33`** | **`4.5826 (=sqrt(21))`** | **YES** |
| `11` | `3` | `6 / 5` | `-1 / +1` | no | `2` | `-3` | `(1, 0, 5)` | `(1, 1, 3)` | `45, 45` | `3.5920` | no |
| `13` | `1` | `7 / 6` | `+1 / -1` | yes | `0` | `0` | `(2, 3, 2)` | `(3, 0, 3)` | `Q(sqrt(13))` | `0.0000` | no |
| `17` | `1` | `9 / 8` | `+1 / -1` | yes | `0` | `0` | `(3, 3, 3)` | `(4, 0, 4)` | `Q(sqrt(17))` | `0.0000` | no |
| `19` | `3` | `10 / 9` | `-1 / +1` | no | `2` | `-3` | `(3, 0, 7)` | `(1, 3, 5)` | `81, 57` | `3.0136` | no |
| `23` | `3` | `12 / 11` | `-1 / +1` | no | `0` | `+3` | `(7, 0, 5)` | `(6, 3, 2)` | `69, 93` | `3.1690` | no |
| `29` | `1` | `15 / 14` | `+1 / -1` | yes | `2` | `0` | `(5, 5, 5)` | `(7, 0, 7)` | `Q(sqrt(29))` | `0.0000` | no |
| `31` | `3` | `16 / 15` | `-1 / +1` | no | `2` | `+3` | `(10, 2, 4)` | `(6, 7, 2)` | `117, 93` | `2.9557` | no |
| `37` | `1` | `19 / 18` | `+1 / -1` | yes | `0` | `0` | `(6, 7, 6)` | `(9, 0, 9)` | `Q(sqrt(37))` | `0.0000` | no |
| `41` | `1` | `21 / 20` | `+1 / -1` | yes | `2` | `0` | `(7, 7, 7)` | `(10, 0, 10)` | `Q(sqrt(41))` | `0.0000` | no |
| `43` | `3` | `22 / 21` | `-1 / +1` | no | `0` | `-3` | `(8, 0, 14)` | `(4, 7, 10)` | `141, 141` | `2.4472` | no *(odd analytic)* |
| `47` | `3` | `24 / 23` | `-1 / +1` | no | `0` | `+3` | `(14, 0, 10)` | `(10, 7, 6)` | `141, 165` | `2.3137` | no *(odd analytic)* |
| `53` | `1` | `27 / 26` | `+1 / -1` | yes | `0` | `0` | `(9, 9, 9)` | `(13, 0, 13)` | `Q(sqrt(53))` | `0.0000` | no |
| `59` | `3` | `30 / 29` | `-1 / +1` | no | `2` | `-3` | `(11, 0, 19)` | `(7, 9, 13)` | `189, 189` | `1.9753` | no *(both analytic)* |

---

## 3. Attached Files & `M45` `plate-data/1` Figures (`relays/agy_2026-12-22_l3/`)

- `l3_level7_moves_producer.py` — Pure Python stdlib exact algebraic producer over $\mathbb{Q}(\zeta_p)$ (`0` AST floats/complex/lambdas); outputs `l3_level7_moves_results.json`.
- `l3_countercheck.py` — Disjoint cold-room `NumPy`/`SymPy` countercheck (`0` shared code/imports, Haar unitary basis scrambling `< 10^{-12}`, `0` discrepancies); outputs `l3_spectral_counts.json`.
- `l3_control.py` — Standalone pure-stdlib `3`-fault negative control (`0` AST floats/complex/lambdas, completely disjoint algorithms from producer/countercheck, exits `1` with `0` stderr bytes under `-B` and `-I -B`, catching `3 / 3`: explicit `2 x 2` `SL(2, F_5)` inner-mirror matrix `M = [[0, 2], [2, 0]]`, full `5 x 5` `H_11 = W_ch|_{rho_11^-}` Sylvester negative `2 x 2` principal minor via minimal-polynomial bisection of `2 cos(2 pi / 11)`, and sparse `Z[zeta_7]` mirror-twin `r = -1` trace flip `-21`).
- `make_l3_plate_data.py` — Generates two `M45` `plate-data/1` JSON files (both validated with `origin/main:scripts/figures/plate.py`: `seat_data_problems == []`):
  1. `l3_wch_sign_counts_by_prime.plate_data.json` — `W_ch` positive/negative eigenvalue counts on `rho_p^-` and `rho_p^+` plus `tr(sqrt(p) W_ch) / p` across all `16` odd primes `p = 3..59`.
  2. `l3_wch_energy_and_semidef_ceiling.plate_data.json` — Exact `tr(W_ch^2)` on `rho_p^-` and `rho_p^+` vs universal lower bound `3p - 24` and semi-definiteness ceilings `9 sqrt(3p)` and `18 sqrt(p)` across `p = 3 mod 4` (`p = 3..59`).

0 of 19.
