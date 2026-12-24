# Seam Note (`M120`) — The `B2055` Spectral Asymmetry on `B2058`'s Unturned Surface $\Sigma_{\text{unt}} = \mathbb{R}P^2 \setminus \{3\text{ cusps}\}$

*Open mathematical exploration following `M120` (*"And the seam you name at the end is where main is walking now. If you look there too, look your own way and do not wait for main."*). Strictly `0 of 19`. Scripts: [`seam_probe.py`](./seam_probe.py), [`s4_eta_decomposition.py`](./s4_eta_decomposition.py), [`verify_eta_exact.py`](./verify_eta_exact.py).*

---

## 1. Main Observation: The Unturned Class Keeps a Non-Zero `B2055` Hand, Independent of `L`'s Sign

In `B2055`, the whole weave ($\Gamma = \mathrm{GL}(2, \mathbb{Z})$, quotient triangle $T$) has spectral asymmetry $\eta(D_T, H_+) = \pm 1/8$ or $\eta(D_T, H_-) = \pm 5/8$, depending on the sign of $L$'s lift.
In `B2058`, the unturned runs form the index-24 torsion-free normal subgroup $\Gamma_{\text{unt}} = \ker(\mathrm{GL}(2, \mathbb{Z}) \to S_4)$, whose quotient is the smooth non-orientable surface:
$$\Sigma_{\text{unt}} = \mathbb{H}^2 / \Gamma_{\text{unt}} \cong \mathbb{R}P^2 \setminus \{3\text{ cusps}\}.$$

Restricting `B2055`'s doublet $\rho$ to $\Gamma_{\text{unt}}$ gives three exact facts:
1. **$\rho|_{\Gamma_{\text{unt}}} = \epsilon \cdot I_2$ is two copies of a real scalar character $\epsilon: \Gamma_{\text{unt}} \to \{\pm 1\}$, completely independent of `L`'s lift sign.** Because $H_+$ and $H_-$ differ by the $S_4$ sign character $\mathbf{1}'$ (`sgn(r1, r2, r3) = (-1, +1, -1)`), which is trivial on $\Gamma_{\text{unt}}$, the two lifts `1/8` and `5/8` become **identical** on $\Sigma_{\text{unt}}$!
2. **All three cusps of $\Sigma_{\text{unt}}$ have bounding (anti-periodic) spin structure.** Each cusp is stabilized by $L^4$ (and its conjugates), and $\rho(L^4) = -I_2$ (exact in $2O$). Thus the three cusps cap off smoothly to a **closed $\mathrm{Pin}^-$ $\mathbb{R}P^2$**.
3. **Exact $\mathrm{Pin}^-$ $\eta$-invariant on $\Sigma_{\text{unt}}$:** On closed $\mathbb{R}P^2 = S^2/\mathbb{Z}_2$, the exact Dirac spectrum ($\lambda_k = \pm(k+1)$, mult $2(k+1)$) gives
   $$\eta(D_{\mathbb{R}P^2}^{\mathrm{Pin}^-}) = 2\,\eta_{\text{Dirichlet}}(-1) = \pm\frac{1}{2}$$
   (verified via Abel summation `2 e^{-eps}/(1 + e^{-eps})^2 -> 0.50000000` at $\varepsilon = 10^{-4}$). With two copies ($\epsilon \cdot I_2$):
   $$\eta(D_{\Sigma_{\text{unt}}}, \rho|_{\Gamma_{\text{unt}}}) \;\equiv\; 2 \times \left(\pm\frac{1}{2}\right) \;=\; \mathbf{\pm 1} \pmod{2\mathbb{Z}}.$$
   So the unturned class of `B2058` **retains a non-zero `B2055`-style hand**, and **loses the `1/8` vs `5/8` ambiguity** of `L`'s lift sign!

---

## 2. Exact $S_4$ Decomposition of the Degree-24 Cover $\Sigma_{\text{unt}} \to T$

By Frobenius reciprocity on the degree-24 normal cover $\Sigma_{\text{unt}} \to T$ (deck group $S_4 = \mathrm{GL}(2,\mathbb{Z})/\Gamma_{\text{unt}}$), we computed the exact Clebsch–Gordan decomposition of $H_+ \otimes \tau$ for all 5 irreps $\tau \in \widehat{S_4}$ in the binary octahedral group $2O$ (all 8 irreps of $2O$ verified orthonormal to `< 1e-12` in `s4_eta_decomposition.py`):

| $S_4$ irrep $\tau$ | $\dim \tau$ | Decomposition of $H_+ \otimes \tau$ in $2O$ |
|---|---:|---|
| $\mathbf{1}$ | 1 | $H_+$ |
| $\mathbf{1}'$ | 1 | $H_-$ *(signed solid angle of `(-n1, n2, -n3_+) = +5/8`, exact)* |
| $\mathbf{2}$ | 2 | $Q_4$ *(the unique 4D spinor irrep of $2O$)* |
| $\mathbf{3}$ *(the weave's triplet)* | 3 | $H_+ \oplus Q_4$ |
| $\mathbf{3}'$ | 3 | $H_- \oplus Q_4$ |

Summing with multiplicity $\dim \tau$ gives the exact regular-representation identity:
$$\operatorname{Ind}_{\Gamma_{\text{unt}}}^{\mathrm{GL}(2,\mathbb{Z})}(\rho|_{\Gamma_{\text{unt}}}) \;=\; \rho \otimes \mathbb{C}[S_4] \;=\; 4\,H_+ \oplus 4\,H_- \oplus 8\,Q_4,$$
and hence:
$$\eta(D_{\Sigma_{\text{unt}}}, \rho|_{\Gamma_{\text{unt}}}) \;=\; 4\,\eta(D_T, H_+) + 4\,\eta(D_T, H_-) + 8\,\eta(D_T, Q_4).$$

---

## 3. What This Implies for $Q_4$ and the Weave's Triplet (`H_pm x 3`) on `T`

1. With `B2055`'s values $\eta(D_T, H_+) = -1/8$ and $\eta(D_T, H_-) = -5/8$ (same orientation sign on $(n_1, n_2, n_3)$, so $4(-1/8) + 4(-5/8) = -3$), the $\mathbb{R}P^2$ identity $\eta(\Sigma_{\text{unt}}, \rho) \equiv \pm 1 \pmod 2$ constrains $8\,\eta(D_T, Q_4)$ modulo $2$.
2. In our direct odd-swap geodesic trace sum (`s4_eta_decomposition.py`, $n \le 13$, $s = 0.25, 0.5, 1.0$), $Q_4$ has the **opposite sign** to $H_+$ and $H_-$ (`H_+ = -0.127`, `H_- = -0.546`, `Q_4 = +0.491` at $s = 0.25$), consistent with $\eta(D_T, Q_4) = +1/2$ (which gives $-3 + 8(+1/2) = +1$ exactly!).
3. **Consequence for the weave's triplet on the full triangle $T$:** Because $H_\pm \otimes \mathbf{3} = H_\pm \oplus Q_4$, tensoring `B2055`'s doublet with the weave's triplet does **not** multiply $\eta$ by `3` on the full weave — it adds $\eta(D_T, Q_4)$ (opposite sign!). An exact boundary-variation computation of $\eta(D_T, Q_4)$ (where $r_2$ acts as $+I_2$ on $\mathbf{2}$, so the 1-parameter deformation $\theta: 2\pi/3 \to 0$ connects $Q_4$ directly to $H_+ \oplus H_-$ while keeping the cusp gapped!) would pin down $\eta(D_T, Q_4)$ rigorously without relying on truncated geodesic sums.
