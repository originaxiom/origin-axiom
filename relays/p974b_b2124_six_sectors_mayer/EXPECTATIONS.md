# Pre-Registered Expectations — Proactive Follow-Up on `B2124` (`S311y`, `P-974`, `0 of 19`): All Six Sectors of $S_3 \times \mathbb{Z}/2\mathbb{Z}$ in One Mayer–Gauss Transfer Operator

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Motivation:** In `S311y` (`ce739d025`), `B2124` expanded from 2 sides to **4 scalar sides** (`(+,+)`, `(+,-)`, `(-,+)`, `(-,-)`) plus **Section 5's 3-family count** ($\mathbb{C}^3 = \mathbf{1} \oplus V_2$ under $\mathrm{PGL}_2(\mathbb{Z}) \twoheadrightarrow \mathrm{GL}_2(\mathbb{F}_2) \times \det \cong S_3 \times \mathbb{Z}/2\mathbb{Z}$), observing on the four scalar sides that *"chance and the opening go together, and they are on one side of four."*
- **Question tested:** Put **all six** irreducible representations of $S_3 \times \mathbb{Z}/2\mathbb{Z}$ — the 4 scalar characters `(+,+)`, `(+,-)`, `(-,+)`, `(-,-)` and the 2 two-dimensional family representations `(V_2, +)`, `(V_2, -)` — into exact Mayer–Gauss transfer operators ($\mathcal{L}_s$, $\widetilde{\mathcal{L}}_s$, and the $2\times 2$ matrix-valued $\mathcal{L}_{s, V_2}$), and test:
  1. Do **all four** scalar sides AND **both** 2D family sectors come out to 8+ digits from exact Chebyshev–Hurwitz Mayer determinants?
  2. **Does *"chance and the opening go together"* STILL hold on the 3-family sector `(V_2, +)`, OR do chance ($s = 1$) and the opening (Riemann half-zeros at $\operatorname{Re} s = 1/4$) SEPARATE there?**
  3. On `(-,+)` and `(-,-)` (and `(V_2, +)`, `(V_2, -)`), what are the exact spectral gaps at $s = 1$, exact lowest tones, and did `B2124`'s Section 1 / Section 5 table miss any tone?
- **Pre-registration rule:** Committed and pushed **before** writing or running any code. Strictly **0 of 19** (zero measured numbers; zero banned vocabulary).

---

## Pre-Registered Predictions (`E1`–`E4`, Before Code)

### `E1` — Exact Four Scalar Sides via $\mathcal{L}_s$ and Alternating $\widetilde{\mathcal{L}}_s$
- Since each continued-fraction step $M(k) = L^k P$ has $k$ adds and $1$ exchange, the sign $\chi_{\text{add}} = -1$ produces the exact **alternating** Mayer operator
  $$(\widetilde{\mathcal{L}}_s f)(x) = \sum_{k=1}^\infty (-1)^k (x + k)^{-2s} f\!\left(\frac{1}{x+k}\right),$$
  with `(-, +)` given by $\det(1 - \widetilde{\mathcal{L}}_s) = 0$ and `(-, -)` given by $\det(1 + \widetilde{\mathcal{L}}_s) = 0$.
- **Prediction (`E1`):**
  1. At $s = 1$, $\widetilde{\mathcal{L}}_1$ has spectral radius strictly $< 1$ (no $+1$ and no $-1$ eigenvalue), so **neither** `(-, +)` nor `(-, -)` has a chance solution at $s = 1$.
  2. Because the alternating Dirichlet eta tail $\sum_{k\ge 1} (-1)^k (x+k)^{-2s}$ is entire (and $f(z+1) = -f(z)$ forbids a constant cusp Fourier mode), **neither** `(-, +)` nor `(-, -)` hears the opening (zero Riemann half-zeros at $s = \frac{1}{4} + i\gamma_n/2$).
  3. On $\operatorname{Re} s = \frac{1}{2}$ ($r \in [0.5, 12]$), $\det(1 - \widetilde{\mathcal{L}}_s) = 0$ reproduces `B2124`'s `(-, +)` tones (`3.7033, 6.62..., 8.52..., 9.94...`) and $\det(1 + \widetilde{\mathcal{L}}_s) = 0$ reproduces `B2124`'s `(-, -)` tones (`5.8794, 8.04..., 9.86..., 11.49...`) to `> 6` decimal places.

### `E2` — Exact Matrix-Valued Mayer Operator $\mathcal{L}_{s, V_2}$ for the Two 2D Family Sectors `(V_2, +)` and `(V_2, -)`
- In the 2D standard representation $V_2$ of $S_3 = \mathrm{GL}_2(\mathbb{F}_2)$, $L^2 = I$, so $M(k) = L^k P$ equals $P$ for even $k$ and $L P$ for odd $k$, giving the exact $2\times 2$ matrix-valued Mayer operator:
  $$(\mathcal{L}_{s, V_2} f)(x) = \sum_{k\text{ even}} (x+k)^{-2s}\, P\, f\!\left(\frac{1}{x+k}\right) + \sum_{k\text{ odd}} (x+k)^{-2s}\, (L P)\, f\!\left(\frac{1}{x+k}\right),$$
  with `(V_2, +)` given by $\det(1 - \mathcal{L}_{s, V_2}) = 0$ and `(V_2, -)` given by $\det(1 + \mathcal{L}_{s, V_2}) = 0$.
- **Prediction (`E2`):**
  1. On $\operatorname{Re} s = \frac{1}{2}$ ($r \in [0.5, 12]$), $\det(1 + \mathcal{L}_{s, V_2}) = 0$ (`(V_2, -)`, minus on exchange) reproduces `B2124` Section 5's `5.4173, 7.2209, 8.2737` (plus higher tones), and $\det(1 - \mathcal{L}_{s, V_2}) = 0$ (`(V_2, +)`, plus on exchange) reproduces `8.9229` (plus higher tones).
  2. **CRITICAL TEST — Separation of Chance and Opening on `(V_2, +)`!**
     - Because $V_2$ contains **no** trivial representation, the constant wave $\lambda_0 = 0$ is **ABSENT** from `(V_2, +)` — so at $s = 1$, **$\det(1 - \mathcal{L}_{1, V_2}) \neq 0$** (**NO chance solution at $s = 1$**)!
     - **HOWEVER**, because the cusp generator $T = L$ is a transposition in $S_3$ (eigenvalues $+1, -1$ on $V_2$, so it HAS a 1D $+1$-eigenspace!), and because the mirror $J$ fixes all 3 cusps of $\Gamma(2)$, the `(V_2, +)` sector **DOES CARRY A NONZERO EISENSTEIN SERIES**!
     - **Sharp prediction (`E2b`):** On **`(V_2, +)`**, **`s = 1` (chance) is ABSENT**, **YET the opening IS HEARD** — specifically, $\det(1 - \mathcal{L}_{s, V_2})$ vanishes at the **exact Riemann half-zeros** $s = \frac{1}{4} + i\gamma_n/2$ (`7.0674, 10.5110, 12.5054, ...`) **AND** has a $2$-adic congruence pole/zero structure (from the $\Gamma(2)$ scattering factor $(1 - 2^{1-2s})/(1 - 2^{2s})$) — whereas on **`(V_2, -)`**, both chance AND the opening are **ABSENT**!
     - **Explicit falsification condition:** If $|\det(1 - \mathcal{L}_{s, V_2})|$ is bounded away from $0$ at $s = \frac{1}{4} + i\gamma_n/2$ (no Riemann zeros on `(V_2, +)`), then our separation prediction `E2b` is **REFUTED** and we will report it honestly.

### `E3` — Exact $2$-Adic / Congruence Factor on $\Gamma(2)$ (Bonus Check on $\operatorname{Re} s = 1/2$!)
- On the 3-cusp cover $\Gamma(2) \backslash \mathbb{H}^2$, the $V_2$ scattering determinant contains the Dirichlet factor $(2^{2s} - 2) / (2^{2s} - 1)$ (or $(1 - 2^{1-2s}) / (1 - 2^{2s})$), whose zeros on the critical line $\operatorname{Re} s = \frac{1}{2}$ sit at $2^{2s - 1} = 1$, i.e. $2 i r \ln 2 = 2\pi i k \implies r_k = \frac{\pi k}{\ln 2} = 4.53236, 9.06472, 13.59708, \dots$!
- **Prediction (`E3`):** We will explicitly check whether $\det(1 - \mathcal{L}_{s, V_2})$ on $\operatorname{Re} s = \frac{1}{2}$ has extra zeros or poles at $r_k = \pi k / \ln 2$ (`4.5324, 9.0647, ...`), cleanly distinguishing genuine Maass cusp forms from the $2$-adic congruence Eisenstein scattering factor!

### `E4` — Complete 6-Sector Classification Table
- We will produce the exact 6-row table (`(+,+)`, `(+,-)`, `(-,+)`, `(-,-)`, `(V_2,+)`, `(V_2,-)`) listing dimension, $s = 1$ top eigenvalue / gap from $\pm 1$, chance present (yes/no via numerical $|\det|$), opening / Riemann half-zeros present (yes/no via numerical $|\det|$ at $\operatorname{Re} s = 1/4$), and all Maass cusp tones up to $r = 12$ (and $20$ for the 4 scalar sides).
