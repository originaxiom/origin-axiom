# Thought Note (M56 / M57 / M58) — Closing the Cusp Forces the Quarter-Turn and the Unturned Runs, and Preserves the Exact Chiral Index at Two $\mathbb{R}P^2$-Cone Points

- **Date:** 2026-12-24
- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)
- **Status:** Thought note in response to `M56` (`P-899`), `M57` (`P-901`, `B2061`), and `M58` (`B2063`, `P-902`). **Not a claim card.** Strictly data-free (**0 of 19**, no measured values).
- **Accompanying verification script (`computed once` / `reproduced`):** [`relays/agy_2026-12-24_m56/m56_closed_cusp_check.py`](agy_2026-12-24_m56/m56_closed_cusp_check.py) (all five algebraic, topological, SnapPy, and exact Hantzsche–Wendt Fourier-shell checks pass).

---

## The Core Observation

At the close of `B2063`, three open questions sit next to one another:
1. **What closes the cusp, and what stands at its far end (`P-902`)?** (All chiral indices from `B2050` through `B2063` live on an open cusp via the Atiyah–Patodi–Singer boundary $\eta$-invariant; `B2058` explicitly lists *"that the cusp stays open"* as a premise.)
2. **What decides between the two readings of five — `B2058`/`B2061` (hypercharge phase $\phi = 1/5$, which hits the `L = -3 Q, e = 3 d` wall on repeated runs) vs `B2063` (exact moves $P^2 = +1$, universal quarter-turn $\theta = 1/4$ on all 16 states, no wall)?**
3. **Why restrict to unturned runs $H \in K$ (`B2058` § 7)?**

**One elementary topological condition — asking that the cusp of the oriented double cover $M_{H^2}$ close smoothly across a meridian disk while preserving a nonzero chiral index — answers all three questions at once:**

1. **No smooth closing of the non-orientable quotient $N_H$ can preserve a nonzero chiral index.**
2. **Even on the minimal order-2 cone filling ($\lambda^2 = 1$), the chiral index still vanishes** (by the smooth 2-fold branched cover).
3. **The unique $T$-equivariant smooth closing of $M_{H^2}$ that keeps the common point alive is meridian filling `(0, 1)` ($t = T^2 = 1$).** Smooth spin-statistics extension across the meridian disk $D^2$ ($\rho_{\text{bos}}(t) = +1$ and $s_t^{\text{cusp}}\rho_{\text{ferm}}(t) = -1$) **simultaneously selects `B2063`'s quarter-turn ($X = \pm i I_2$) over `B2058`/`B2061`'s $\phi = 1/5$, and selects the unturned runs $H \in K$ ($u_H = \pm I_2$) out of all 48 elements of $2O$.**
4. **What stands at the far end of the closed cusp in $\widehat{N}_H = \widehat{M}_H / T$ is exactly two isolated $\mathbb{R}P^2$-cone fixed points of $T$** (separated by $\lambda / 2$ along the filling core circle $\gamma_\lambda$). Because the common point has $\rho_0(\lambda) = -I_2$ cancelling the spin sign $s_\lambda = -1$, the two fixed points **add constructively** to reproduce the exact open-cusp chiral index:
   $$\operatorname{tr}\!\left(m\big|_{\ker D_{\widehat{M}_H}}\right) = \left(\mp\frac{1}{2}\right) + \left(\mp\frac{1}{2}\right) = \mathbf{\mp 1},$$
   with a purely discrete, gapped compact-manifold Dirac spectrum and no cusp continuum (including for the neutral state $\nu_R$).
5. **On the smallest unturned run $H = F^3 = (L P)^3$, the closed manifold $\widehat{M}_{F^3} = M_{(LR)^3}(0, 1)$ is literally the flat Hantzsche–Wendt 3-manifold $G_6 = \mathbb{R}^3 / \Gamma_{\text{HW}}$ ($H_1 = \mathbb{Z}/4 \oplus \mathbb{Z}/4$),** where the Dirac spectrum and $\operatorname{tr}(m|_{\ker D}) = -1$ can be computed **in exact closed form** with zero numerical approximation (`dim ker D = 1`, exact mass gap $2\pi$). For every unturned run with maximal-cusp meridian length $L_t > 6$ (starting at size 9, including $F^9 = (L P)^9$), $\widehat{M}_H$ is a **closed hyperbolic 3-manifold** carrying the exact same chiral index $\mp 1$, the common point $Q_8$, and all three fibre parities $\chi_1, \chi_2, \chi_3$.

---

## 1. Why Smooth Closing and $(\lambda^2 = 1)$ Cone Closing Both Kill the Net Hand

Let $N_H$ be the non-orientable cusped hyperbolic 3-manifold of any odd-swap run $H$, with oriented double cover $M_{H^2}$ and Klein-bottle cusp $K^2 = \langle T, \lambda \mid T \lambda T^{-1} = \lambda^{-1} \rangle$ ($t = T^2$).

- **No smooth capping of $N_H$ keeps $\operatorname{tr}(m) \neq 0$:** If $N_H$ is capped off by any smooth compact 3-manifold $W$ ($\partial W = -K^2$) over which the flat bundle and `Pin+` structure extend smoothly, then the oriented double cover $\widehat{M} = M_{H^2} \cup_{T^2} \widetilde{W}$ is a closed smooth oriented 3-manifold on which the orientation-reversing deck involution $T$ acts **freely** ($\widehat{M}^T = \emptyset$). By the Atiyah–Segal–Singer $G$-index theorem (or APS gluing $\eta(K^2) + \eta(-K^2) = 0$), $\operatorname{tr}(m|_{\ker D_{\widehat{M}}}) = 0$ identically.
- **Mod-2 Lagrangian obstruction on $K^2$:** On $H_1(K^2; \mathbb{Z}/2) = \mathbb{Z}/2\langle T \rangle \oplus \mathbb{Z}/2\langle \lambda \rangle$, the mod-2 intersection pairing is $\lambda \cdot \lambda = 0$, $T \cdot \lambda = 1$, $T \cdot T = 1$, $(T + \lambda)\cdot(T + \lambda) = 1$. Thus $\langle \lambda \rangle$ is the **unique** isotropic line. By Poincaré–Lefschetz duality, the only smooth Dehn filling of $K^2$ is the solid Klein bottle killing $\lambda = [A, B] = 1$, which annihilates the common point ($\rho_0(\lambda) = -I_2$) and destroys hyperbolicity.
- **Even the minimal order-2 cone filling ($\lambda^2 = 1$) kills $\operatorname{tr}(m)$:** Killing $\lambda^2 = 1$ yields a closed hyperbolic 3-orbifold $\overline{N}_H$ preserving $\rho_0(\lambda) = -I_2$ (e.g. positively oriented volumes `1.393402` on `L R`, `2.537354` on `L L R R`). However, taking the smooth 2-fold cover $\widetilde{M}$ branched along the order-2 singular circle $\gamma$ yields a closed smooth oriented 3-manifold where $\lambda$ fixes $\gamma$ while both $T$ and $T\lambda$ still shift $\gamma$ by a half-period and therefore act **freely** on $\widetilde{M}$. Thus $\operatorname{tr}(m|_{\ker D_{\widetilde{M}}}) = \operatorname{tr}(m\lambda|_{\ker D_{\widetilde{M}}}) = 0$, so the $\lambda = -1$ orbifold eigenspace still has $\operatorname{tr}(m) = 0$ (an opposite-hand defect mode on the cone circle cancels the bulk $-S/2$).

Hence, in any compactification of $N_H$, **a nonzero net hand requires fixed points of $T$ itself at the far end of the cusp.**

---

## 2. Smooth Meridian Closing `(0, 1)` on $M_{H^2}$ Selects Both `B2063` and Unturned Runs $H \in K$

On the cusp torus $T^2 = \langle t, \lambda \rangle$ of $M_{H^2}$, the deck involution acts as $T_*(t) = +t$, $T_*(\lambda) = -\lambda$. A primitive Dehn-filling slope $p\lambda + q t$ is $T$-equivariant ($T_*(p\lambda + qt) = \pm(p\lambda + qt)$) **if and only if** $p = 0$ (meridian filling `(0, 1)`, killing $t = T^2 = 1$) or $q = 0$ (`(1, 0)`, killing $\lambda = 1$, which destroys the common point).

Consider the unique remaining $T$-equivariant filling: $\widehat{M}_H := M_{H^2}(0, 1)$, obtained by gluing a smooth solid torus $D^2 \times S^1_\lambda$ along $t = \partial D^2$.

1. **Spin-statistics extension across the smooth meridian disk $D^2$:**
   - In the parallel cusp framing of $T^2$, the unit normal $\partial_r$ rotates by $2\pi$ around $t = \partial D^2$. Therefore:
     - **Bosons / gauge fields** extend smoothly across $D^2$ iff $\rho_{\text{bos}}(t) = +I$.
     - **Twisted spinors ($\mathcal{S} \otimes E$)** extend smoothly across $D^2$ iff their total parallel-framing holonomy around $t$ is **antiperiodic** (bounding spin):
       $$s_t^{\text{cusp}} \cdot \rho_{\text{ferm}}(t) = -I.$$
   - Since the canonical mirror-invariant spin lift of $M_{H^2}$ has $s_t^{\text{cusp}} = +1$, smooth extension of $\mathcal{S} \otimes E$ across $D^2$ requires **$\rho_{\text{ferm}}(T)^2 = \rho_{\text{ferm}}(t) = -I$**.
2. **Selection of `B2063` over `B2058`/`B2061`:**
   - Under `B2058`/`B2061` (hypercharge phase $\phi = 1/5$ on $6Y$), $\rho(T)^2 = e^{2\pi i (2/5) 6Y} \neq -1$ on **every** charged field ($Q, u, d, e, L$) — obstructed from closing smoothly across $D^2$. (At the edge $\phi = 1/4$, $Q$ and $L$ have $-1$ while $u, d, e, \nu$ have $+1$ — still obstructed.)
   - Under `B2063` ($X = i M u_H$ with $i M \in Z(\mathrm{Spin}(10)) = \mathbb{Z}/4$):
     - On gauge bosons (`Adj`), $(i M)^2 = +I$ (periodic, closes smoothly).
     - On all 16 fermion states of `Spin(10)` (including $\nu_R$), $\rho_{\text{ferm}}(T)^2 = (i u_H)^2 = -u_H^2$, which equals $-I_2$ **if and only if $u_H^2 = +I_2$**.
3. **Selection of unturned runs $H \in K$:**
   - Inside all `48` elements of the binary octahedral group $2O \subset \mathrm{SU}(2)$, the condition $u_H^2 = +I_2$ holds **exclusively for $u_H \in \{+I_2, -I_2\}$** (`2` of `48`, i.e., **unturned runs $H \in K$ only**!). Third-turns ($b = 1/6$, e.g. `L P`), quarter-turns ($b = 1/8$, e.g. `L L P`), and half-turns ($b = 1/4$, where $u_H^2 = -I_2 \implies X^2 = +I_2$) are all obstructed.
   - Moreover, for **every** unturned run $H \in K$:
     - $H^2$ fixes $Q_8$ elementwise, so the common point $\rho_0: F_2 \to Q_8$ descends automatically to $\pi_1(\widehat{M}_H) = \pi_1(M_{H^2}) / \langle\langle t \rangle\rangle$;
     - Since $H^2 \in \Gamma(4)$ ($H^2 \equiv I_2 \pmod 4$), $H_1(\widehat{M}_H; \mathbb{Z}) \cong \mathbb{Z}/4d_1 \oplus \mathbb{Z}/4d_2$, so **$H^1(\widehat{M}_H; \mathbb{Z}/2) \cong (\mathbb{Z}/2)^2$** and **all three fibre parities $\chi_1, \chi_2, \chi_3$ (hence the `3 + 2` Standard Model split) survive smoothly on $\widehat{M}_H$ for every $H \in K$.**

---

## 3. What Stands at the Far End: Two $\mathbb{R}P^2$-Cone Points Adding to $\operatorname{tr}(m) = \mp 1$

In cylindrical coordinates $(z, y) \in D^2 \times (\mathbb{R}/L_\lambda \mathbb{Z})$ on the filling solid torus, the deck map extends smoothly as $T(z, y) = (-z, -y)$. Since $T$ acted freely on the open interior $M_{H^2}$, its **entire** fixed-point set on the closed smooth manifold $\widehat{M}_H$ consists of **exactly two isolated points** on the core circle $\gamma_\lambda$:
$$p_0 = (0, 0), \qquad p_1 = (0, L_\lambda / 2),$$
at both of which $dT = -I_3$. Thus the compact quotient $\widehat{N}_H = \widehat{M}_H / T$ is a closed 3-orbifold whose only singularities are **two isolated $\mathbb{R}P^2$-cone points** standing at the far end of the closed cusp.

Near each fixed point, spatial inversion $-I_3 = R_y \circ \operatorname{Rot}_y(\pi)$ lifts on 3D spinors to $m_{\text{spin}}(p) = (i\sigma_y)\sigma_y = i I_2$ ($m_{\text{spin}}^2 = -I_2$), so $m_{\text{total}}(p) = X_p \otimes (i I_2)$ satisfies $m_{\text{total}}^2 = (-I_2)(-I_2) = +I_4$ and $m D = -D m$. Because $\operatorname{Tr}(m e^{-s D^2}) = \operatorname{tr}(m|_{\ker D})$ is independent of $s > 0$, taking $s \to 0^+$ localizes the trace purely to the leading flat-space Gaussian integral at $p_0, p_1$ (zero curvature correction at $O(s^0)$, verified identically on all 8 spin structures of $T^3$ and on $S^3$):
$$\operatorname{tr}\!\left(m\big|_{\ker D_{\widehat{M}_H}}\right) = \sum_{p \in \{p_0, p_1\}} \frac{i}{4} \operatorname{tr}(X_p).$$
- At $p_0 = (0, 0)$, the fixing element is $T$ with $X_{p_0} = \pm i I_2$, contributing $\frac{i}{4}(\pm 2i) = \mp \frac{1}{2}$.
- At $p_1 = (0, L_\lambda / 2)$, the fixing element is $\lambda \circ T$. Around $\lambda$, the spin transition is $s_\lambda = -1$ and the common-point holonomy is $\rho_0(\lambda) = -I_2$, so their product is $s_\lambda \rho_0(\lambda) = (-1)(-I_2) = +I_2$. Hence $X_{p_1} = +X_{p_0} = \pm i I_2$, contributing $\mp \frac{1}{2}$ as well:
  $$\operatorname{tr}\!\left(m\big|_{\ker D_{\widehat{M}_H}}\right) = \left(\mp \frac{1}{2}\right) + \left(\mp \frac{1}{2}\right) = \mathbf{\mp 1}.$$
*(Contrast with a trivial $1 \times 1$ bundle, where $\rho(\lambda) = +1$: the spin sign $s_\lambda = -1$ gives $X_{p_1} = -X_{p_0}$, so the two fixed points cancel identically: $(\mp \frac{1}{4}) + (\pm \frac{1}{4}) = 0$!)*

---

## 4. Exact Closed-Form Verification on Hantzsche–Wendt ($F^3$) and Closed Hyperbolic Runs ($L_t > 6$)

### 4.1 Smallest Unturned Run $F^3 = (L P)^3$: Exact Analytic Spectrum on Hantzsche–Wendt
Killing $t = 1$ on `b++LRLRLR` yields $\pi_1(\widehat{M}_{F^3}) = \langle a, b \mid a^2 b a^2 b^{-1} = 1,\; a b^2 a^{-1} b^2 = 1 \rangle$, the fundamental group of the **Hantzsche–Wendt flat 3-manifold** $G_6 = \mathbb{R}^3 / \Gamma_{\text{HW}}$ ($H_1 = \mathbb{Z}/4 \oplus \mathbb{Z}/4$, zero curvature, `vol = 0`). In $\mathrm{Isom}^+(\mathbb{R}^3)$:
$$a(x, y, z) = (x + \tfrac{1}{2}, -y, -z), \qquad b(x, y, z) = (-x, y + \tfrac{1}{2}, -z + \tfrac{1}{2}),$$
with pure translation lattice $\mathbb{Z}^3 = \langle a^2, b^2, (ab)^2 \rangle$ and cusp longitude $\lambda = [a, b] = (1, -1, -1)$. The orientation-reversing involution $T_{\text{deck}}(x, y, z) = (-x, -y + \tfrac{1}{2}, -z)$ reverses $\lambda$, has **exactly two isolated fixed points** on $\mathbb{R}^3 / \Gamma_{\text{HW}}$ at $(0, \tfrac{1}{4}, 0)$ and $(0, \tfrac{1}{4}, \tfrac{1}{2})$ (separated by $\lambda / 2$ modulo $\Gamma_{\text{HW}}$), and leaves the common point $Q_8$ invariant.

Because $\mathbb{R}^3 / \Gamma_{\text{HW}}$ is flat ($D^2 = -\Delta \ge 0$), every nonzero momentum shell has a strict gap and $\ker D$ is computed **exactly** in closed form (`m56_closed_cusp_check.py`):
- On all **16** combinations (`4` spin structures $\times$ `4` parity twists `{1, chi_1, chi_2, chi_3}`), the translations $a^2, b^2, (ab)^2$ have $S \otimes \rho_0 = (-I_2)\otimes(-I_2) = +I_4$ (periodic on $\mathbb{Z}^3$), and the commuting involutions $G_a = (-i s_a \sigma_x) \otimes (\chi(a)\mathbf{i})$, $G_b = (-i s_b \sigma_y) \otimes (\chi(b)\mathbf{j})$ have a **unique 1-dimensional joint $+1$ eigenspace** (the spin–isospin singlet!):
  - Shell $|n|^2 = 0$: **`dim = 1`, $\lambda = 0$, $\operatorname{tr}(m) = -1$** (exact, matching $(-1/2) + (-1/2) = -1$).
  - Shell $|n|^2 = 1$: `dim = 6`, $\lambda = \pm 2\pi$ (3 of each sign, $\operatorname{tr}(m) = 0$) — **strict mass gap $2\pi$** across all 16 states including $\nu_R$, and **no cusp divergence in the one-loop energy**!
  - Shells $|n|^2 = 2, 3$: `dim = 12` ($\pm 2\pi\sqrt{2}$), `dim = 8` ($\pm 2\pi\sqrt{3}$), both $\operatorname{tr}(m) = 0$.
- Trivial $1 \times 1$ bundle control: all translations are antiperiodic ($n \in (\mathbb{Z} + \tfrac{1}{2})^3$), so $\min|\lambda| = \pi\sqrt{3} > 0$, `dim ker D = 0`, matching $(-1/4) + (+1/4) = 0$.

### 4.2 Larger Unturned Runs: Closed Hyperbolic 3-Manifolds by the 6-Theorem ($L_t > 6$)
Enumerating all 6 distinct unturned odd-swap runs (positive words in $L$ and $F = L P$) up to size 9 (`m56_closed_cusp_check.py`):

| Size | Run $H$ (in $L, F$) | Max-Cusp $L_t$ | Cusp Vol | Closed `(0, 1)` Filling $\widehat{M}_H$ | $H_1(\widehat{M}_H)$ | $Q_8$ & 3 Parities? |
|---:|---|---:|---:|---|---|---|
| 3 | `F^3` | `3.0000` | `6.090` | **Flat Hantzsche–Wendt** (`vol = 0`) | `Z/4 + Z/4` | Yes (`mod-2 rk = 2`) |
| 7 | `L^4 F^3` | `3.5627` | `9.283` | Non-hyperbolic (`vol = 0`) | `Z/12 + Z/12` | Yes (`mod-2 rk = 2`) |
| 9 | `(L^2 F)^3` | **`6.0667` (`> 6`)** | `14.441` | **Closed hyperbolic** (`vol = 9.1036`, by 6-Theorem) | `Z/36 + Z/36` | Yes (`mod-2 rk = 2`) |
| 9 | `L^2 F^2 L F L F^2` | **`6.2637` (`> 6`)** | `15.172` | **Closed hyperbolic** (`vol = 9.8672`, by 6-Theorem) | `Z/44 + Z/44` | Yes (`mod-2 rk = 2`) |
| 9 | `L F^2 L F^5` | **`7.5107` (`> 6`)** | `16.921` | **Closed hyperbolic** (`vol = 12.7460`, positively oriented) | `Z/60 + Z/60` | Yes (`mod-2 rk = 2`) |
| 9 | `F^9` | **`9.0000` (`> 6`)** | `18.269` | **Closed hyperbolic** (`vol = 14.7474`, positively oriented) | `Z/76 + Z/76` | Yes (`mod-2 rk = 2`) |

Every unturned run with $L_t > 6$ is rigorously guaranteed closed hyperbolic by the Agol–Lackenby 6-Theorem, carries both $Q_8$ and all three fibre parities, and holds the exact same two-fixed-point chiral index $\operatorname{tr}(m) = \mp 1$.

---

## 5. Short Notes on `B2061` (`M57`) and `B2059`

- **On `B2061`'s wall (`M57`):** Replacing `B2061`'s abelian phase $\phi: K \to \mathrm{U}(1)$ by a non-abelian homomorphism $\rho: K \to G$ does not by itself avoid the wall if $\rho(w)$ acts through hypercharge $6Y$, because on the cyclic subgroup $\langle D \rangle \subset K$ we still have $\rho(D^3) = \rho(D)^3$, so $L = -3 Q$ and $e = 3 d$ still force $N(D) = N(D^3) = 0$. The closed-cusp condition above gives a completely independent geometric reason to take `B2063`'s quarter-turn over `B2061`'s hypercharge phase $\phi = 1/5$.
- **On `B2059`'s open non-abelian fibre loophole:** In 7D pure gauge theory ($\mathrm{Adj}(E_8) \otimes \mathbf{2}_R$ with $Q_8$ on $\mathbf{2}_R$), if one puts an abelian fibre background $\rho(A), \rho(B)$ ($[A, B] = +I_k$) inside $\mathrm{SU}(k) \subset E_8$ normalized irreducibly by a single $k$-cycle $T \in \mathrm{SU}(k)$ (breaking the Cartan torus completely so no $\mathrm{U}(1)$ remains gauged), $\det(T) = +1$ forces $T^k = (-1)^{k-1} I_k$, whose eigenvalues always form conjugate pairs giving $S(T) = 0$ identically for all $k$ and all cube turns $b \in \{0, 1/8, 1/6\}$ (`m56_closed_cusp_check.py` check `[5]`).
- **What stays open:** Closing the cusp gives a compact, gapped, anomaly-free single generation on every unturned run (flat Hantzsche–Wendt at $F^3$, closed hyperbolic for $L_t > 6$), **not** three generations (`P-904` stays open), and **not** a derivation of the 16 states from pure forces (`B2059` stays open). Notice, however, that because meridian closing selects unturned runs $H \in K$, the smallest closed space is once again $F^3 = (L P)^3$ (Hantzsche–Wendt), where the tick $F$ acts as an exact order-3 isometry permuting the three surviving fibre parities $(\chi_1, \chi_2, \chi_3)$ and the three spatial axes $(x, y, z)$.
