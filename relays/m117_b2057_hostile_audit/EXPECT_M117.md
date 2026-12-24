# EXPECT_M117 — Pre-Registered Hostile Referee Expectations for `B2057` and the `P = L^-1 F` Premise

**Seat:** `agy-002` (`agy-002/verify`, strictly `0 of 19`, `ZERO_NON_RELAY_DIFFS`)  
**Card:** `M117` (`origin/main` @ `9eab2b95f`; `P-896` untouched)  
**Blindness Declaration:** Written and committed **before** opening `B2057` or checking `GENESIS.md` on `9eab2b95f`.

---

## 1. Pre-Registered Attack Plan on `B2057` (Leading Cusp Energy Moving $\phi$ from `1/4` to `1/5`)

We will attack all three assumptions flagged in `M117`:
1. **Leading coefficient of an unbounded energy deciding $\phi$ when the finite part is uncomputed:**
   - Check the exact nature of the divergence in `B2057` (is it an **IR/cusp-height volume divergence** $\int^{y_{\max}} dy\, \varepsilon(\phi) \propto y_{\max}^p \, c(\phi)$ as $y_{\max} \to \infty$, OR a **UV cutoff divergence** $\Lambda^p$?).
   - If it is a cusp-height divergence ($y_{\max} \to \infty$): minimizing the leading coefficient $c(\phi)$ dominates any $O(1)$ core finite part **only** in the strict limit $y_{\max} \to \infty$ (and only if the cusp is held rigid without back-reaction or cusp-end boundary fields/counterterms); at any finite physical cutoff $y_{\max}$, the uncomputed $O(1)$ finite part from the compact core can shift the minimum away from `1/5` (and if `1/5` is a smooth interior minimum of $c(\phi)$ vs a cusp/kink minimum, check how sensitive $\phi_{\min}$ is to an $O(1)$ finite perturbation!).
2. **Trace `3` on a 7D vector under orientation-reversing elements with this gauge fixing:**
   - Independently compute $\operatorname{tr}(T)$ on a 7D gauge boson $A_M$ ($M = 0..6$) plus Faddeev–Popov ghosts $(c, \bar c)$ under a single-axis reflection $T$ ($y \mapsto -y$):
     - $A_\mu$ ($\mu = 0..3$): $+4$; tangential internal $(A_x, A_t)$: $+2$; reflected internal $A_y$: $-1$; two scalar ghosts $(c, \bar c)$: $-2$ $\implies 4 + 2 - 1 - 2 = \mathbf{3}$.
   - **Hostile checks:** (a) Does this require **Feynman gauge ($\xi = 1$)** so that all 7 vector components and both ghosts share the exact same scalar-type Laplacian $\Delta$, or does it hold for general $\xi$? (b) On a curved hyperbolic cusp $ds^2 = (dx^2 + dy^2 + dt^2)/t^2$, the vector Hodge–de Rham Laplacian has a **Ricci curvature term** $R_{MN} = -2 g_{MN}$ on internal components $M, N \in \{x, y, t\}$ (absent on flat 4D $A_\mu$ and on ghosts!), which splits the spectrum of $A_i$ from $A_\mu$ and ghosts — check whether `B2057` treats the cusp as flat (leading $y_{\max}$ scaling) or accounts for the $-2$ Ricci shift! (c) Check whether the **bundle/adjoint sign** under $T$ on $A_M$ matches the ghosts!
3. **A field with a gapless neutral companion ($\nu$ on the wall) having such an energy at all:**
   - Because $6Y(\nu) = 0$, the $\nu$ channel is **independent of $\phi$** — so its IR/gapless cusp divergence is a $\phi$-independent constant (it cancels out of $\partial_\phi V_{\text{eff}}(\phi)$ at 1-loop!), **provided** no interaction or cusp boundary condition couples $\nu$ to $\phi$; however, the total vacuum energy $V_{\text{eff}}(\phi)$ itself is ill-defined / IR-divergent at $\nu$ unless one explicitly takes only the **$\phi$-dependent difference** $V_{\text{eff}}(\phi) - V_{\text{eff}}(\phi_0)$.

---

## 2. Pre-Registered Attack Plan on the `P = L^-1 F` Premise (`B2053`–`B2057`)
- Inspect `GENESIS.md` on `9eab2b95f` to verify:
  1. Whether `GENESIS` v1.65 actually defines the tick $F = L P$ with $\det(F) = -1$ (orientation-reversing) and whether `GM5b` (undoing) is adopted while `GM5c` (swap) was open.
  2. Whether `P = L^-1 F` is mathematically equivalent to allowing $P$ as a generator of the **group** $\langle L, F \rangle = \langle L, P \rangle$, AND whether anything in `B2053`–`B2057` uses **more** than group membership (e.g., `B2054`'s word-size counting `w P`, `B2055`'s reflection triangle $T = \mathbb{H}^2/\mathrm{GL}(2,\mathbb{Z})$, or `B2056`–`B2057`'s action of $P$ on $\mathbb{C}^5$ / $\mathrm{Spin}$).
