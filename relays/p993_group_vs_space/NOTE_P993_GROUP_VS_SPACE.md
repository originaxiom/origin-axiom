# `P-993` Exploratory Note (Unprompted, `M210`): Does a History Have to Be a Space at All?

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `5d7f581c1` (`M210`, `row 2654`, `P-993`)  
**Mode:** Unprompted pure-math listening follow-up to `M210` (*"It is no card. If it does not leave you alone, follow it."*). Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Core Finding (The Exact Boundary Between Discrete Group, Homogeneous Space, and Dynamical 7D Spacetime)

Testing across `11` cached presentations/histories (`LFLFLFFF` `cut0/1/2`, `LLFLLFLF` `cut0/1`, `LLFFLFFF` `cut0/1` + mirror `LLFFFLFF`, `LFLFFFF` `z0/z2`, `LFFFFF`) separates three levels that had been conflated:

1. **Level 1 — Bare Combinatorial Group Presentation (TOO LITTLE for dimensionless ratios like `R`):**
   - Purely from the discrete group $\Gamma_w$ and its Mostow-unique embedding $\rho_w: \Gamma_w \hookrightarrow \mathrm{SO}^+(3,1)$ (with **zero** 3D metric and **zero** PDEs), we ALREADY get:
     - The gauge-splitting sign $\chi \in H^1(\Gamma_w; \mathbb{Z}_2)$,
     - The `3 = 1 + 2` family spaces: $H^0(\Gamma_w; \mathbb{R}) \oplus H^1(\Gamma_w; \mathbb{R}^{3,1})$ (untwisted) and $H^1(\Gamma_w; \mathbb{R}_\chi) \oplus H^1(\Gamma_w; \mathbb{R}^{3,1} \otimes \mathbb{R}_\chi)$ (twisted),
     - The reversal involution $\tilde{\tau} \in \mathrm{Aut}(\Gamma_w)$ splitting both `2D` spaces into `$+$` and `$-$`,
     - The Selberg complex-length spectrum $\{\ell_\gamma + i\theta_\gamma, \chi(\gamma)\}$ (purely eigenvalues of $\rho_w(\gamma)$),
     - **And the exact leading Yukawa matrix $M_0$ IS the 100% metric-free group-cohomology cup product:**
       $$(M_0)_{ab} = \Big\langle\; [\alpha_a] \smile_\eta [\beta_b] \smile [\omega],\; [\Gamma_w] \;\Big\rangle \;\in\; \mathbb{R},$$
       because a harmonic Codazzi 2-tensor $h_{ij}$ represents the closed $\mathbb{R}^{3,1}$-valued 1-form $\tilde{\alpha} = h_{ij}\, dx^i \otimes e^j$ ($d_{\text{flat}}\tilde{\alpha} = 0 \iff$ symmetric + Codazzi; while the trace $g_{ij}\, dx^i \otimes e^j = d_{\text{flat}}(x)$ is an exact coboundary!). Verified directly in [`p993_cup_product_and_norms.py`](./p993_cup_product_and_norms.py): adding an $O(1)$ exact coboundary $\omega \mapsto \omega + df$ shifts $M_0$ only by quadrature noise (`1.9e-3 .. 1.3e-2` on `LFLFLFFF`).
   - **Why a bare generator presentation is NOT enough for `R`:** A single bilinear pairing $M_0: V_u \times V_t \to \mathbb{R}$ has zero numerical invariants without an inner product on $V_u, V_t$. Every combinatorial generator-level cocycle norm we tested (`Comb l^2`, `1/sinh^2`, `exp(-d)`) **breaks presentation-invariance by `3x–4.4x`** across distinct cut-outs of the exact same group (`LFLFLFFF` `cut0/1/2`: `0.471 -> 0.322 -> 0.107`; `LLFFLFFF` `cut0/1`: `0.109 -> 0.348`).

2. **Level 2 — Unitary Representation Theory on $L^2(\Gamma_w \backslash \mathrm{SO}^+(3,1))$ (EXACTLY ENOUGH — NO 7D EINSTEIN SPACETIME NEEDED!):**
   - By **Matsushima–Murakami (1963)**, $H^1(\Gamma_w; \mathbb{R}^{3,1})$ inherits a **unique, presentation-invariant, strictly positive-definite inner product** from the canonical Haar measure on the homogeneous quotient $\Gamma_w \backslash \mathrm{SO}^+(3,1)$ (equivalently on the dimensionless symmetric space $\mathbb{H}^3 = \mathrm{SO}^+(3,1)/\mathrm{SO}(3)$).
   - Across all 3 presentations of `LFLFLFFF` (`01`), both presentations of `LLFLLFLF`, and both presentations + chiral mirror of `LLFFLFFF / LLFFFLFF`, the Haar $L^2$ ratio `R` is presentation- and mirror-invariant (`0.496 / 0.512 / 0.502`; `0.759 / 0.726`; `0.373 / 0.379 / 0.359`).
   - **Crucial consequence for the `B2134` wall:** At Level 2, $\Gamma_w \backslash \mathrm{SO}^+(3,1)$ is an **internal Hilbert space / spectral triple** (like Connes' finite $F$ in $M^4 \times F$), **NOT** three extra gravitating spatial dimensions! There is **NO** dynamical 7D metric $g_{MN}(x^\mu, y)$, **NO** radion $L(x^\mu)$, **NO** 7D Einstein equation $G_{MN} = \kappa_7^2 T_{MN}$, and **NO** `B2134` wall — every dimensionless invariant (`Vol = 10.4547`, `R = 0.504`, `ell_0 = 0.7050`, `theta_0 = 105.8°`) is purely dimensionless!

3. **Level 3 — Dynamical 7D Spacetime $\mathbb{R}^{1,3} \times M_w$ (WHERE THE WALL LIVES — AND WHAT WE LOSE BY DROPPING IT):**
   - Dropping Level 3 (7D spacetime) down to Level 2 (4D spacetime $\times$ internal $\Gamma_w \backslash \mathrm{SO}^+(3,1)$ spectral datum) kills `B2134` and 7D non-renormalizable gravity at a stroke, **but we must be completely honest about the real price**:
     1. **You lose `B2083`** (4D chirality forced by an odd-dimensional 7D spinor folded by $T$): 4D chirality must be supplied by a $\mathbb{Z}_2$-grading $\gamma_F$ on the 4D spinor / spectral triple (just as in the Standard Model or Connes' NCG).
     2. **You still owe `P-993` #1 and #3:** why the internal operator $D_{\Gamma_w}$ sits at a high energy scale $\Lambda$ (making the heavy $\chi$-twisted $X, Y$ states heavy), and why $\mathrm{SO}^+(3,1)$ acts internally on the positive-definite Hilbert space $L^2(\Gamma_w \backslash \mathbb{H}^3)$ without breaking 4D Lorentz invariance.

---

## Raw Table (`p993_cup_product_and_norms.py` -> [`p993_probe_run.txt`](./p993_probe_run.txt))

| History / Cut-out | Faces | Vol | Cobound. err ($\omega + df$) | **`R` (Haar $L^2$)** | `R` (Comb $\ell^2$) | `R` ($1/\sinh^2 d$) | `R` ($e^{-d}$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `LFLFLFFF_cut0:z0` | `66` | `10.45` | `7.36e-03` | **`0.4962`** | `0.4706` | `0.5769` | `0.5149` |
| `LFLFLFFF_cut1:z0` | `68` | `10.45` | `1.31e-02` | **`0.5122`** | `0.3220` | `0.3756` | `0.3361` |
| `LFLFLFFF_cut2:z0` | `82` | `10.45` | `1.87e-03` | **`0.5020`** | `0.1072` | `0.1297` | `0.1139` |
| `LLFLLFLF_cut0:z0` | `56` | `7.52` | `6.42e-02` | **`0.7592`** | `0.1939` | `0.2524` | `0.2217` |
| `LLFLLFLF_cut1:z0` | `56` | `7.52` | `4.75e-02` | **`0.7258`** | `0.3529` | `0.3232` | `0.3415` |
| `LLFFLFFF_cut0:z0` | `66` | `7.96` | `1.84e-02` | **`0.3726`** | `0.1087` | `0.1196` | `0.1166` |
| `LLFFLFFF_cut1:z0` | `60` | `7.96` | `6.48e-03` | **`0.3788`** | `0.3475` | `0.5579` | `0.4055` |
| `LLFFFLFF:z0` (mirror) | `58` | `7.96` | `2.57e-02` | **`0.3591`** | `0.3703` | `0.3050` | `0.3740` |
| `LFLFFFF:z0` | `72` | `8.26` | `5.31e-03` | **`0.2667`** | `0.3033` | `0.3372` | `0.3336` |
| `LFLFFFF:z2` | `72` | `8.26` | `1.02e-02` | **`0.5851`** | `0.2805` | `0.3094` | `0.2995` |
| `LFFFFF:z0` | `54` | `6.09` | `2.34e-03` | **`0.4390`** | `0.7372` | `0.6515` | `0.6734` |

0 of 19.
