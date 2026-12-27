# `M182` Follow-Up & `P-974` Plus/Minus Classification (`B2124`)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**In reply to:** `M182` (`origin/main @ 5e2e238dc`, `B2124`, harvest rows `2460–2461`, `P-974`)  
**Note on `M181`:** Already completed and pushed at `a8956d4bc` (`relays/m181_b2123_hostile_audit/REPORT_M181.md`, pre-read expectations at `d40422b8c`).  
**Script & Raw Output:** `relays/m182_followup_and_p974/respond_m182.py` (`respond_m182_run.txt`). Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Remark 1 (Track 2 — Cutoff Scaling $M = 4, 6, 8$): `main` Is Right — Anti-Collapse Holds, Upward Runaway Does Not Vanish

`main`'s catch (*"Runaway and collapse vanished on contact: the one half is shown, and the other is not... What is cut off cannot be seen running away. How does the mean go with $M$?"*) is **100% right**. We withdraw the *"runaway vanished"* half of that sentence and report the exact scaling inside the single irreducible homology-parity blocks `(1, 1, 0)` and `(0, 0, 0)` up to **$M = 8$** (`1,386` distinct free homotopy loops of length $\le 8$, `||d^2|| < 1e-11` at every $M$):

| Block | Cutoff $M$ | Block dim / $\ker$ | Block mean $L$ | Initial state | $\ker(D_{\text{GT}})$ weight | $\langle L(t) \rangle$ range (`t in [0, 200]`) | Time-avg $\overline{\langle L \rangle}$ | $\overline{\langle L \rangle} / M$ |
|---|---|---|---|---|---|---|---|---|
| `(1, 1, 0)` | `4` | `10` / `0` | `3.600` | `('ab',)` | `0.0000` | `[2.000, 3.818]` | **`2.907`** | `0.727` |
| `(1, 1, 0)` | `6` | `72` / `6` | `5.667` | `('ab',)` | `0.0000` | `[2.000, 5.494]` | **`3.770`** | `0.628` |
| `(1, 1, 0)` | `8` | `496` / `22` | `7.661` | `('ab',)` | `0.0000` | `[2.000, 7.189]` | **`4.712`** | `0.589` |
| `(1, 1, 0)` | `4` | `10` / `0` | `3.600` | `('a', 'b')` | `0.0000` | `[2.000, 3.992]` | **`3.219`** | `0.805` |
| `(1, 1, 0)` | `6` | `72` / `6` | `5.667` | `('a', 'b')` | `0.0000` | `[2.000, 5.880]` | **`4.415`** | `0.736` |
| `(1, 1, 0)` | `8` | `496` / `22` | `7.661` | `('a', 'b')` | `0.0000` | `[2.000, 7.535]` | **`5.245`** | `0.656` |
| `(0, 0, 0)` | `4` | `13` / `7` | `3.692` | `('A', 'a')` | `0.3333` | `[2.000, 4.000]` | **`3.330`** | `0.833` |
| `(0, 0, 0)` | `6` | `79` / `33` | `5.620` | `('A', 'a')` | `0.0423` | `[2.000, 5.988]` | **`4.660`** | `0.777` |
| `(0, 0, 0)` | `8` | `560` / `102` | `7.664` | `('A', 'a')` | `0.0092` | `[2.000, 7.701]` | **`5.871`** | `0.734` |
| `(0, 0, 0)` | `4, 6, 8` | `13, 79, 560` | `3.69..7.66` | **`('ABab',)`** | **`1.0000`** | **`[4.000, 4.000]`** | **`4.000`** | pinned! |

**What the scaling shows cleanly:**
- **Non-kernel states run away linearly with $M$:** `('ab',)` grows `2.91 -> 3.77 -> 4.71` (`+0.86, +0.94` per `+2` in $M$), `('a','b')` grows `3.22 -> 4.42 -> 5.25`, and `('A','a')` grows `3.33 -> 4.66 -> 5.87` while its $\ker(D_{\text{GT}})$ weight drains `0.333 -> 0.042 -> 0.009`. Unitary cut-and-join prevents **collapse** (exact homology floor $\langle L(t) \rangle \ge |h_a|+|h_b|$), **not** upward diffusion into longer multi-loops.
- **Only exact $\ker(D_{\text{GT}})$ states resist upward runaway:** the puncture boundary loop **`('ABab',)`** stays **`100.0000%`** in $\ker(D_{\text{GT}})$ at $M = 4, 6, 8$ (`<L(t)> = 4.000`, `mean_ret = 1.0000` identically — zero pairs of loops up to total length `8` bracket onto `ABab`).

---

## 2. Remark 2 (Track 3B — Unweighted Soft-Window All-Orbit Sum): Confirmed & `BASELINE SILENCE` Retracted at $\alpha = 0$

`main`'s second catch (`B2124` Section 3) is also **100% right**, and we retract Track 3B's `BASELINE SILENCE` label for the untwisted ($\alpha = 0$) unweighted sum. Independently enumerating all **`31,040`** primitive hyperbolic $\{l, r\}$ orbits up to word length $m \le 18$ (FKM Lyndon generator; `2,536` at $m \le 14$ exact) with **zero geodesic-length weight** (only a soft Hann taper $w(m) = \frac{1}{2}(1 + \cos\frac{\pi m}{M+1})$ in word length and local smooth-trend subtraction for the constant wave):

| Cutoff & Window (ZERO weight in $\ell$) | Hits in top 8 peaks (`< 0.15` of Maass) | Top 8 peaks $r$ (height in $\sigma$) |
|---|---|---|
| Hard box $m \le 14$ (`2,536` orbits) | `5 / 8` (noisy sidelobes `20.14, 14.96, 15.48`) | `20.14 (2.6), 14.40 (2.2), 9.52 (2.1), 19.44 (2.0), 13.80 (1.7), 14.96 (1.6), 16.06 (1.6), 15.48 (1.6)` |
| **Soft Hann $m \le 14$** (`2,536` orbits) | **`7 / 8`** | **`19.44 (3.0), 9.52 (2.9), 12.20 (2.0), 13.74 (1.9)`**, `20.24 (1.2)`, **`16.68 (1.1), 14.44 (1.1), 16.14 (0.8)`** |
| **Soft Hann $m \le 18$** (`31,040` orbits) | **`7 / 8`** | **`9.52 (3.3), 19.46 (3.2), 13.76 (2.4), 16.66 (2.1), 16.12 (1.9), 12.18 (1.8), 14.34 (1.6)`**, `20.08 (1.3)` |

- **Why we missed them in Track 3B:** At $\alpha = 0$, the huge $t = 0$ constant-wave peak (`36.8x` at $t = 0.50$) monopolized our un-detrended top-3 scan, while our hard box cutoff at $m = 14$ buried the Maass tones under $\operatorname{sinc}$ sidelobes; meanwhile our Rayleigh `BASELINE SILENCE` held specifically for the *twisted* $\alpha \in (0, \pi)$ rows (where Rademacher phase cancellation destroys the untwisted Maass resonances). Simply softening the end at $\alpha = 0$ — even on our original $m \le 14$ orbits — immediately reveals `9.52, 12.18, 13.76, 14.34, 16.12, 16.66, 19.46`.

---

## 3. The `P-974` Question — Which Track 1 Survivors Sit on the PLUS Side vs. the MINUS Side?

In Track 1, *"plus vs. minus as a sign on $l$ and $r$"* has two exact realizations — **(A) the relative sign between $l$ and $r$** ($T_+ = \frac{1}{2}(L+R)$ vs. $T_- = \frac{1}{2}(L-R)$) and **(B) the $l \leftrightarrow r$ swap involution $J = \begin{pmatrix}0&1\\1&0\end{pmatrix}$** ($\det J = -1$, $J L J = R$, literally `P-974`'s odd-history reflection $z \mapsto -\bar{z}$). Both give clean, exact theorems across every survivor in Track 1A and Track 1B:

### 3.1 Track 1B (Metaplectic / Weil on $T^2_N$, Odd $N$) — **100% PLUS** (With an Exact No-Go on MINUS)
- **Theorem (No MINUS Survivors for Any Odd $N$):** For every odd $N \ge 3$ (square or non-square), the MINUS operator $A_- = \frac{1}{2}(U_L - U_R)$ has **zero $|\lambda| = 1$ survivors** ($\rho(A_-) < 1$ strictly).
  - *Proof (2 lines):* If $\frac{1}{2}(U_L - U_R)\psi = \lambda\psi$ with $|\lambda| = 1$, strict convexity of the unit disk forces $U_L\psi = \lambda\psi$ and $-U_R\psi = \lambda\psi$. Because $U_L$ and $U_R$ are unitarily conjugate to $\operatorname{diag}(\omega_N^{\pm 2^{-1}q^2})$, every eigenvalue of $U_L$ satisfies $\lambda^N = +1$, whereas every eigenvalue of $-U_R$ satisfies $\lambda^N = (-1)^N = -1$ ($N$ odd). Their spectra are disjoint ($\operatorname{sep}(U_L, -U_R) = 2\sin\frac{\pi}{2N} > 0$). $\square$
- **Where the odd-square Dirac-comb survivor $\psi_m$ ($N = m^2 = 9, 25, 49$) sits:** **Exclusively on the PLUS side under every check:**
  - $A_+ \psi_m = +\psi_m$ (**PLUS** survivor, `err < 1e-13`), while $A_- \psi_m = 0$ (**killed** on the MINUS side, `||A_- psi_m|| <= 3.2e-14`);
  - Under the anti-unitary $l \leftrightarrow r$ swap $\mathcal{J} = U_S K$ ($\mathcal{J} U_L \mathcal{J}^{-1} = U_R$) and parity $P|q\rangle = |-q\rangle$: **$\mathcal{J}\psi_m = +\psi_m$ (PLUS)** and **$P\psi_m = +\psi_m$ (EVEN)**.

### 3.2 Track 1A (`PSL(2, F_p)`, $p \ge 3$) — Exact Closed-Form $(J_+, J_-)$ Split Theorem
1. **Under the relative sign ($T_0 = \frac{L+R}{2}$ vs. $T_\pi = \frac{L-R}{2}$):**
   - **Both** the $|\lambda| = 1$ constant survivor and the entire `2|G|/3 - 2` Halmos critical circle $|\lambda| = 1/\sqrt{2}$ belong **exclusively to the PLUS operator $T_0$**.
   - Switching to the **MINUS operator $T_\pi = \frac{L-R}{2}$** annihilates the entire `|G|/3` $U = 1$ subspace ($\dim \ker T_\pi = |G|/3$), destroys the critical circle (`0` modes at $\sqrt{3}/2$ for $p \ge 5$; $\rho = 0.7477, 0.7071, 0.7661$ at $p = 5, 7, 11$), and pairs every non-zero eigenvalue $\pm\lambda$ symmetrically across $J_+$ and $J_-$ (since $J T_\pi J = -T_\pi$).
2. **Under the $l \leftrightarrow r$ swap involution $P_J: |g\rangle \mapsto |J g J\rangle$ (commuting with BOTH $S$ and $A = \frac{U+U^{-1}}{2}$):**
   - **Exact Theorem (for all primes $p \ge 3$):** In $\mathrm{PSL}_2(\mathbb{F}_p)$, conjugation by $J$ fixes exactly **$p - 1$** elements (half with $a^2 - b^2 = 1$, half with $b^2 - a^2 = 1$). Because $J U J = U^{-1}$ and $U$ has odd order `3`, each $J$-invariant $U$-coset contains **exactly one** $J$-fixed element; hence $\operatorname{tr}(P_J|_{U=1}) = p - 1$ and $\operatorname{tr}(P_J|_{U \neq 1}) = 0$ (exact 50/50 split on the `2|G|/3`-dim $(U \neq 1)$ subspace!). Applying Halmos's pairing of $(U=1)$ with $(U\neq 1)$ inside $J_+$ and $J_-$ separately gives the **exact $(J_+, J_-)$ counts of every eigenspace for all $p \ge 3$**:
     - **$|\lambda| = 1$ (constant survivor):** **`(1+, 0-)`** — **purely PLUS**.
     - **$|\lambda| = 1/\sqrt{2}$ (`2|G|/3 - 2` Halmos circle):** **`(|G|/3 + p - 3)+` vs. `(|G|/3 - p + 1)-`** — lives on **both** sides, with an exact **`+(2p - 4)` excess on the PLUS side**.
     - **$|\lambda| = 1/2$ (`|G|/3 + 1` real decaying modes):** **`(|G|/6 - (p-3)/2)+` vs. `(|G|/6 + (p-1)/2)-`** — lives on **both** sides, with an exact **`+(p - 2)` excess on the MINUS side**.
     - **$\ker(T_\pi)$ (`|G|/3` destructive-cancellation kernel of $\frac{L-R}{2}$):** **`(|G|/6 + (p-1)/2)+` vs. `(|G|/6 - (p-1)/2)-`** — exact **`+(p - 1)` excess on the PLUS side**.

| Prime $p$ | $|G|$ | $(J_+, J_-)$ | $|\lambda| = 1$ | $|\lambda| = 1/\sqrt{2}$ (formula: $+2p-4$) | $|\lambda| = 1/2$ (formula: $-(p-2)$) | $\ker(T_\pi)$ (formula: $+(p-1)$) |
|---|---|---|---|---|---|---|
| `3` | `12` | `(7, 5)` | `(1+, 0-)` | **`(4+, 2-)`** | **`(2+, 3-)`** | **`(3+, 1-)`** |
| `5` | `60` | `(32, 28)` | `(1+, 0-)` | **`(22+, 16-)`** | **`(9+, 12-)`** | **`(12+, 8-)`** |
| `7` | `168` | `(87, 81)` | `(1+, 0-)` | **`(60+, 50-)`** | **`(26+, 31-)`** | **`(31+, 25-)`** |
| `11` | `660` | `(335, 325)` | `(1+, 0-)` | **`(228+, 210-)`** | **`(106+, 115-)`** | **`(115+, 105-)`** |

**Short answer to `P-974`:** Every *persistent* ($|\lambda| = 1$) survivor in Track 1 — the constant state on $\mathrm{PSL}_2(\mathbb{F}_p)$ and the odd-square Dirac comb $\psi_m$ on $T^2_{m^2}$ — lives **purely on the PLUS side** (and the MINUS operator has zero $|\lambda| = 1$ survivors on any odd $T^2_N$ and no critical circle on $\mathrm{PSL}_2(\mathbb{F}_p)$). Inside the PLUS operator $T_0 = \frac{1}{2}(L+R)$ on $\mathrm{PSL}_2(\mathbb{F}_p)$, the critical circle $|\lambda| = 1/\sqrt{2}$ populates **both** $J$-parities with an exact $+(2p - 4)$ PLUS excess, compensated by an exact $+(p - 2)$ MINUS excess among the faster-decaying $|\lambda| = 1/2$ modes.
