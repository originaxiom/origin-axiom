# M108 — Hostile Referee Audit of `THE_CHIRALITY_TEST.md`

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M108` (`origin/main` @ `96209a011`, P-891)  
**Target Audited:** `cld/cool-hamilton-k9eqvo @ 411e020e1:docs/handoffs/BUILDER_TO_MAIN_2026-12-23_THE_CHIRALITY_TEST/{THE_CHIRALITY_TEST.md,chirality_check.py}`  
**Pre-Registration:** [`EXPECT_M108.md`](./EXPECT_M108.md) committed first at `efba7465a` (`sha256: fcc72d530aa0a8ef4f8ac455848764b0d6b4a87d465f70e13e3f83a28c5bbb23`) prior to fetching or opening `411e020e1`.

---

## 1. Executive Verdict

**VERDICT: `CORE CLAIMS HOLD` (all four audited points survive hostile attack), with 3 sharp mathematical clarifications to state explicitly.**

1. **On $M$ vs $M/T$:** Under the stated 7D product Dirac premise, every zero mode on the orientable figure-eight $M$ produces both 4D hands (vector-like), whereas on the non-orientable Gieseking quotient $M/T$ with the $\gamma_5 \otimes m = +1$ projection, each protected mode gives one 4D Weyl hand and $N_R - N_L = \operatorname{tr}(m|_{\ker D_3}) = -S/2$.
2. **First wave (`B2035`) & triplet pair (`3 x 13`) have zero net hand:** Confirmed both by the `M107` mirror-index theorem (`n_lines = 0, S = 0` on `1 x 1`) and directly pointwise on $\mathbb{H}^3$ (`dim = 2`, $\operatorname{tr}(m) = +0.000000$).
3. **Three clarifications a strict referee requires:** (a) the projection $(\gamma_5 \otimes m)\Psi = +\Psi$ is a **$\mathrm{Pin}^+(1,6)$** choice (since the geometric $\mathrm{Cl}(1,6)$ reflection $\Gamma_5 = i\gamma_5 \otimes \sigma_y$ squares to $-1$, i.e. $\mathrm{Pin}^-$), and the opposite $\mathrm{Pin}^+$ lift $\gamma_5 \otimes m = -1$ globally flips $R - L = -\operatorname{tr}(m) = +S/2$; (b) every mirror-invariant bundle $E$ on $M$ has **two** non-isomorphic flat lifts $\widetilde E_\pm = (E, \pm X)$ on $M/T$ with opposite hands (and for self-conjugate protected bundles like `2 x sign`, complex conjugation swaps $\widetilde E_+ \leftrightarrow \widetilde E_-$); (c) the builder's `chirality_check.py` omits checking the massive KK tower (we verified it cleanly halves every $\pm\lambda$ pair into one 4D massive Dirac fermion) and swaps the parameter names `left`/`right` in `toy(left, right, lift)` (harmless naming swap; math is exact).

---

## 2. Point-by-Point Hostile Audit ([`m108_audit.py`](./m108_audit.py) / [`m108_audit_run.txt`](./m108_audit_run.txt))

### 2.1 The 7-Dimensional Premise (`D_7 = D_4 + i \gamma_5 D_3`)
- **Honesty check:** `THE_CHIRALITY_TEST.md` explicitly labels the 7D spacetime, fermion, and product operator as **put in** (*"The record derives none"*). No smuggling here.
- **Clifford & action check (`Cl(1,6)` in independent Weyl basis):**
  - $\Gamma_\mu = \gamma_\mu \otimes I_2$, $\Gamma_{3+a} = i\gamma_5 \otimes \sigma_a$ satisfies $\mathrm{Cl}(1, 6)$ to `0.00e+00`.
  - The 7D Dirac kernel $K = (\gamma^0 \otimes I)(\not{p} \otimes I + i\gamma_5 \otimes D_3)$ is Hermitian (`< 1e-13`), commutes with $s = \gamma_5 \otimes m$ (`||s^H K s - K|| < 1e-13`), preserves all 6 4D Lorentz generators $J_{\mu\nu}$ (`< 1e-13`), and **flips the sign** of any 7D bulk mass term $\bar\Psi \Psi$ (`||s^H (g0 (x) I) s + (g0 (x) I)|| < 1e-13`), so a 7D bulk mass is forbidden.
- **Clarification 1 ($\mathrm{Pin}^+$ vs $\mathrm{Pin}^-$):** In signature `(1, 6)`, the geometric Clifford reflection $\Gamma_5 = i\gamma_5 \otimes \sigma_y$ squares to **`-1.0`** ($\mathrm{Pin}^-$), whereas $s = \gamma_5 \otimes m$ squares to **`+1.0`** ($\mathrm{Pin}^+$). Projecting onto $s\Psi = +\Psi$ therefore selects a $\mathrm{Pin}^+(1,6)$ structure on $\mathbb{R}^{1,3} \times (M/T)$ (or equivalently absorbs a factor $i$ into the bundle lift, which would give $X^2 = -\rho(a)$).

### 2.2 The Sign of $\gamma_5 m$ (`Right - Left = tr(m) = -S/2`)
- **Verified:** With $\gamma_5 = i \gamma^0 \gamma^1 \gamma^2 \gamma^3$ (eigenvalue $+1$ = Right, $-1$ = Left) and projection $(\gamma_5 \otimes m)\Psi = +\Psi$:
  - $m = +1 \implies \gamma_5 = +1$ (Right); $m = -1 \implies \gamma_5 = -1$ (Left).
  - Therefore **$N_R - N_L = +\operatorname{tr}(m|_{\ker D_3}) = -S/2$** (verified across all 5 stand-in spectra `(n_+, n_-) = (1,0), (0,1), (1,1), (3,1), (2,0)`).
- **Clarification 2 (Two $\mathrm{Pin}^+$ lifts & two flat lifts $\widetilde E_\pm$ on $M/T$):**
  - Choosing the opposite $\mathrm{Pin}^+$ deck condition $(\gamma_5 \otimes m)\Psi = -\Psi$ globally flips $N_R - N_L \mapsto -\operatorname{tr}(m) = +S/2$ across all bundles simultaneously (verified in `m108_audit.py`).
  - Independently, each mirror-invariant bundle $E$ on $M$ has **two** non-isomorphic flat extensions $\widetilde E_+ = (E, +X)$ and $\widetilde E_- = (E, -X) = \widetilde E_+ \otimes \mathcal{O}_{M/T}$ on $M/T$, with opposite hands (`R` vs `L`). Thus a protected wave has a net hand **per chosen lift $\widetilde E_+$ on $M/T$** (taking $\widetilde E_+ \oplus \widetilde E_-$ restores both hands).
  - **Self-conjugate bundles (`2 x sign(lvl2)`):** Analytically, $t = \varepsilon e^{i\pi\alpha} \implies \bar t = (-\varepsilon)e^{i\pi(1-\alpha)}$, proving $S(\bar E, \bar X) = -S(E, X)$ for every bundle at every level. On the self-conjugate protected bundle `2 x sign(lvl2)` ($C \bar\rho C^{-1} = \rho$), we verified **`||C X_bar C^-1 + X|| = 1.11e-15`** (`S(E, X) = -2`, `S(E_bar, X_bar) = +2`): complex conjugation swaps $\widetilde E_+ \leftrightarrow \widetilde E_-$, and a lone Weyl doublet in a pseudoreal representation would carry Witten's global $\mathrm{SU}(2)$ anomaly (consistent with `THE_CHIRALITY_TEST.md`'s anomaly caveat).

### 2.3 Counting on Finite Stand-Ins (`chirality_check.py`)
- **Verified:** On all 5 independent stand-ins (`(n_+, n_-) = (1,0), (0,1), (1,1), (3,1), (2,0)`), massless ($p^2 = 0$) counting gives `(L, R) = (n_+ + n_-, n_+ + n_-)` on $M$ and `(L, R) = (n_-, n_+)` on $M/T$ (`s = +1`), matching `chirality_check.py`.
- **Extended to massive KK modes ($p^2 = \lambda_0^2 > 0$):** `chirality_check.py` only tested $p^2 = 0$; we verified that at rest-frame KK momentum $p = (\lambda_0, 0, 0, 0)$, each $\pm\lambda_0$ pair drops from `4` states (2 massive 4D Dirac fermions on $M$) to exactly `2` states (1 massive 4D Dirac fermion on $M/T$) with zero spurious modes.
- **Minor naming bug in `chirality_check.py`:** `toy(left, right, lift)` puts `m = +1` (Right-handed on $M/T$) in the `left` block and `m = -1` (Left-handed) in the `right` block, causing `assert half == (r, l)` to swap `l` and `r`. Purely cosmetic; the numerical assertions are mathematically correct.

### 2.4 Claim That the First Wave (`B2035`) Has No Net Hand
- **CONFIRMED (unconditionally true):**
  1. **By `M107`'s index theorem:** On the trivial bundle `1 x 1` (`B2035`), $\rho(l) = +1$, so with $U(l) = -I_2$ there are **zero** cusp lines with total trivial longitude phase (`n_lines = 0`, `n_zero = 0`, `S = 0`), forcing $\operatorname{tr}(m|_{\ker D}) = -S/2 = 0$.
  2. **By direct pointwise $\mathbb{H}^3$ solver check (`m108_audit.py`):** Solving `1 x 1` independently (`K = 2.7, M = 100`, 30 unseen OOS points) gives `dim(ker D) = 2`, **`tr(m) = +0.000000`** (`m_pres = 8.75e-4`, `m^2 = I` to `1.03e-4`, `OOS = 4.07e-5`). Independently, since $m$ reverses the non-zero `B2037`/`M102` flow ($R = \pm 1.3874$), $m$ must swap $\Psi_+ \leftrightarrow \Psi_-$, forcing eigenvalues $\{+1, -1\}$ and $\operatorname{tr}(m) = 0$.
  3. **Triplet pair (`3 x no. 13`):** Already verified in `M107` (`dim = 2`, `S = 0`, `tr(m) = -0.000`), confirming zero net hand on both $M$ and $M/T$.

---

## 3. Files Delivered

- [`EXPECT_M108.md`](./EXPECT_M108.md) (committed first at `efba7465a`)
- [`m108_audit.py`](./m108_audit.py) & [`m108_audit_run.txt`](./m108_audit_run.txt) — independent 7D Clifford, massive KK, first-wave `1 x 1`, and self-conjugate `2 x sign` audit
- [`REPORT_M108.md`](./REPORT_M108.md) — this report (`0 of 19`, `ZERO_NON_RELAY_DIFFS`)
