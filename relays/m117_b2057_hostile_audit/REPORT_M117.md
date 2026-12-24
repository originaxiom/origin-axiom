# M117 Hostile Referee Report — `B2057` Assumptions & the `P = L^-1 F` Premise (`origin/main @ 9eab2b95f`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Pre-registration:** [`EXPECT_M117.md`](./EXPECT_M117.md) committed prior to opening `B2057` or `GENESIS.md` at `576c8beff` (`sha256: a9f3be9bdd9c35e5673f1f091e17d3c0bb74061d2fd4a47e4ad9a252d8c96d07`).
- **Independent verifier:** [`m117_audit.py`](./m117_audit.py) and raw output [`m117_audit_run.txt`](./m117_audit_run.txt) (zero `main` code or data imported).
- **Guardrails:** Strictly `0 of 19` (zero empirical data); `P-896` untouched; `ZERO_NON_RELAY_DIFFS`.

---

## Executive Verdict

1. **`B2057` (sparing the sums, attacking the three named assumptions):**
   - **(1a) Leading coefficient of an unbounded cusp energy deciding a phase — DOES NOT DECIDE THE PHYSICAL MINIMUM WITHOUT EXTRA ASSUMPTIONS:** The cusp energy at $\phi = 1/5$ is **negative** and diverges to **$-\infty$** as $t_{\max}^5 \to \infty$; standard spectral regularization on a finite-volume hyperbolic 3-manifold **subtracts** precisely this divergent cusp-volume piece, leaving only the uncomputed $O(1)$ finite part. While $V(1/5) \in Z(SU(5))$ guarantees $V_{\text{core}}'(1/5) = 0$ on an $SU(5)$-preserving core, it does **not** guarantee $V_{\text{core}}''(1/5) > 0$ or global minimality of `1/5` over other center points (`0`, `2/5`); and if the core breaks $SU(5)$, any non-zero slope shifts the minimum off `1/5` at finite $t_{\max}$.
   - **(1b) Trace `3` on a 7D vector under orientation-reversing elements — EXACT IN THE FLAT-CUSP ASYMPTOTIC LIMIT (`t -> inf`), WITH THREE CATCHES:** In flat-space Feynman gauge ($\xi = 1$), $\operatorname{tr}(R_y) - 2 = (4 + 2 - 1) - 2 = \mathbf{3}$ in $D = 7$ (matching the gauge-invariant physical transverse count $4 - 1 = 3$; and $0$ in $D = 4$). **Three catches:**
     1. *Heat-kernel power misstatement in `B2057`'s prose:* integrating the $y$-dependent reflection displacement $\Delta(x,y) = ((k+\tfrac{1}{2})M, -2y + mL)$ over $y \in [0, L)$ and summing over $m$ yields $\sqrt{\pi s}$ instead of $L$, so the odd-element sum scales as $M/|(k+\tfrac{1}{2})M|^{D-1} = M/|(k+\tfrac{1}{2})M|^6$ (independent of $L$), **not** $1/|\text{disp}|^7$. Both even and odd sectors still scale as $t^{D-2} = t^5$ (so `1/5` vs `3/10` survives), but the prose formula misstates the odd-sector kernel.
     2. *Curved-cusp breakdown:* on the actual hyperbolic cusp ($K = -1$), the vector Lichnerowicz operator has Ricci shift $R_M{}^N = \operatorname{diag}(0,0,0,0,-2,-2,-2)$ on internal $(A_x, A_y, A_t)$ (absent on $A_\mu$ and ghosts) plus Christoffel mixing between $A_t$ and $(A_x, A_y)$. Trace `3` is valid only at leading order $t \to \infty$ ($k^2 \sim t^2 \gg |R| = 2$), not for subleading $O(t_{\max}^3)$ or finite $O(1)$ terms.
     3. *Inner vs outer lift:* trace `3` with $\cos(2\pi(2k+1)5\phi)$ assumes `T` acts on the `SU(5)` gauge field by the **inner** automorphism $A_M \mapsto V A_M V^{-1}$ (inherited from `B2056`'s linear `Pin+` lift), not the outer geometric-CP lift $A_M \mapsto -V A_M^T V^{-1}$ (which flips $Y \to -Y$ and gives $\operatorname{tr}_{\text{adj}}(C) = 10 - 14 = -4$ at $V = I$).
   - **(1c) Gapless neutral companion ($\nu$ on the wall) — DECOUPLES FROM $\partial_\phi V_{\text{eff}}(\phi)$ AT 1-LOOP (AND ALL PURE-`SU(5)` LOOPS), BUT INVALIDATES THE TOTAL HYPERBOLIC SPECTRAL ENERGY:** Because $6Y(\nu) = 0$, $\nu$ is strictly $\phi$-independent at 1-loop (`max variation = 2.84e-14`) and (as an `SU(5)` singlet $\mathbf{1}$) decouples from `SU(5)` gauge bosons at all pure-`SU(5)` loop orders. However, on the actual hyperbolic 3-manifold $N^3$, a massless spinor with trivial holonomy on the cusp ($\theta_\nu = 0$, non-bounding wall) has a **continuous spectrum reaching $E = 0$**, so its discrete spectral zeta function and total Casimir energy do **not** exist; only the relative $\phi$-dependent potential $V_{\text{eff}}(\phi) - V_{\text{eff}}(\phi_0)$ of the charged sector is well-defined at 1-loop.

2. **The `P = L^-1 F` premise (`S308a`, across `GENESIS.md` and `B2053`–`B2057`):**
   - **Algebraically right (conditionally), status-wise WRONG (status-laundering):**
     - *Algebra:* exact (`L^-1 F = P`, `R = P L P = L^-1 F^2`, `<L, F> = <L, R, P> = GL(2, Z)`).
     - *Status catch in `9eab2b95f:GENESIS.md`:* `GM5c` (line 147) and the `v1.65` changelog (line 761) explicitly state: **"Both branches of this fork are still carried... the status cell is unchanged, OPEN. No status cell of an existing item changes."** Calling the tick "carried since v1.65" and combining it with `GM5b` (`ADOPTED`) does **not** close `GM5c` — it merely shows that the *tick-as-act branch* of `GM5c` (`OPEN`) + `GM5b` (`ADOPTED`) is equivalent to the *swap-as-move branch* of `GM5c` (`OPEN`).
   - **Does anything in `B2053`–`B2057` use more?**
     - **No extra group generator beyond `<L, F> = GL(2, Z)`.** In fact, exhaustively verified for $n = 1..8$: **every** closed run $w P \in \{L, R\}^n P$ is either already a positive word in $\{L, F\}^n$ with an odd number of $F$'s (exact half, $2^{n-1}$ of $2^n$) or its $P$-conjugate ($L \leftrightarrow R$) is, and `traces({L, R}^n P) == 2 * traces({L, F}^n_odd)` identically.
     - Arc-by-arc breakdown:
       - `B2053`, `B2056` (§2–4), `B2057`: need only conjugacy classes of odd-swap hyperbolic runs — realized by **positive words in `{L, F}`** (neither bare $P$ nor $L^{-1}$ is needed).
       - `B2054`: uses the positive-word size-$n$ measure on `{L, R}^n P`, which weighs every `{L, F}^n_odd` class identically by a factor of `2` (so all ratios and decay rates are identical on `{L, F}^n_odd`; note that this is positive-word length, *not* `GM5b` inverse-word length).
       - `B2055` and `B2056` §1: explicitly use $P = L^{-1} F$ as an element of $\mathrm{GL}(2, \mathbb{Z})$ (a mirror side of the quotient triangle $\mathbb{H}^2/\mathrm{GL}(2,\mathbb{Z})$ in `B2055`; the mod-5 intertwiner $\rho(P/2)$ in `B2056` §1) — which requires `GM5c`'s tick branch + `GM5b`, and nothing more.

---

## Detailed Audit

### Part 1: `B2057` Assumptions

#### 1(a). Leading coefficient of an unbounded cusp energy vs uncomputed finite part

Near a hyperbolic cusp $ds^2 = (dx^2 + dy^2 + dt^2)/t^2$ ($t \ge t_0$) with Klein-bottle cross-section $K_t$ of proper linear dimensions $M(t) = M_0/t$, $L(t) = L_0/t$, integrating the local flat-Klein-bottle Casimir energy density over $dV_{\text{int}} = dx\,dy\,dt/t^3$ up to a cusp cutoff $t_{\max}$ yields:
$$V_{\text{eff}}(\phi; t_{\max}) = C_{\text{cusp}}\, t_{\max}^5\, c(\phi) + V_{\text{sub}}(\phi; t_{\max}) + V_{\text{core}}(\phi).$$

1. **Divergence to $-\infty$ at $\phi = 1/5$:** In our independent exact flat-Klein-bottle heat-kernel evaluation (`m117_audit.py` `[1.1]`, $D = 7$, $M = L = 1$):
   - $c(1/5) = -163.0999 < 0$, vs $c(0) = -156.8543$, $c(1/4) = +4.6010$, $c(3/10) = +134.5604$, $c(2/5) = -161.5221$.
   - Because $c(1/5) < 0$, the cusp integral diverges to **$-\infty$** as $t_{\max} \to \infty$. Minimizing $c(\phi)$ decides $\phi$ only under a rigid, $\phi$-independent cusp cutoff $t_{\max} \gg 1$ with zero gravitational back-reaction and no $\phi$-dependent cusp boundary counterterm.
2. **Spectral regularization subtracts the leading cusp term:** On a finite-volume non-compact hyperbolic 3-manifold, defining a finite 1-loop effective potential via spectral zeta regularization requires subtracting the continuous-spectrum (Eisenstein) divergence. That subtraction removes the divergent $t_{\max}^5 c(\phi)$ volume term completely, leaving only the $O(1)$ finite part (geodesic sum + scattering phase $\varphi'(s)/\varphi(s)$) — which `B2057` has not computed.
3. **Symmetry protection vs global minimality of the finite part:** At $\phi = 1/5$, $V = \exp(2\pi i (1/5) 6Y)$ acts on the fundamental $\mathbf{5}$ as $e^{2\pi i \cdot 3/5} I_5 \in Z(SU(5))$ (`max_diff = 2.48e-16`, `|z^5 - 1| = 6.66e-16`), and `c'(1/5) = 0.00e+00`, `c''(1/5) = +188147.79 > 0`.
   - If the compact core preserves $SU(5)$, then $V_{\text{core}}'(1/5) = 0$ holds automatically by $SU(5)$ invariance ($\operatorname{tr}(Y) = 0$). Even then, symmetry does **not** fix the sign of $V_{\text{core}}''(1/5)$ or guarantee that `1/5` beats other center points (`0`, `2/5`) in $V_{\text{core}}$.
   - If the compact core breaks $SU(5)$ ($s = V_{\text{core}}'(1/5) \neq 0$), then at any finite $t_{\max}$ the true minimum shifts off `1/5` by $\delta\phi \approx -s / (C_{\text{cusp}} t_{\max}^5 c''(1/5)) \neq 0$, immediately breaking exact $SU(5)$ restoration.

#### 1(b). Trace `3` on a 7D vector under orientation-reversing elements

On $\mathbb{R}^{1,3} \times K \times \mathbb{R}_t$ in background-field Feynman gauge ($\xi = 1$), the reflection $R_y = \operatorname{diag}(+1,+1,+1,+1,+1,-1,+1)$ on $A_M$ ($M = 0..3, x, y, t$) has trace `5`, and the two Faddeev–Popov adjoint scalar ghosts $(c, \bar c)$ transform as true scalars (`+1` each, forced by gauge invariance $A_M \to A_M + \partial_M \alpha$), giving `5 - 2 = 3` in $D = 7$ (matching the gauge-invariant physical transverse count $4 - 1 = 3$; and `2 - 2 = 0` in $D = 4$, verified in `[1.4]` and `[1.1]`).

**Three hostile catches:**
1. **Odd-element heat-kernel power is $D - 1 = 6$, not $D = 7$:** For an orientation-reversing element $g = T^{2k+1} l^m$: $(x, y) \mapsto (x + (k+\tfrac{1}{2})M, -y + mL)$, the displacement $\Delta(x,y) = ((k+\tfrac{1}{2})M, -2y + mL)$ depends on $y$. Integrating over $y \in [0, L)$ and summing over $m \in \mathbb{Z}$ gives:
   $$\sum_{m \in \mathbb{Z}} \int_0^L e^{-(-2y + mL)^2/(4s)}\,dy = \frac{1}{2}\sqrt{4\pi s} = \sqrt{\pi s},$$
   so the integrated odd-element contribution is $\propto M / |(k+\tfrac{1}{2})M|^{D-1} = M / |(k+\tfrac{1}{2})M|^6$ (completely independent of $L$!), **not** $M L / |\text{disp}|^7$. Because $M(t) = M_0/t$, both even ($t^{-2}/t^{-D}$) and odd ($t^{-1}/t^{-(D-1)}$) sectors scale identically as $t^{D-2} = t^5$, so the `1/5` vs `3/10` splitting (`E_tot(3/10) - E_tot(1/5) = +297.66`) survives — but `B2057`'s prose description (*"sum over $g \neq 1$ of $\operatorname{tr}(g)/|\text{disp}|^7$"*) misstates the odd-element kernel and its $L$-dependence.
2. **Curved-cusp breakdown:** On the hyperbolic 3-manifold $N^3$ ($K = -1$), the vector Lichnerowicz operator in Feynman gauge is $(-\nabla^2 \delta_M^N + R_M{}^N) A_N$ with $R_M{}^N = \operatorname{diag}(0,0,0,0,-2,-2,-2)$, and Christoffel symbols mix $A_t$ with $(A_x, A_y)$. The 4D components $A_\mu$ and scalar ghosts have $R = 0$, while internal $(A_x, A_y, A_t)$ carry $R = -2$. Hence the 7 components and 2 ghosts do **not** share one scalar heat kernel on the curved manifold; trace `3` holds only in the asymptotic flat-cusp limit $t \to \infty$ ($k^2 \sim t^2 \gg |R| = 2$).
3. **Inner vs outer automorphism lift:** Using $\operatorname{tr}_{\text{adj}}(T) = \sum e^{\pm 2\pi i \cdot 5\phi}$ assumes `T` acts on the `SU(5)` gauge field by the **inner** lift $A_M \mapsto V A_M V^{-1}$ (consistent with `B2056`'s linear `Pin+` lift), rather than the outer charge-conjugation / geometric-CP lift $A_M \mapsto -V A_M^T V^{-1}$ (which flips $Y \to -Y$ and gives $\operatorname{tr}_{\text{adj}}(C) = 10 - 14 = -4$ at $V = I$).

#### 1(c). Gapless neutral companion ($\nu$ on the wall)

1. **Decoupling from $\phi$-minimization:** Since $6Y(\nu) = 0$, $\nu$ does not couple to $\phi$ at 1-loop (`E(16) - E(15) = +0.534946`, max variation `2.84e-14` across $\phi \in [0, 0.4]$), and as an `SU(5)` singlet $\mathbf{1}$ it decouples from `SU(5)` gauge bosons at all pure-`SU(5)` loop orders. Thus $\nu$ drops out identically from $\partial_\phi V_{\text{eff}}(\phi)$ and from energy differences $V_{\text{eff}}(\phi) - V_{\text{eff}}(\phi_0)$.
2. **Ill-defined total energy on the hyperbolic cusp:** On the flat Klein bottle in $D = 7$, the image sum for $\nu$ converges only because $7 > 2$. On the actual hyperbolic 3-manifold $N^3$, a massless spinor with trivial holonomy on the cusp ($\theta_\nu = 0$, non-bounding / wall spin structure) has a **continuous spectrum reaching $E = 0$** (zero gap at the cusp). Consequently, the discrete spectral zeta function and total Casimir energy do **not** exist for the $\nu$ channel (IR divergence at $\lambda \to 0$); `B2057` should speak of the $\phi$-dependent energy difference of the charged sector, not the total energy of a generation containing a gapless $\nu$ on the wall.

---

### Part 2: Audit of the `P = L^-1 F` Premise (`S308a`)

#### 2(a). Is `main`'s reading of `GENESIS` right?

- **Algebra (conditional): YES.** With $L = \bigl(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\bigr)$, $R = \bigl(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\bigr)$, $P = \bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)$, $F = L P$, we verified `L^-1 F = P` and `R = P L P = L^-1 F^2` (`m117_audit.py` `[2.1]`), so `<L, F> = <L, R, P> = GL(2, Z)`.
- **GENESIS status: NO — `S308a` silently upgrades an `OPEN` branch to an adopted premise.**
  - In `9eab2b95f:GENESIS.md` line 147 (`GM5c`) and line 761 (`v1.65` changelog), `GM5c` is explicitly **`OPEN`**, and `v1.65` states verbatim:
    > *"Both branches of this fork are still carried, and what would decide between them now has a name... GM5c stays OPEN."* (line 147)
    > *"GM5c: the tick is carried as an act... the status cell is unchanged, OPEN... No status cell of an existing item changes."* (line 761)
  - Therefore, `P = L^-1 F` does **not** remove `GM5c` as an open premise. It proves only the equivalence:
    $$\text{(tick-as-act branch of GM5c, OPEN)} + \text{(GM5b, ADOPTED)} \;\Longleftrightarrow\; \text{(swap-as-move branch of GM5c, OPEN)}.$$

#### 2(b). Does anything in `B2053`–`B2057` use more?

- **Exact combinatorial theorem (verified exhaustively for $n = 1..8$ in `[2.2]`–`[2.4]`):**
  Rewriting any word $w P$ ($w \in \{L, R\}^n$) from right to left using $L P = F$, $R P = P L$, $R = P F$ writes every $w P$ uniquely as either a positive word $u \in \{L, F\}^n$ with an odd number of $F$'s ($p = 0$, exactly $2^{n-1}$ words) or $P u'$ with $u' \in \{L, F\}^n$ having an even number of $F$'s ($p = 1$, exactly $2^{n-1}$ words). Conjugation by $P$ (swapping $L \leftrightarrow R$) **always** maps $p = 1 \leftrightarrow p = 0$, and:
  $$\operatorname{traces}(\{L, R\}^n P) = 2 \times \operatorname{traces}(\{L, F\}^n_{\text{odd}}) \quad \text{for all } n = 1..8.$$
- **Arc-by-arc check:**
  - **`B2053`, `B2056` (§2–4), `B2057`:** Only use conjugacy classes of odd-swap hyperbolic runs — **all** are realized by positive words in `{L, F}` (no bare $P$ and no `GM5b` inverse $L^{-1}$ needed).
  - **`B2054`:** Counts `{L, R}^n P` by positive-word size $n$, which doubles every `{L, F}^n_odd` class identically (so all ratios and decay rates are identical on `{L, F}^n_odd`; note that this is positive-word length, not `GM5b` inverse-word length).
  - **`B2055` and `B2056` §1:** Explicitly use $P = L^{-1} F$ as a group element in $\mathrm{GL}(2, \mathbb{Z})$ (a mirror side of the triangle $\mathbb{H}^2/\mathrm{GL}(2,\mathbb{Z})$ in `B2055`; the mod-5 intertwiner $\rho(P/2)$ in `B2056` §1). That uses the tick-as-act branch of `GM5c` + `GM5b`, and **nothing more**.
