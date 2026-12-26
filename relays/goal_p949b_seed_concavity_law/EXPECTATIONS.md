# Pre-Registered Expectations — P-949b: Full 40-Seed Teichmüller Concavity & Morse Landscape Law (0 of 19)

- **Status:** Proactive pure-mathematical campaign (`P-949b`, follow-up to `P-949` at `c757293cb`, strictly data-free, **0 of 19**, zero physics vocabulary).
- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`.
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `P-949b`.

## The Question

In `P-949`, the full 8-basis $\mathrm{GL}_2(\mathbb{Z})$-invariant higher-seed Teichmüller sum
$$\Phi_u^{\text{full}}(x, y, z) \;=\; \sum_{\gamma \in \mathcal{O}_{\mathrm{GL}_2}(u)} \frac{2}{1 + e^{\ell(\gamma)}}$$
was shown to be constant (`1`) for the simple seed `a`, a **strict local maximum** at the hexagonal punctured torus $(3, 3, 3)$ for `aabb, aaabb, aaabbb`, and a **strict local minimum** at $(3, 3, 3)$ for the first chiral pair `{aababb, aabbab}` (which remain identically equal everywhere on Teichmüller space).

**Across the COMPLETE family of all `40` canonical oriented seeds up to length `8`:**
1. What is the exact 2D Hessian of $\Phi_u^{\text{full}}$ at the $\mathbb{Z}/6$-symmetric **hexagonal punctured torus** $(3, 3, 3)$ ($\tau = e^{i\pi/3}$) and at the $\mathbb{Z}/4$-symmetric **square punctured torus** $(2\sqrt{2}, 2\sqrt{2}, 4)$ ($\tau = i$)?
2. Which pure-mathematical invariant of a seed $u$ separates **peak seeds** ($\lambda_{\text{hex}} < 0$) from **valley seeds** ($\lambda_{\text{hex}} > 0$) at $(3, 3, 3)$?
   - **H1 (Chirality):** Valley $\iff$ chiral (`u != u^rev`).
   - **H2 (Word alternation / block count $2m$):** Peak $\iff$ 2-block words $a^p b^q$ ($m = 1$), valley $\iff$ multi-block words ($m \ge 2$, including non-chiral 4-block seeds like `aabaabb`, `aabbabb`, `aababbab`!).
   - **H3 (Self-intersection density / shortest-geodesic pinching):** Concavity governed by self-intersection count $i(u, u)$ or by whether $\min_{\gamma \in \mathcal{O}(u)} \ell(\gamma)$ decreases under pinching a single simple curve.
3. What is the exact **Morse index** of the square torus $(2\sqrt{2}, 2\sqrt{2}, 4)$ across all 40 seeds?

## Pre-Registered Expectations (Before Code)

- **E1 (Isotropic Hexagonal Hessian & Full 40-Seed Classification):**
  - By $\mathbb{Z}/3$ symmetry of $(3, 3, 3)$, every seed $u$ has $\nabla \Phi_u^{\text{full}}(3, 3, 3) = 0$ and an **isotropic** 2D Hessian in orthogonal shear coordinates ($\lambda_1 = \lambda_2 = \lambda_{\text{hex}}(u)$ to `< 1e-5` relative error!).
  - Across all 40 seeds up to length 8, only `a, b` have $\lambda_{\text{hex}} = 0$ (constant `1`); every higher seed ($L \ge 4$) has strictly non-zero $\lambda_{\text{hex}}(u)$ cleanly classifying it as a peak ($\lambda_{\text{hex}} < 0$) or valley ($\lambda_{\text{hex}} > 0$).

- **E2 (Decisive Test of H1 vs H2 vs H3):**
  - **Prediction:** We predict **H2 (block count / alternation) or H3 (pinching / self-intersection density), NOT pure H1 (chirality)**, controls the peak-vs-valley sign — specifically, we predict that non-chiral 4-block seeds like `aabaabb` ($i = 2$) and `aababbab` ($i = 3$) will **also** be valleys ($\lambda_{\text{hex}} > 0$) or split cleanly from 2-block seeds $a^p b^q$ ($m = 1$), while chiral high-$i$ seeds like `aaaababb` ($i = 6$) will decisively test whether $m \ge 2$ alone suffices or whether a quantitative $i(u, u)$ / length threshold governs the flip! We commit to reporting the exact 40-seed table and the true exact rule without knob-tweaking.

- **E3 (Square Punctured Torus $(2\sqrt{2}, 2\sqrt{2}, 4)$ Morse Index):**
  - Because the moduli orbifold $\mathcal{M}_{1,1} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$ has $\mathbb{Z}/2$ reflection symmetry fixing the geodesic arc between $\tau = e^{i\pi/3}$ and $\tau = i$, the square torus $(2\sqrt{2}, 2\sqrt{2}, 4)$ is also a critical point ($\nabla \Phi = 0$), and we predict it is generically a **Morse index-1 saddle** ($\lambda_1^{\text{sq}} \lambda_2^{\text{sq}} < 0$) connecting the hexagonal extremum to the cusp!

- **E4 (Exact Invariance & Chiral Blindness Audit):**
  - Vieta-flip and $S_3$ permutation invariance hold to `< 1e-10`, and all `9` chiral pairs up to length `8` satisfy $\Phi_u^{\text{full}} \equiv \Phi_{u^{\text{rev}}}^{\text{full}}$ identically at both $(3, 3, 3)$ and $(2\sqrt{2}, 2\sqrt{2}, 4)$ (`< 1e-13`). Strictly `0 of 19`, zero physics vocabulary.
