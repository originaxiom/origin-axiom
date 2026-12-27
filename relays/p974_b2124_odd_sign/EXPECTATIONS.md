# Pre-Registered Expectations — `P-974` (`B2124`: Plus or Minus on Odd Closed Histories, `0 of 19`)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Target:** `P-974` / `B2124` (*"if every closed history happens, do the odd ones count with a plus or with a minus?"*; strictly data-free, **0 of 19**; zero banned vocabulary).
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `P-974`.

---

## Pre-Registered Analysis & Predictions (`E1`–`E5`, Before Code)

### `E1` — Algebraic & Spectral Identity of the Two Signs ($\sigma = +1$ vs. $\sigma = -1$)
- On the modular surface $\mathcal{M} = \mathbb{H}^2 / \mathrm{PSL}_2(\mathbb{Z})$, the involution $J: z \mapsto -\bar z$ ($l \leftrightarrow r$, $\det = -1$) extends $\mathrm{PSL}_2(\mathbb{Z})$ to $\mathrm{PGL}_2(\mathbb{Z})$ and folds $\mathcal{M}$ onto the half-modular orbifold triangle $\mathcal{D}_+ = \mathbb{H}^2 / \mathrm{PGL}_2(\mathbb{Z})$.
- **Both** $\chi_+(w) \equiv +1$ and $\chi_-(w) = \det(w) \in \{+1, -1\}$ are exact multiplicative 1D characters of $\mathrm{PGL}_2(\mathbb{Z}) / \mathrm{PSL}_2(\mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$, and they are **literally the two inequivalent $\pm X$ mirror lifts** (cf. our `M87`/`M88` classification) of the trivial 1D bundle across $J$:
  - **$\sigma = +1$ (odd histories with PLUS):** trivial line bundle on $\mathcal{D}_+$ $\iff$ **Neumann** (reflecting) boundary condition on the mirror walls $\operatorname{Re} z = 0, \frac{1}{2}, |z| = 1$ $\iff$ $J$-even waves ($J f = +f$) $\iff$ zeros of $\det(1 - \mathcal{L}_s) = 0$.
  - **$\sigma = -1$ (odd histories with MINUS):** orientation/determinant line bundle $\det$ on $\mathcal{D}_+$ $\iff$ **Dirichlet** (sign-flipping/absorbing) boundary condition on the mirror walls $\iff$ $J$-odd waves ($J f = -f$) $\iff$ zeros of $\det(1 + \mathcal{L}_s) = 0$.
- **Prediction (`E1`):** **Neither pure multiplicativity, nor self-adjointness, nor positivity of the heat kernel $K_\pm(t; z, w) > 0$ on $\operatorname{int}(\mathcal{D}_+)$ rules out either sign.** Both define valid, consistent spectral problems on $\mathcal{D}_+$.

### `E2` — What DOES Separate Them: Exact Mayer Transfer-Operator Spectrum at $s = 1$ and $s = \frac{1}{2} + i r$
- **Prediction (`E2`):** Discretizing Mayer's operator $(\mathcal{L}_s f)(x) = \sum_{k=1}^\infty (x + k)^{-2s} f(\frac{1}{x+k})$ via exact Hurwitz-zeta tail (`N = 36` Chebyshev/Taylor basis) will confirm to `> 10` digits:
  1. **At $s = 1$ (the `B2123` chance rule):** $\mathcal{L}_1$ has simple dominant eigenvalue $\lambda_1 = +1.0000000000$ (Gauss density $1/(1+x)$) and second eigenvalue $\lambda_2 = -0.3036630029$ (Wirsing constant), so $\det(1 - \mathcal{L}_1) = 0$ while $\det(1 + \mathcal{L}_1) \neq 0$ (strictly bounded away from $0$, spectral gap $0.696337$ from $-1$). **Thus the `B2123` chance law at $s = 1$ (and probability conservation $\int K_+ = 1$, constant wave $\lambda_0 = 0$) exists ONLY on the PLUS side ($\sigma = +1$), NEVER on the MINUS side ($\sigma = -1$)!**
  2. **On $s = \frac{1}{2} + i r$ ($r \in [0, 20]$):**
     - $|\det(1 - \mathcal{L}_s)|$ ($\sigma = +1$) vanishes at all 3 $J$-even Maass tones (`13.77975, 17.73856, 19.42348`) **and** at the Riemann half-zeros (`7.06736, 10.51102, 12.50543, 15.21244, 16.46753, 18.79429`).
     - $|\det(1 + \mathcal{L}_s)|$ ($\sigma = -1$) vanishes **only** at the 7 $J$-odd Maass tones (`9.53370, 12.17301, 14.35851, 16.13807, 16.64426, 18.18092, 19.48471`), with **zero** Riemann zeros (cusp opening completely silent) and a strictly positive lowest eigenvalue $\lambda_1^- = \frac{1}{4} + 9.5337^2 \approx 91.141 > 0$.

### `E3` — Direct Verification on Closed Even & Odd Histories of $\mathrm{PGL}_2(\mathbb{Z})$
- **Prediction (`E3`):** Enumerating primitive even and odd continued-fraction cycles up to trace $T = 600$ directly (zero Mayer operator, pure closed-history sum with soft Gaussian test function) will independently reproduce the exact separation: odd-with-plus peaks at `13.78, 17.74, 19.42` + broad Riemann hills at `7.07, 10.51, 12.51`, and odd-with-minus peaks at `9.53, 12.17, 14.36, 16.14, 16.64, 18.18, 19.48` with zero Riemann hills.

### `E4` — Relation to the Argument's Hand (`B2124` Section 4.3: *"Whether it is the same yes or no is not shown"*)
- **Prediction (`E4`):** **NO — the $\sigma = \pm 1$ choice in `B2124` is NOT the same yes/no as `B2064`'s chiral hand!**
  - Both $\sigma = +1$ (scalar, $J = +1$) and $\sigma = -1$ (pseudoscalar, $J = -1$) are **real eigenstates of the mirror $J$**, so both have **mirror-symmetric** densities $|f(Jz)|^2 = |f(z)|^2$ (neither breaks left-right symmetry; they are opposite mirror *parities*, not chiral hands).
  - By contrast, a chiral hand (`B2064` / `M87` / `M88`) requires a complex/twisted representation on which the mirror conjugates $E \mapsto \bar E$ (mixing both parities), or on $\mathcal{M}$ keeping **both** parities together (even histories only, $Z_{\mathrm{PSL}_2(\mathbb{Z})} = \det(1 - \mathcal{L}_s)\det(1 + \mathcal{L}_s)$).

### `E5` — Crisp Verdict on `P-974`
- **If a single sum must carry BOTH the `B2123` chance rule ($s = 1$, $\lambda_0 = 0$, probability conservation) AND the tones, then the odd histories MUST count with a PLUS ($\sigma = +1$).**
- **If one demands a purely discrete, strictly gapped spectrum with no cusp escape (no opening, no $\lambda_0 = 0$ mode), then the odd histories MUST count with a MINUS ($\sigma = -1$).**
- **Neither sign is forced by consistency alone, and neither scalar sign reproduces the chiral hand of `B2064` (they are mirror parities $P = \pm 1$, i.e., the two $\pm X$ mirror lifts of the trivial 1D bundle on $\mathcal{M}/\langle J\rangle$).**
