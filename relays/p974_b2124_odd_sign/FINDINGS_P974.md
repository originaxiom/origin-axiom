# `P-974` (`B2124`, `0 of 19`) — Do the Odd Closed Histories Count with a Plus or with a Minus?

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations (untouched):** [EXPECTATIONS.md](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/p974_b2124_odd_sign/EXPECTATIONS.md) (commit `d2562fcfa`, committed and pushed before writing or running any code)
- **Independent zero-trust script & outputs:**
  - [p974_odd_sign_audit.py](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/p974_b2124_odd_sign/p974_odd_sign_audit.py)
  - [results_p974.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/p974_b2124_odd_sign/results_p974.json) (`0` booleans, `0` non-finite entries)
  - `plate-data/1` attachments (both verified `seat_data_problems == []` against `origin/main:scripts/figures/plate.py`):
    1. [p974_mayer_det_plus_vs_minus.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/p974_b2124_odd_sign/p974_mayer_det_plus_vs_minus.plate-data.json)
    2. [p974_closed_history_trace_plus_vs_minus.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/p974_b2124_odd_sign/p974_closed_history_trace_plus_vs_minus.plate-data.json)
- **Data status:** Strictly **0 of 19** (no measured numbers).

---

## Answer in Plain Terms

**Consistency alone forces neither sign — both $\sigma = +1$ and $\sigma = -1$ are exact multiplicative characters of $\mathrm{PGL}_2(\mathbb{Z})/\mathrm{PSL}_2(\mathbb{Z}) \cong \mathbb{Z}/2\mathbb{Z}$, exact positive-kernel self-adjoint Laplacians on the half-modular triangle $\mathcal{D}_+ = \mathbb{H}^2/\mathrm{PGL}_2(\mathbb{Z})$, and literally the two inequivalent $\pm X$ mirror lifts (trivial vs. orientation/$\det$ line bundle) of the trivial 1D bundle across the mirror $J: l \leftrightarrow r$.**

What **does** decide the sign is one sharp structural dichotomy:
1. **If one sum must carry BOTH `B2123`'s chance law ($s = 1$, Gauss density $\frac{1}{1+x}$, constant wave $\lambda_0 = 0$, conserved total chance) AND the tones, the odd histories MUST count with a PLUS ($\sigma = +1$).** On the minus side ($\sigma = -1$), $-1$ is strictly absent from the spectrum of $\mathcal{L}_1$ (distance `0.696337` away via Wirsing's constant $\lambda_2 = -0.303663003$), so no chance solution exists at $s = 1$.
2. **If one demands a purely discrete, strictly gapped spectrum with no cusp escape (opening completely silent, lowest eigenvalue $\lambda_1^- = 91.141 > 0$), the odd histories MUST count with a MINUS ($\sigma = -1$).**
3. **Relation to the argument's hand (`B2124` Section 4.3):** **It is NOT the same yes or no.** Both $\sigma = +1$ ($J f = +f$, Neumann) and $\sigma = -1$ ($J f = -f$, Dirichlet) are real $J$-eigenstates with mirror-symmetric densities $|f(J z)|^2 = |f(z)|^2$; they are opposite mirror **parities**, not a left/right chiral hand (which requires a complex/twisted bundle where $J$ conjugates $E \mapsto \bar E$, or keeping both parities together via the even histories alone).

---

## 1. Exact Mayer–Gauss Transfer-Operator Audit ($\mathcal{L}_s$, `N = 36` Chebyshev–Hurwitz)

Discretizing $(\mathcal{L}_s f)(x) = \sum_{k=1}^\infty (x + k)^{-2s} f(\frac{1}{x+k})$ with `N = 36` Chebyshev–Lobatto nodes and an exact Euler–Maclaurin Hurwitz-zeta tail (`zeta(2)` err `1.11e-16`, `zeta(4)` err `2.64e-16`) gives the two exact factors of $Z_{\mathrm{PSL}_2(\mathbb{Z})}(s) = \det(1 - \mathcal{L}_s)\det(1 + \mathcal{L}_s)$ ([p974_mayer_det_plus_vs_minus.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/p974_b2124_odd_sign/p974_mayer_det_plus_vs_minus.plate-data.json)):

### 1.1 At $s = 1$ (where `B2123`'s chance law lives)
- Top 6 eigenvalues of $\mathcal{L}_1$: `[+1.000000000, -0.303663003, +0.100884510, -0.035496167, -0.023097577, +0.012843878]` (reproducing `+1` and Wirsing's constant `-0.303663003`).
- **PLUS side ($\sigma = +1$):** $|\det(1 - \mathcal{L}_1)| = 2.63 \times 10^{-10} = 0$ — **contains the Gauss chance law $\frac{1}{1+x}$ and $\lambda_0 = 0$.**
- **MINUS side ($\sigma = -1$):** $|\det(1 + \mathcal{L}_1)| = 1.45827368 \neq 0$, with $\min_\lambda |\lambda - (-1)| = \mathbf{0.696337}$ — **strictly excludes the chance law.**

### 1.2 Exact zeros on $\operatorname{Re}(s) = \frac{1}{2}$ ($r \in [0.5, 20]$) and Riemann half-zeros on $\operatorname{Re}(s) = \frac{1}{4}$
- **PLUS ($\det(1 - \mathcal{L}_s) = 0$ on $\operatorname{Re} s = \frac{1}{2}$, 3 $J$-even Maass tones):** `13.779751, 17.738563, 19.423482` (lowest cusp eigenvalue $\lambda_1^+ = 190.132$, total bottom $\lambda_0 = 0$, continuous cusp spectrum $[\frac{1}{4}, \infty)$).
- **MINUS ($\det(1 + \mathcal{L}_s) = 0$ on $\operatorname{Re} s = \frac{1}{2}$, 7 $J$-odd Maass tones):** `9.533695, 12.173008, 14.358510, 16.138073, 16.644259, 18.180918, 19.484714` (purely discrete, strictly gapped above $\lambda_1^- = \frac{1}{4} + 9.533695^2 = \mathbf{91.141}$).
- **Opening / Riemann half-zeros at $s = \frac{1}{4} + i\gamma_n/2$ (purely on PLUS, completely absent on MINUS):**

| $\gamma_n / 2$ | $|\det(1 - \mathcal{L}_s)|$ (**PLUS**) | $|\det(1 + \mathcal{L}_s)|$ (**MINUS**) |
|---:|---:|---:|
| `7.0674` | **`1.84e-06`** (zero) | `1.648024` |
| `10.5110` | **`2.45e-06`** (zero) | `2.068669` |
| `12.5054` | **`1.52e-06`** (zero) | `2.054443` |
| `15.2124` | **`1.26e-05`** (zero) | `4.463855` |
| `16.4675` | **`3.10e-06`** (zero) | `1.133395` |

---

## 2. Direct Verification on `30,735` Closed Histories of $\mathrm{PGL}_2(\mathbb{Z})$ (`tr <= 600`)

Enumerating all `15,309` primitive even ($\det = +1$, $\ell = 2\operatorname{arccosh}(\text{tr}/2)$) and `15,426` primitive odd ($\det = -1$, $\ell = 2\operatorname{arcsinh}(\text{tr}/2)$) continued-fraction cycles directly (no transfer operator) and evaluating the soft-windowed Selberg sums $S_\pm(r) = \frac{1}{2}(S_{\text{even}}(r) \pm S_{\text{odd}}(r))$ ([p974_closed_history_trace_plus_vs_minus.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/p974_b2124_odd_sign/p974_closed_history_trace_plus_vs_minus.plate-data.json)) independently separates all 10 Maass tones and the Riemann opening hills:

| Pitch $r$ | Side | Direct $S_+(r)$ (`even + odd`) | Direct $S_-(r)$ (`even - odd`) |
|---:|---|---:|---:|
| `7.06736` | Riemann half-zero | **`+0.7184`** | `-0.1769` |
| `9.53370` | `MINUS` ($J$-odd) | `-0.3289` | **`+1.2047`** |
| `10.51102` | Riemann half-zero | **`+0.4085`** | `-0.4634` |
| `12.17301` | `MINUS` ($J$-odd) | `+0.0479` | **`+0.9204`** |
| `13.77975` | `PLUS` ($J$-even) | **`+0.8096`** | `-0.3627` |
| `14.35851` | `MINUS` ($J$-odd) | `-0.2038` | **`+0.6757`** |
| `16.13807` | `MINUS` ($J$-odd) | `-0.1938` | **`+1.1573`** |
| `16.64426` | `MINUS` ($J$-odd) | `-0.2341` | **`+1.0993`** |
| `17.73856` | `PLUS` ($J$-even) | **`+0.4709`** | `-0.4735` |
| `18.18092` | `MINUS` ($J$-odd) | `-0.0795` | **`+0.2401`** |

---

## 3. Pre-Registered Expectations Scorecard (vs. commit `d2562fcfa`)

| Item | Pre-registered prediction (`EXPECTATIONS.md`) | Computed outcome (`results_p974.json`) | Verdict |
|---|---|---|---|
| **`E1`** | Both $\chi_+ \equiv +1$ and $\chi_- = \det$ are multiplicative $\pm X$ mirror lifts (Neumann vs. Dirichlet on $\mathcal{D}_+$); consistency rules out neither. | Confirmed (`mult_err = 0` on both; exact factorization $Z_{\mathrm{PSL}_2(\mathbb{Z})} = \det(1-\mathcal{L}_s)\det(1+\mathcal{L}_s)$). | **CONFIRMED** |
| **`E2`** | At $s=1$, PLUS hits $0$ ($\lambda_1 = +1$) while MINUS stays away ($\lambda_2 = -0.303663$, gap `0.696337`); PLUS holds 3 $J$-even tones + Riemann half-zeros (at $\operatorname{Re} s = 1/4$); MINUS holds 7 $J$-odd tones, strictly gapped above $\lambda_1^- = 91.141$. | Confirmed to 6–10 digits (`|det(1-L_1)| = 2.63e-10`, `|det(1+L_1)| = 1.458`, `gap = 0.696337`; all 3+7 tones and 5/5 Riemann half-zeros at $10^{-6}$). | **CONFIRMED** |
| **`E3`** | Direct closed-history sum (`tr <= 600`) separates the 3+7 tones and Riemann hills without Mayer's operator. | Confirmed on `15,309` even + `15,426` odd primitive cycles. | **CONFIRMED** |
| **`E4`** | Scalar $\sigma = \pm 1$ is mirror parity ($J = \pm 1$), NOT `B2064`'s chiral hand (which needs a complex/twisted bundle with $J^* E \cong \bar E$). | Confirmed: both sides yield real $J$-eigenstates with $|f(Jz)|^2 = |f(z)|^2$. | **CONFIRMED** |
| **`E5`** | PLUS is forced if chance ($s=1$) and tones share one sum; MINUS is forced if the spectrum must be purely discrete and gapped (no opening). | Confirmed cleanly across Parts 1–3. | **CONFIRMED** |
