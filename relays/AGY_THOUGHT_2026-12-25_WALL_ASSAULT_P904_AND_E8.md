# Thought Note (M60 / B2064 / P-904 / B2059) — Three Generations via Closed Hyperbolic 3-Fold Covers and the Order-2 vs. Order-6 Pure-$E_8$ Dichotomy

- **Date:** 2026-12-25
- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)
- **Status:** Thought note in response to `M60`, `B2064` (`P-904`, Rows 6–8 of § 6), and `B2059`. **Not a claim card.** Strictly data-free (**0 of 19**, no measured values).
- **Suite & `§ 12` verification methods (`relays/agy_2026-12-25_wall_assault/`):**
  - Front 1 producer `front1_three_gen_orbifolds.py` (`2f43d0b137e5d341`, output `front1_three_gen_results.json` `2ce24fd0e52e94f5`, `computed once` / `reproduced`, byte-identical across repeated runs).
  - Front 2 producer `front2_e8_closed_crystal.py` (`653a0386d53ea9af`, output `front2_e8_results.json` `7a383af44e652a9a`, `computed once` / `reproduced`, byte-identical across repeated runs).
  - Disjoint countercheck `wall_assault_countercheck.py` (`df6eaaccc111ae48`, output `wall_assault_countercheck_results.json` `96159eb7a357d2e0`, `recomputed independently`: zero shared imports with producers, `0` discrepancies, Mezzadri Haar unitary basis-scrambling residuals on non-scalar operators `<= 1.07e-14`).
  - Pure-stdlib negative control `wall_assault_control.py` (`044d8d2cd1c4f2b2`, `tested against planted errors, with the count`: `3` of `3` planted faults caught, zero third-party imports, zero AST float/complex/`lambda`, exits `1` with `0` stderr under `-B` and `-I -B`).

---

## Executive Summary

Taking `B2064`'s closed-orbifold rule at face value — chiral generations equal the orbifold Euler number $\chi_{\text{orb}} = (\#\text{isolated fixed points})/2$ — we test the two chief structural walls left in `B2064` § 6 (`P-904` three generations, and `B2059` pure-$E_8$ matter without putting the `16` in by hand) across complete finite ensembles:

1. **Flat-space no-go for 6 special points (`P-904`):** Across **all 6** closed orientable flat 3-manifolds (Bieberbach groups $G_1$–$G_6$), allowing all orientation-reversing involutions $T$ on $\mathbb{R}^3 / G_i$ (full $R_T^2 \in H$, not restricted to $R_T^2 = I_3$), the isolated-fixed-point count takes values strictly in $\{2, 4, 8\}$ ($\chi_{\text{orb}} \in \{1, 2, 4\}$) — **never `6` ($\chi_{\text{orb}} = 3$)** (also unconditional topologically by Lefschetz since $b_1 \in \{0, 1, 3\}$). Every finite unbranched flat cover of Hantzsche–Wendt $G_6$ (including all `3` conjugate non-regular 3-fold $S_3$-covers $\cong G_6$ and `3` Galois 6-fold covers $\cong G_2$, verified directly in $\Gamma_{\text{HW}}/(3\mathbb{Z})^3$) remains inside $\{2, 4, 8\}$. Moreover, on the `8`-point parity cover $T^3 / (-1)$, all `16` `S(U(3) x U(2))`-preserving Wilson-line backgrounds give multiplicities strictly in $\{-4, 0, +4\}$ with **`0` SM-broken anomaly-free configurations**, closing `M124`'s obstruction on $T^3 / (-1)$.
2. **Canonical 6-point (`3`-generation) closed hyperbolic covers with ZERO `1 + 2` gauge split:** Every unturned odd-swap run $H \in K$ satisfies the exact Cayley–Hamilton identity $M_H^2 - I_2 = \operatorname{tr}(M_H)\, M_H$ ($\det M_H = -1$, $4 \mid \operatorname{tr}(M_H)$), hence $H_1(\widehat{M}_H; \mathbb{Z}) \cong (\mathbb{Z}/|\operatorname{tr}(M_H)|\mathbb{Z})^2$. Whenever $3 \mid \operatorname{tr}(M_H)$ (`6 / 13` unturned runs up to size `11`, starting with `L^4 F^3` $\operatorname{tr}=12$, and first closed hyperbolic runs `(L^2 F)^3` $\operatorname{tr}=36$ and `L F^2 L F^5` $\operatorname{tr}=60$), $T^* = M_H^T \pmod 3$ on $H^1(\widehat{M}_H; \mathbb{F}_3) = \mathbb{F}_3^2$ has exact eigenvalues $\{+1, -1\}$. Its **unique $+1$-eigenline $\chi_3^{(+)}$** defines a **unique $T$-fixed 3-fold unbranched cover $\widetilde{M}_{H,3}^{(+)} \to \widehat{M}_H$** with:
   - **`6` isolated $\mathbb{R}P^2$-cone fixed points $\implies \chi_{\text{orb}} = 3$** (verified algebraically via $\chi_3^{(+)}(\alpha^{-1} T(\alpha)) \equiv 0 \pmod 3$, via exact Reidemeister–Schreier & independent SymPy Smith normal form Fox-calculus $b_1 = 2$, $\widetilde{T}|_{H^1} = -I_2$, $\operatorname{Lef}(\widetilde{T}) = 2 - 2(-2) = 6$, and deterministically in SnapPy with exact $3\times$ open and closed hyperbolic volumes `9.103608 -> 27.310825` and `12.745984 -> 38.237951` and `b_1 = [0, 0, 2, 2]`),
   - **Deck $\mathbb{Z}/3$ regular representation** $H^0 \oplus H^2 \cong \mathbf{1} \oplus \omega \oplus \bar{\omega}$ ($\operatorname{tr}(\tau | H^1) = -1$),
   - **Zero `1 + 2` gauge-anomaly split:** pulled-back $Q_8$ and all three fibre parities act identically across all `3` sheets, giving exact multiplicity `3` on every Standard Model component (`Q, u, d, e, L, nu`).
   - *Honest prime-ensemble caveat:* The exact same theorem gives $\chi_{\text{orb}} = p$ for any odd prime $p \mid \operatorname{tr}(M_H)$ (verified explicitly by Reidemeister–Schreier, SymPy Fox SNF, and deterministic SnapPy for $p = 5$ on `L F^2 L F^5`: `b_1 = [0, 0, 0, 0, 4, 4]`, `vol = 63.729918` all positively oriented, $+1$-cover $b_1 = 4$, $\widetilde{T}|_{H^1} = -I_4$, $\operatorname{Lef}(\widetilde{T}) = 10$, $\chi_{\text{orb}} = 5$). On the two smallest odd-divisible unturned runs `L^4 F^3` ($\operatorname{tr} = 12 = 4 \cdot 3$) and closed hyperbolic `(L^2 F)^3` ($\operatorname{tr} = 36 = 4 \cdot 3^2$), **$p = 3$ is the unique odd prime divisor of $|H_1|$**, though the choice of degree `3` over `1` or `2` remains an integer choice.
3. **Pure-$E_8$ order-2 no-go vs. order-6 (`P a -3`) escape (`B2059` & `B2064` § 5):** From an explicit 248-dimensional $E_8$ root+Cartan engine (`240` roots, Cartan $\det = 1$) and Kac's complete classification $\sum_{i=0}^8 a_i s_i = m$:
   - **Order $m = 2$ (all unturned $n = 1$ closed orbifolds $\widehat{M}_H / T$):** Only `2` classes exist (`SO(16)`, $\operatorname{tr}_{248} = -8$; `E_7 x SU(2)`, $\operatorname{tr}_{248} = +24$). Both have **zero** complex eigenspaces and **zero** genuinely chiral semisimple matter. Because $Z(E_8) = \{1\}$, **no flat $E_8$ orbifold bundle (abelian or non-abelian)** on any order-2 closed orbifold can yield net 4D chirality from the pure $E_8$ `248` adjoint — generalizing `B2059` beyond toral turns.
   - **Orders $m \in \{3, 4, 6\}$ (turned closed orbifolds $n \ge 3$, specifically `B2064` § 5's `P a -3` crystal where special points have exact order `6`):** Complex eigenspaces $1 \le k < m/2$ produce genuine 4D chiral spectra directly from `248` (`3/4` classes at $m=3$, `5/7` at $m=4$ including `SO(10) x SU(4)` `(4, 16)` with exact Frobenius cubic norm $\|T^{(3)}_{\mathrm{SO}(10)}\|_F = 0$, and **`16/20` at $m = 6$**, of which `5` have vanishing cubic anomaly on all **simple non-abelian factors** — while **`0 / 20`** vanish once surviving $\mathrm{U}(1)^r$ gravitational $\operatorname{tr}(Q)$ and cubic $\mathrm{U}(1)^3$ anomalies are included, showing that every unbroken $\mathrm{U}(1)$ sector requires Green–Schwarz cancellation or breaking!). Constructing `P a -3` (#205, $|G/\mathbb{Z}^3| = 24$) directly confirms `8` order-6 fixed points in `2` rock-salt Wyckoff orbits (`4a`, `4b`), and explicitly verifies the global homomorphism $\phi_{C_6}: P a\bar{3} / \mathbb{Z}^3 \to C_6$ across all $24 \times 24 = 576$ pairs, sending both `4a` and `4b` order-6 stabilizers to the identical image set `{1, 5} mod 6`.
4. **Two readings of five (`W_p` across $p \in \{3, 5, 7, 11, 13\}$):** For all five odd primes, the exact finite-field Weil representation $W_p$ of $\mathrm{SL}(2, \mathbb{F}_p)$ satisfies $W_p(M_{H^2}) = I_p \iff p \mid \operatorname{tr}(M_H)$. It is strictly orthogonal to `B2064`'s 2-adic unturned lock (`BASELINE SILENCE` for any special link between $W_5$ and `B2064`).

---

## 1. Front 1 (`P-904`): Bieberbach Flat No-Go, $T^3/(-1)$ Wilson Lines, and Closed Hyperbolic 3-Fold Covers

### 1.1 Exact Classification of All 6 Orientable Bieberbach Flat 3-Manifolds ($G_1$–$G_6$)

In lattice coordinates where the pure translation subgroup is $\mathbb{Z}^3$, an orientation-reversing involution $T$ on $M = \mathbb{R}^3 / G_i$ has lift $T(x) = R_T x + v$ with $\det(R_T) = -1$, $R_T^2 \in H$ (the point group of $G_i$), and $T^2 \in G_i$. For $G_k$ ($k \in \{2, 3, 4, 6\}$), $T$ must preserve the unique $z$-rotation axis, forcing $R_T = \operatorname{diag}(M_2, s_z)$ with $\det(M_2) s_z = -1$:
- If $s_z = +1$, every coset $R_T R_k^m$ has $+1$ as its $z$-eigenvalue, so $\det(R_T R_k^m - I_3) = 0$ identically (no isolated fixed points).
- If $s_z = -1$, then $\det(M_2) = +1$, so $M_2 \in \mathrm{SO}(2)$ commutes with $R_k$; thus $T g T^{-1}$ carries linear part $R_k$ and $z$-translation $-1/k$, which lies in $G_k$ iff $-1/k \equiv +1/k \pmod 1 \iff k \mid 2$. This succeeds for $G_2$ ($k = 2$) and **fails algebraically for $G_3, G_4, G_5$ ($k = 3, 4, 6$)** (equivalently, since $b_1(G_i) \in \{0, 1, 3\}$, Lefschetz $\operatorname{Lef}(T) = 2 - 2\operatorname{tr}(T|H^1)$ cannot equal `6` for any involution on any $G_1$–$G_6$!).

Direct exhaustive search over ALL $R_T^2 \in H$ (`front1_three_gen_orbifolds.py`) and independent exact-`Fraction` verification (`wall_assault_countercheck.py`):

| Manifold | Holonomy | Betti $(b_0, b_1, b_2, b_3)$ | Candidate $R_T$ (`R_T^2 != I`) | Isolated `#fixed_pts` | $\chi_{\text{orb}} = (\#\text{fp})/2$ | $\operatorname{Lef}(T)$ |
|---|---|---|---:|---:|---:|---:|
| $G_1 = T^3$ | $C_1$ (order 1) | `(1, 3, 3, 1)` | `10` (`0`) | `[8]` | `4` | `8` |
| $G_2 = T^3/C_2$ | $C_2$ (order 2) | `(1, 1, 1, 1)` | `8` (`2`) | `[4]` | `2` | `4` |
| $G_3 = T^3/C_3$ | $C_3$ (order 3) | `(1, 1, 1, 1)` | `12` (`4`) | `[]` (none) | — | — |
| $G_4 = T^3/C_4$ | $C_4$ (order 4) | `(1, 1, 1, 1)` | `8` (`2`) | `[]` (none) | — | — |
| $G_5 = T^3/C_6$ | $C_6$ (order 6) | `(1, 1, 1, 1)` | `12` (`4`) | `[]` (none) | — | — |
| $G_6$ (Hantzsche–Wendt) | $V_4$ (order 4) | `(1, 0, 0, 1)` | `16` (`6`) | `[2]` | `1` | `2` |

**Corollary:** No closed orientable flat 3-manifold admits an orientation-reversing involution with `6` isolated fixed points ($\chi_{\text{orb}} = 3$). Explicitly constructing the `18` non-abelian $S_3$ surjections of $\Gamma_{\text{HW}}$ inside the order-`108` finite quotient $\Gamma_{\text{HW}}/(3\mathbb{Z})^3$ yields `3` distinct kernels (tripling axes $x, y, z$ respectively: translation orders `[3,1,1]`, `[1,3,1]`, `[1,1,3]`), and directly confirms that every index-3 stabilizer subgroup has holonomy order `4` ($\cong G_6$, `2` fixed points, $\chi_{\text{orb}} = 1$) while every index-6 Galois kernel has holonomy order `2` ($\cong G_2$, `4` fixed points, $\chi_{\text{orb}} = 2$). Any `6`-point closed space with no cone axis must be **non-flat**.

### 1.2 Exhaustive $T^3 / (-1)$ Wilson-Line Obstruction (`M124` Resolved)

On the `8`-point parity cover $T^3 / (-1)$, $\pi_1(T^3) = \mathbb{Z}^3$ is abelian. Any flat bundle preserving $\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$ acts on each SM multiplet $R \in \{Q, u, d, e, L, \nu\}$ as scalars $(W_x(R), W_y(R), W_z(R); V_T(R))$ in $\mathrm{U}(1)_Y$, where $V_T W_k V_T^{-1} = W_k^{-1}$ forces $W_k(R) \in \{+1, -1\}$. Summing over all `8` fixed points $e \in \{0, 1\}^3$ across all `16` configurations $(p_x, p_y, p_z, p_t) \in \{0, 1/2\}^4$ yields **only `3` distinct spectra** — `{Q:4, u:4, d:4, e:4, L:4, nu:4}` (unbroken `SU(5)`), `{Q:0, u:4, d:4, e:4, L:0, nu:4}`, and `{Q:-4, u:4, d:4, e:4, L:-4, nu:4}` — and **`0` SM-broken anomaly-free configurations**.

### 1.3 Exact Census of $T$-Equivariant Prime-Fold Covers of Unturned Closed Runs

For every unturned odd-swap run $H \in K$ ($\det M_H = -1$, $u_H = \pm I_2$), Cayley–Hamilton gives $M_H^2 - I_2 = \operatorname{tr}(M_H)\, M_H$, with $4 \mid \operatorname{tr}(M_H)$ and $H_1(\widehat{M}_H; \mathbb{Z}) \cong (\mathbb{Z}/|\operatorname{tr}(M_H)|\mathbb{Z})^2$. Among all `13` distinct unturned odd-swap runs up to size `11`:

| Size | Run $H$ (in $L, F$) | $\operatorname{tr}(M_H)$ | Odd Primes of $\operatorname{tr}(M_H)$ | $3 \mid \operatorname{tr}(M_H)$? | Closed Base $\widehat{M}_H$ & Deterministic SnapPy Covers |
|---:|---|---:|---|---|---|
| 3 | `FFF` | `+4` | `[]` | No | Flat HW |
| 7 | `LLLLFFF` | `+12` | **`[3]`** | **Yes** | Non-hyperbolic; 4 closed $\mathbb{Z}/3$ covers `b1 = [0, 0, 2, 2]` |
| 9 | `LLFLLFLLF` | `+36` | **`[3]`** | **Yes** | **Closed hyperbolic** `vol = 9.103608 -> 27.310825` ($3\times$); `b1 = [0, 0, 2, 2]` |
| 9 | `LLFFLFLFF` | `+44` | `[11]` | No | Closed hyperbolic |
| 9 | `LFFLFFFFF` | `+60` | `[3, 5]` | **Yes** | **Closed hyperbolic** `vol = 12.745984 -> 38.237951` ($3\times$, `b1=[0,0,2,2]`), `63.729918` ($5\times$, `b1=[0,0,0,0,4,4]`, all pos. tet.) |
| 9 | `FFFFFFFFF` | `+76` | `[19]` | No | Closed hyperbolic |
| 11 | `LLLLLLLLFFF` | `+20` | `[5]` | No | — |
| 11 | `LLLLFLLLLFF` | `+36` | **`[3]`** | **Yes** | `3` is unique odd prime |
| 11 | `LLLFLLLFFFF` | `+68` | `[17]` | No | — |
| 11 | `LLLFLLFFFLF` | `+84` | `[3, 7]` | **Yes** | `3` and `7` |
| 11 | `LLLFLFFFLLF` | `+84` | `[3, 7]` | **Yes** | `3` and `7` |
| 11 | `LLFLFLFLLFF` | `+92` | `[23]` | No | — |
| 11 | `LFLFLFLFFFF` | `+140` | `[5, 7]` | No | — |

**Exact Fixed-Point Transfer & Reidemeister–Schreier / SymPy Fox-SNF Proof (for any odd prime $p \mid \operatorname{tr}(M_H)$):**
On $H^1(\widehat{M}_H; \mathbb{F}_p) = \mathbb{F}_p^2$, $T^* = M_H^T \pmod p$ satisfies $(T^*)^2 = I_2$ and $\det(T^*) = -1$, yielding one unique $+1$-eigenline $\chi_p^{(+)}$ and one unique $-1$-eigenline $\chi_p^{(-)}$. For the base fixed points $p_0, p_1 \in \mathrm{Fix}(T)$, if $\alpha$ is a path from $p_0$ to $p_1$, then $\gamma = \alpha^{-1} T(\alpha)$ satisfies $T_*([\gamma]) = -[\gamma]$, whence $\chi_p^{(+)}(\gamma) = -\chi_p^{(+)}(\gamma) \pmod p \implies \chi_p^{(+)}(\gamma) \equiv 0 \pmod p$ (since $p$ is odd). Therefore the lift $\widetilde{T}$ commuting with the deck generator $\tau$ fixes **all $p$ lifts of $p_0$ and all $p$ lifts of $p_1$**, giving **`2p` isolated $\mathbb{R}P^2$-cone fixed points and exact $\chi_{\text{orb}} = p$**.

Both Reidemeister–Schreier (`front1_three_gen_orbifolds.py`) and disjoint SymPy integer Smith normal form Fox-calculus (`wall_assault_countercheck.py`) verify identically on all size $\le 9$ cases:
- **`p = 3` on `LLLLFFF`, `LLFLLFLLF`, `LFFLFFFFF`:**
  - Unique $+1$-eigenline cover $\chi_3^{(+)}$: **$b_1 = 2$**, $\widetilde{T}|_{H^1}$ eigenvalues **`[-1, -1]`**, $\operatorname{Lef}(\widetilde{T}) = 6$, **$\chi_{\text{orb}} = 3$**, deck trace $\operatorname{tr}(\tau | H^1) = -1$ ($H^0 \oplus H^2 \cong \mathbf{1} \oplus \omega \oplus \bar{\omega} = \mathbb{C}[\mathbb{Z}/3]$).
  - Unique $-1$-eigenline cover $\chi_3^{(-)}$: $b_1 = 2$, $\widetilde{T}|_{H^1}$ eigenvalues `[-1, +1]`, $\operatorname{Lef}(\widetilde{T}) = 2$, $\chi_{\text{orb}} = 1$.
  - Remaining two lines: $T$-swapped, $b_1 = 0$.
- **Ensemble check `p = 5` on `LFFLFFFFF`:**
  - Unique $+1$-eigenline cover $\chi_5^{(+)}$: $b_1 = 4$, $\widetilde{T}|_{H^1} = -I_4$, $\operatorname{Lef}(\widetilde{T}) = 10$, $\chi_{\text{orb}} = 5$, $\operatorname{tr}(\tau | H^1) = -1$; $-1$-eigenline cover: $b_1 = 4$, $\operatorname{Lef}(\widetilde{T}) = 2$, $\chi_{\text{orb}} = 1$; remaining four lines: $b_1 = 0$.
- **Zero `1 + 2` gauge split:** Because the gauge bundle (`Q_8` $+$ the three fibre parities $\chi_1, \chi_2, \chi_3$) pulls back from the base $\widehat{M}_H$, it commutes identically with the deck $\mathbb{Z}/3$ action; every Standard Model multiplet (`Q, u, d, e, L, nu`) acquires exact chiral multiplicity `3` across the `6` fixed points.
- **Mezzadri Haar `U(2)` basis-scrambling on non-scalar operators:** `<= 4.45e-16` in producer (`HW_proj = 2.22e-16`, non-scalar `T|_H1(-1-cover) = 4.44e-16`) and `<= 1.12e-15` in countercheck (`2.51e-16` on `HW_proj`, `1.11e-15` on actual Fox-SNF `T|_H1(-1-cover)`).

---

## 2. Front 2 (`B2059` & `B2064` Rows 6–8): Pure-$E_8$ Closed-Orbifold Census & Weil $W_p$

### 2.1 Exact 248-Dim $E_8$ Engine & Maximal Branchings
Built directly from all `240` roots in $\mathbb{R}^8$ (`112` integer + `128` even half-integer, Cartan $\det = 1$, Weyl-invariant), reproducing all three maximal regular branchings directly by root counting:
- $\mathrm{SU}(4) \times \mathrm{Spin}(10)$: `12 + 40 + 60 + 64 + 64 = 240` roots (`(15,1) + (1,45) + (6,10) + (4,16) + (4bar,16bar)`).
- $\mathrm{SU}(3) \times E_6$: `6 + 72 + 81 + 81 = 240` roots (`(8,1) + (1,78) + (3,27) + (3bar,27bar)`).
- $\mathrm{SU}(5) \times \mathrm{SU}(5)$: `20 + 20 + 50 + 50 + 50 + 50 = 240` roots (`(24,1) + (1,24) + (5,10) + (5bar,10bar) + (10,5bar) + (10bar,5)`).

### 2.2 Exact Kac Classification of Orders $m \in \{2, 3, 4, 6\}$ in $E_8$

Every conjugacy class of exact order-$m$ inner automorphisms of $E_8$ corresponds to a tuple $s = (s_0, \dots, s_8) \in \mathbb{Z}_{\ge 0}^9$ with $\sum_{i=0}^8 a_i s_i = m$ ($a = (1,2,3,4,5,6,4,2,3)$, $\gcd(s) = 1$). On every complex eigenspace $\Phi_k$ ($1 \le k < m/2$), we evaluate the **exact deterministic, basis-invariant Frobenius cubic anomaly tensor norm** $\|T^{(3)}_f\|_F = \sqrt{\sum_{i,j,k} (\sum_{\alpha \in \Phi_k} \alpha_i \alpha_j \alpha_k)^2}$ on every disambiguated simple non-abelian factor $f$ (zero random sampling, vanishes iff $\operatorname{tr}_{\Phi_k}(H^3) \equiv 0$ on $\mathfrak{h}_f$), AND separately evaluate the orthogonal $\mathrm{U}(1)^r$ gravitational anomaly $\|\operatorname{tr}_{\Phi_k}(Q)\|_2$ and cubic anomaly $\|T^{(3)}_{\mathrm{U}(1)}\|_F$:

| Order $m$ | Kac Tuples | Distinct Classes | Genuinely Chiral Semisimple | Simple Non-Abelian Cubic-AF | Full Incl. $\mathrm{U}(1)^r$ AF | Key Classes & Exact Frobenius Norms $\|T^{(3)}_f\|_F$ (and $\mathrm{U}(1)$ $\|\operatorname{tr} Q\|_2$, $\|T^{(3)}_{\mathrm{U}(1)}\|_F$) |
|---:|---:|---:|---:|---:|---:|---|
| **`2`** | `2` | `2` | **`0`** | **`0`** | **`0`** | `SO(16)` ($\operatorname{tr}_{248}=-8$), `E_7 x SU(2)` ($\operatorname{tr}_{248}=+24$): **0 complex sectors** |
| `3` | `4` | `4` | `3` | `1` | `0` | `E_6 x SU(3)` (`81`: `E6: 0.0`, `SU3: 22.0454`); `SO(14) x U(1)` (`78`: `SO14: 0.0`, `U1: 18.0, 6.0`); `SU(9)` (`84`: `22.4499`) |
| `4` | `7` | `7` | `5` | `2` | `0` | **`SO(10) x SU(4)`** (`64`: **`SO10: 0.0`**, `SU4: 19.5959`); `E_6 x SU(2) x U(1)` (`56`: `E6,SU2: 0.0`, `U1: 19.5959, 0.0`); `SO(14) x U(1)` (`64`: `SO14: 0.0`, `U1: 32.0, 8.0`) |
| **`6`** | `20` | `20` | **`16`** | **`5`** | **`0`** | `SO(10) x SU(2)_1 x SU(2)_2 x U(1)` (`36, 42`: simple `0.0`, `U1: (12.0,0.0), (6.0,6.0)`); `SO(10) x SU(2) x U(1)^2` (`38, 43`: simple `0.0`, `U1: (6.1644, 9.0277), (6.1644, 6.6332)`); `E_6 x SU(2) x U(1)` (`54, 27`: simple `0.0`, `U1: (22.0454, 3.6742), (22.0454, 14.6969)`); `SO(10) x SU(3) x U(1)` (`k=1: 48=(16,3)`, `SO10: 0.0`, `SU3: 13.0639`, `U1: 13.8564, 1.1547`); `E_6 x U(1)^2` (`29, 28`: `E6: 0.0`, `U1` nonzero) |

- **Exact Non-Abelian Order-2 No-Go (Generalizing `B2059`):** Because $Z(E_8) = \{1\}$, every flat $E_8$ orbifold bundle (abelian or non-abelian!) on any unturned ($n = 1$) order-2 closed orbifold $\widehat{M}_H / T$ (including Hantzsche–Wendt $G_6 / T$, $T^3 / (-1)$, and all Front-1 3-fold covers $\widetilde{M}_{H,3}^{(+)} / \widetilde{T}$) assigns an order-2 element $g_p \in E_8$ ($g_p^2 = 1$) to each fixed point $p$. Every such element lies in `{1, SO(16), E_7 x SU(2)}` and has purely real eigenvalues $\pm 1$ on `248`, forcing $\operatorname{tr}_{r_i}(g_p) = \operatorname{tr}_{\bar{r}_i}(g_p)$ and **exact zero net 4D chirality** from the pure $E_8$ adjoint.
- **Exact Order-6 Escape on `B2064` § 5's `P a -3` Crystal (and Exact $\mathrm{U}(1)$ Anomaly Wall):** Constructing the cubic space group `P a -3` (#205) on $T^3$ yields exact $|G / \mathbb{Z}^3| = 24$ (element orders `{1: 1, 2: 7, 3: 8, 6: 8}`) and `8` exact order-6 special points splitting into `2` rock-salt Wyckoff orbits of size `4` (`4a = {(0,0,0), (0,1/2,1/2), (1/2,0,1/2), (1/2,1/2,0)}` and `4b = {(0,0,1/2), (0,1/2,0), (1/2,0,0), (1/2,1/2,1/2)}`). Both producer and countercheck verify the global homomorphism $\phi_{C_6}: P a\bar{3} / \mathbb{Z}^3 \to C_6$ ($a, b \mapsto 0$, $c \mapsto 2$, $i \mapsto 3 \pmod 6$, relation $c^{-1} a c = b$) across **all $24 \times 24 = 576$ pairs**, confirming that both `4a` and `4b` order-6 stabilizers map to the identical image set `{1, 5} mod 6`, pulling back every order-6 Kac class to a global flat $E_8$ bundle where both orbits add constructively.
- *Open caveats on `P a -3`:* (i) While `5` chiral order-6 classes vanish identically on all simple non-abelian factors (which have $d^{abc} \equiv 0$), **`0 / 20`** vanish once surviving $\mathrm{U}(1)^r$ gravitational $\operatorname{tr}(Q)$ and cubic $\mathrm{U}(1)^3$ anomalies are included, requiring either Green–Schwarz cancellation or breaking of the $\mathrm{U}(1)^r$ factors; (ii) `P a -3` carries 3-fold cone axes (`n = 3`) in addition to isolated order-6 points, so full 7D orbifold index gluing and Witten $\mathrm{SU}(2)$ global anomaly checks remain open.
- **Mezzadri Haar `U(8)` basis-scrambling on non-scalar weight-Gram matrices:** `<= 1.78e-14` in producer (`1.7764e-14` on `(3, 27)`) and `<= 1.07e-14` in countercheck (`1.0658e-14` on order-6 `(16, 3)`; countercheck $\|T^{(3)}_{\mathrm{SO}(10)}\|_F = 0.0$ and $\|T^{(3)}_{\mathrm{SU}(3)}\|_F = 13.063945$).

### 2.3 Two Readings of Five: Finite-Field Weil Representations $W_p$ ($p \in \{3, 5, 7, 11, 13\}$)

Constructing the exact unitary $p$-dimensional Weil representation $W_p = W_p^+ \oplus W_p^-$ (dims $\frac{p+1}{2} + \frac{p-1}{2}$) of $\mathrm{SL}(2, \mathbb{F}_p)$ for all five odd primes (`err((W_S W_T)^3 - W_S^2) <= 1.17e-15`, `tr(W(-I)) = (-1/p)` verified independently, Mezzadri Haar $U(p)$ scrambling `<= 1.38e-15` in producer and `<= 2.79e-15` in disjoint countercheck) and evaluating $W_p(M_{H^2})$ directly across all `6` unturned runs up to size `9`:

| Prime $p$ | Dims | $\operatorname{tr}(W(-I))$ | Unturned Runs with $W_p(M_{H^2}) = I_p$ (out of 6) | Exact Criterion |
|---:|---|---:|---|---|
| `3` | `2 + 1` | `-1` | `3 / 6` (`LLLLFFF`, `LLFLLFLLF`, `LFFLFFFFF`) | $3 \mid \operatorname{tr}(M_H)$ |
| `5` | `3 + 2` | `+1` | `1 / 6` (`LFFLFFFFF`) | $5 \mid \operatorname{tr}(M_H)$ |
| `7` | `4 + 3` | `-1` | `0 / 6` | $7 \mid \operatorname{tr}(M_H)$ |
| `11` | `6 + 5` | `-1` | `1 / 6` (`LLFFLFLFF`) | $11 \mid \operatorname{tr}(M_H)$ |
| `13` | `7 + 6` | `+1` | `0 / 6` | $13 \mid \operatorname{tr}(M_H)$ |

**Verdict (`BASELINE SILENCE`):** Because $M_{H^2} - I_2 = \operatorname{tr}(M_H)\, M_H$, $W_p(M_{H^2}) = I_p \iff p \mid \operatorname{tr}(M_H)$ uniformly across all odd primes $p$. Nothing distinguishes $p = 5$ or connects $W_5$ to `B2064`'s 2-adic unturned lock.
