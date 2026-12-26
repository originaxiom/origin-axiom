# Pre-Registered Expectations (Strictly Unread): Card M174 (`P-964` — "Do the Three Lengths Come to Rest?")

**Seat:** `agy-002` (`agy-002/verify`)  
**Date:** 2026-12-26  
**Baseline:** `origin/main @ 75530d053`  
**Target (UNREAD at commit time):** `relays/sm3_bank/M67/REPORT.md` on `sm3/banking` @ `299fb39c6`  
**Data Policy:** Strictly **0 of 19** (letters and pure numbers only; zero empirical Standard Model data anywhere).

These expectations are written and committed **before** fetching or reading `sm3/banking` @ `299fb39c6`.

---

## Pre-Registered Expectations for Q1–Q5 (From First Principles)

### Q1. Re-deriving the 1-loop Casimir cost from the list alone & auditing "768 states of matter and 120 of force"
- **1-loop Casimir potential on a flat 3-manifold $K_3$ with lengths $(L_1, L_2, L_3)$ in $D = 7$ dimensions ($\mathbb{R}^{3,1} \times K_3$):**
  For each real on-shell massless degree of freedom with boundary twist vector $\alpha = (\alpha_1, \alpha_2, \alpha_3)$ on a flat rectangular torus $T^3$ (or orbifold quotient $T^3/\Gamma$ via image sum / trace over group elements $g \in \Gamma$), the zeta-regularized 4D effective potential density scales homogeneously as $\mathcal{V}^{-4/3}$ (dimension $M^4$):
  $$V_4(L_1, L_2, L_3) = (-1)^{F+1}\, \frac{\Gamma(7/2)}{2\pi^{7/2}} (L_1 L_2 L_3) \sum_{n \in \mathbb{Z}^3 \setminus \{0\}} \frac{\cos(2\pi n \cdot \alpha)}{\big(n_1^2 L_1^2 + n_2^2 L_2^2 + n_3^2 L_3^2\big)^{7/2}},$$
  with $(-1)^{F+1} = -1$ for periodic bosons and $+1$ for periodic fermions (and orbifold twists weighted by $\frac{1}{|\Gamma|} \sum_{g \in \Gamma} \operatorname{tr}_R(g)$ in the trace over the KK tower).
- **Expected count check on `120` of force and `768` of matter:**
  - **Force (`120`):** A 7D massless vector field in the adjoint of $\mathrm{SU}(5)$ ($\dim = 24$) has $D - 2 = 5$ physical polarizations: $5 \times 24 = \mathbf{120}$ real bosonic on-shell states. This matches the gauge sector alone, **omitting** both the scalars of `B2101` (`65` complex = `130` real) and any 7D metric/graviton modes (`14` real).
  - **Matter (`768`):** We will check directly from the list of the argument (`B2091`, `B2098`, `B2101`: $\Omega^\bullet(M_3) \otimes \Lambda^\bullet(\mathbb{C}^5)$ with 4D spinors and reality condition) whether `768` properly counts the on-shell 7D bulk states (note: $32 \times 8 \times 3$ vs. $32 \times 8 \times 2 = 512$ vs. $16 \times 48$, and whether `sm3` double-counts 4D off-shell components, mirror states, or 3 families separately from the 8-form $\Omega^\bullet(M_3)$!).

### Q2. Is there no bottom at one volume? And no valley on the way?
- **Overall volume $\mathcal{V} = L_1 L_2 L_3$:** For purely massless fields with fixed twists, $V_4(\lambda L_1, \lambda L_2, \lambda L_3) = \lambda^{-4} V_4(L_1, L_2, L_3)$ is strictly homogeneous of degree $-4$, so the overall volume can NEVER have a stationary point (only runaway to $\mathcal{V} \to 0$ or $\mathcal{V} \to \infty$, unless $V_4 \equiv 0$).
- **Fixed volume $\mathcal{V} = 1$ (shape moduli $(L_1, L_2, L_3)$ with $L_1 L_2 L_3 = 1$):**
  - As any single length $L_i \to 0$ at fixed volume, $V_4 \sim c_i / L_i^7$, where $c_i \propto (N_F^{\text{per}, i} - N_B^{\text{per}, i}) - \frac{63}{64}(N_F^{\text{anti}, i} - N_B^{\text{anti}, i})$ (or the exact orbifold-trace-weighted coefficient).
  - A **global bottom** at fixed volume exists iff $c_i > 0$ for EVERY collapsing cycle $L_i \to 0$ (and every rational collapse direction $n \cdot L \to 0$). If $c_i < 0$ along even one direction (e.g., if antiperiodic/twisted fermions outweigh periodic ones, or bosons outweigh fermions), then $V_4 \to -\infty$ and there is **no global bottom**.
  - **Valley on the way (local minimum):** We will independently compute the full 2D landscape and Hessian eigenvalues at every stationary point (symmetric point $L_1 = L_2 = L_3$ AND asymmetric saddles/extrema across the entire fixed-volume surface, plus off-diagonal shear/angle moduli!) to check whether any local minimum (valley) exists even when the global infimum is $-\infty$.

### Q3. What would hold them? Is there a third thing already on the list and left out?
- **Expected missing ingredient(s) already on the record's list:**
  1. **The `65` scalars of `B2101`** ($\bar{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}} = 65$ complex $= \mathbf{130}$ real bosonic d.o.f., splitting under the $\mathbb{Z}_2$ sign into `32` twisted on one step and `33` untwisted on the volume!). Because twisted bosons contribute with **positive** Casimir wall ($+\frac{63}{64}\zeta(7)/L^7$ — the same stabilizing sign as periodic fermions!), leaving out the `65` scalars (`130` real bosonic states, larger than the `120` gauge states!) can completely flip the sign of $c_i$!
  2. **The 7D metric / graviton modes** (`14` real bosonic states, if the 3 lengths are dynamical geometry!) and/or **the remaining untwisted/twisted gauge split** (`12 + 12` under the $\mathbb{Z}_2$ sign `B2087`).
  We will recompute $V_4$ explicitly WITH the `65` scalars of `B2101` included (and with exact orbifold parities) to see whether they stabilize the three lengths without needing 13 copies of matter or removing mirrors!

### Q4. Does a VEV along the history, localized terms at the two points, or $\mathbb{Z}_2$-twisted waves hear a ratio?
1. **Constant bulk field value (VEV $v \neq 0$, bulk mass $m$):** **YES** — breaks homogeneity via Bessel-$K_{7/2}(m n L)$, hears both $m L_i$ (allowing volume stabilization via Ponton–Poppitz competition with massless fields) and the shape ratios $L_1 : L_2 : L_3$.
2. **Terms at the two special points:** Purely local constant tensions ($\Lambda_0 + \Lambda_\pi$) do **NOT** hear ratios (independent of $L_i$); brane-localized kinetic or mass terms **DO** hear ratios via modified KK quantization conditions ($\tan(M L_i) \propto M \delta_i$).
3. **Waves twisted by the $\mathbb{Z}_2$ sign (`B2087` Wilson line):** **YES** — flips the Casimir sign ($1 \to -63/64$) exclusively along cycles carrying non-trivial holonomy, breaking symmetry among $(L_1, L_2, L_3)$ and directly hearing their ratios (while remaining homogeneous $\propto \mathcal{V}^{-4/3}$ in overall volume).

### Q5. Hidden assumptions / inputs to audit
- Zeta/dimensional regularization dropping the 7D bulk cosmological constant $\Lambda_7 \mathcal{V}$ and brane tensions.
- Choice of flat manifold (rectangular $T^3$ vs. skewed torus with shear angles vs. orbifold $T^3/\mathbb{Z}_2$ vs. the actual non-flat hyperbolic 3-tick mapping torus $M_{LP}$).
- Omission of the `65` scalars (`B2101`), 7D graviton (`14` states), and spin-structure choice (`8` spin structures on $T^3$).
- 1-loop approximation in non-renormalizable 7D Yang–Mills (UV cutoff / 2-loop / strong-coupling breakdown when $g_7^2 / L^3 \gtrsim 1$).
