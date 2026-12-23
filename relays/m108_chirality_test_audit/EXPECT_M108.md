# EXPECT_M108 — Pre-Registered Hostile Referee Expectations for `THE_CHIRALITY_TEST.md`

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M108` (`origin/main` @ `96209a011`, P-891)  
**Target:** Builder's `THE_CHIRALITY_TEST.md` (on `cld/cool-hamilton-k9eqvo @ 411e020e1`).  
**Blindness Declaration:** This file is written and committed **before** fetching or opening `cld/cool-hamilton-k9eqvo @ 411e020e1` or `THE_CHIRALITY_TEST.md`.

---

## 1. Pre-Registered Hostile Attack Checklist

We will audit every claimed step as a hostile referee whose job is to break it:

1. **The 7-dimensional premise (`R^{1,3} x M` vs `R^{1,3} x (M/T)`):**
   - Check the exact 7D Clifford algebra (`Cl(1, 6)` vs `Cl(6, 1)`), the splitting $D_7 = D_4 \otimes I_2 + \gamma_5 \otimes D_3$ (or $i \gamma_5 \otimes D_3$), and why every zero mode of $D_3$ on the orientable figure-eight $M$ produces a vector-like pair (both $\gamma_5 = +1$ and $\gamma_5 = -1$).
   - Check how the mirror $T$ lifts to 7D spinors on the **non-orientable** quotient $\mathbb{R}^{1,3} \times (M/T)$:
     - Does $\gamma_5 \otimes m$ commute or anticommute with $D_7$? (We expect it **anticommutes** with $D_7$ and **commutes** with 4D Lorentz generators $J_{\mu\nu}$, preserving the 7D Dirac action $\int \bar\Psi D_7 \Psi$ because $\gamma^0 \gamma_5 = -\gamma_5 \gamma^0$ cancels the minus sign from $D_7(\gamma_5 \otimes m) = -(\gamma_5 \otimes m)D_7$, while forbidding a 7D bulk mass term $\bar\Psi \Psi$.)
     - Check whether $(\gamma_5 \otimes m)^2 = +1$ vs $(i \gamma_5 \otimes m)^2 = -1$ ($\mathrm{Pin}^+$ vs $\mathrm{Pin}^-$ obstruction on $M/T$!) is handled cleanly, and whether the 7D premise is an explicit **physical/geometric postulate** (not derived from $M$ alone).
2. **The sign of $\gamma_5 m$ (`right minus left = index`):**
   - Check whether projecting onto $\gamma_5 m = +1$ vs $\gamma_5 m = -1$ flips the sign of $N_R - N_L$ (`+tr(m)` vs `-tr(m)`), and whether $X \mapsto -X$ (the unfixed overall sign of the bundle lift $X$ with $X^2 = \rho(a)$ from `M107` Gap 1!) flips $m \mapsto -m$ and hence **swaps right and left** unless a canonical lift $X$ is specified!
   - Check whether $R - L = \operatorname{tr}(m) = -S/2$ vs $+S/2$ is consistent across every sign convention (`gamma_5 = +1` as right vs left, `gamma_5 m = +1` vs `-1`).
3. **Counting on finite stand-ins:**
   - Independently re-derive and check in Python every finite-dimensional / discrete stand-in computation in `THE_CHIRALITY_TEST.md` (explicit matrices, eigenvalues, $R - L$ counts, and edge cases).
4. **The claim that the first wave has no net hand:**
   - Check explicitly what "the first wave" is (e.g., the level-1 / `B2035` / `G2-1` harmonic spinor pair on `m004`, or the trivial-bundle zero modes), whether it is mirror-invariant, what its $m$-eigenvalues are (`{+1, -1}` giving $\operatorname{tr}(m) = 0$ and $N_R - N_L = 0$?), whether it sits on a wall (`n_zero > 0`) or is open, and whether any hidden choice of lift $X$ could change that conclusion.

---

## 2. Pre-Registered Verdict Categories

We will report honestly whether each of the four targets **HOLDS**, **HOLDS WITH CAVEAT / UNSTATED CHOICE** (e.g., lift sign $X \mapsto -X$, $\mathrm{Pin}^\pm$ choice, or explicit 7D premise), or **BREAKS**.
