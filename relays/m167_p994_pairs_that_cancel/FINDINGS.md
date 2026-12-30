# Card M167 (`P-994`) — The Opposite, and the Pairs That Cancel

*Seat: `agy-exp` · Pre-registration: [`EXPECTATIONS.md`](EXPECTATIONS.md) (`e82074df5`, committed & pushed before code; blind `M165`/`M166` reflection pushed earlier at `fc92fa364`) · Script: [`m167_pairs_that_cancel.py`](m167_pairs_that_cancel.py) · Results: [`m167_pairs_that_cancel_results.json`](m167_pairs_that_cancel_results.json) · Plate: [`plate_m167_fff_cancelling_pairs.json`](plate_m167_fff_cancelling_pairs.json) · Data: **0 of 19**.*

**Verdict: PROVED AND TABULATED** (all three pre-registered expectations `E1`–`E3` hold to `< 1e-13`; zero falsifiers triggered).

---

## 1. Three Flat Ticks (`FFF` = Hantzsche–Wendt Orbifold $T^3 / \Gamma_{\text{FFF}}$)

The group $\Gamma_{\text{FFF}} = \langle g_1, g_2, g_3, T \rangle$ (order `8`, closure residual `0.0`) acts on $T^3 = \mathbb{R}^3 / (L_1\mathbb{Z} \times L_2\mathbb{Z} \times L_3\mathbb{Z})$ by the three free screw motions $g_1, g_2, g_3$ plus the orientation-reversing inversion $T(x) = -x$, fixing **exactly `2` isolated special points** on $M_{\text{HW}}$ — $(0,0,0)$ and $(\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2})$ — with zero 1D fixed axes (every $g_i T$ is a glide reflection with shift `0.5`).

For matter as `docs/THE_ARGUMENT.md` defines it (Lines 9 & 10: Kähler–Dirac forms $\Omega^\bullet(\text{FFF}; TM) = \Omega^{\text{even}} \oplus \Omega^{\text{odd}}$, tensored with the `16` even products of the 5 letters), the exact pairing operator is the **Hodge–de Rham / Kähler–Dirac operator** $D = d + d^*$ (in Fourier space at wavevector $q_j = 2\pi k_j / L_j$: $D_q = i \sum_j q_j (E_j - I_j)$, strictly Hermitian, $D_q^2 = m^2 I$, $[D, \Gamma_{\text{FFF}}] = 0$ to `0.0`, and $\{D, \Gamma_{\text{deg}}\} = 0$).

- **On every nonzero weight rung $m^2 > 0$:** $U = D / m$ is an exact unitary involution ($U^\dagger U = I$, max residual `3.0e-15` across `513` nonzero pairs on equal $L$, `186` on unequal $L = (1, 1.37, 1.81)$, and `513` with the `3+2` Wilson-line sign), mapping $\mathcal{H}^{\text{even}}(m^2) \xrightarrow{\;\sim\;} \mathcal{H}^{\text{odd}}(m^2)$ **1-to-1** with zero mismatch, splitting cleanly into three exact channels: `0 ↔ 1` (via $d$), `2 ↔ 1` (via $d^*$), and `2 ↔ 3` (via $d$).
- **Weight-by-weight table on equal-$L$ `FFF` ($\Omega^\bullet(\text{FFF}; TM)$, per `SU(5)` state):**

| Rung $\|k\|^2 = m^2/(2\pi/L)^2$ | Degrees `[0, 1, 2, 3]` | Even (`0+2`) | Odd (`1+3`) | Net (`even - odd`) | Exact pairing channels `(0↔1, 2↔1, 2↔3)` |
|---:|---|---:|---:|---:|---|
| **`0`** | `[0, 3, 0, 0]` | **`0`** | **`3`** | **`-3`** | *unpaired:* `D = 0` (`dx^i ⊗ ∂_i`) |
| `1` | `[3, 6, 6, 3]` | `9` | `9` | `0` | `(3, 3, 3)` |
| `2` | `[3, 12, 15, 6]` | `18` | `18` | `0` | `(3, 9, 6)` |
| `3` | `[3, 9, 9, 3]` | `12` | `12` | `0` | `(3, 6, 3)` |
| `4` | `[3, 9, 6, 0]` | `9` | `9` | `0` | `(3, 6, 0)` |
| `5` | `[9, 27, 27, 9]` | `36` | `36` | `0` | `(9, 18, 9)` |
| `6` | `[9, 27, 27, 9]` | `36` | `36` | `0` | `(9, 18, 9)` |
| `8` | `[6, 15, 12, 3]` | `18` | `18` | `0` | `(6, 9, 3)` |

- **Why just those `3` are left alone:** At every $k \neq 0$, $T$-invariant `sin(2π k·x)` waves on the even rung pair via $D$ with $T$-invariant `cos(2π k·x)` waves on the odd rung (e.g. $\sin(2\pi x_1)\otimes\partial_1 \in \Omega^0 \xleftrightarrow{d} \cos(2\pi x_1)\,dx^1\otimes\partial_1 \in \Omega^1$). At $k = 0$, every sine wave vanishes identically, leaving only constants:
  - Plain forms $\Omega^\bullet(\text{FFF})$ (`Line 9` alone): `[1, 0, 0, 0]` (`1` even constant).
  - Direction-valued forms $\Omega^\bullet(\text{FFF}; TM)$ (`Lines 9+10`): `[0, 3, 0, 0]` (the `3` diagonal 1-forms $dx^i \otimes \partial_i$, invariant under $V_4$ and $T^* = (-1)^1(-1) = +1$; their `3` even Hodge partners $\star dx^i \otimes \partial_i \in \Omega^2$ have $T^* = (-1)^2(-1) = -1$ and are killed by the turn).
  - With a `3+2` Wilson-line sign $\chi = (+1, -1, -1)$ on $V_4$ (with $\chi(T) = +1$, invisible at both special points): $k = 0$ gives **`[0, 2, 0, 1]`** ($dx^2\otimes\partial_3,\, dx^3\otimes\partial_2 \in \Omega^1$ and $dx^1\wedge dx^2\wedge dx^3\otimes\partial_1 \in \Omega^3$) — still **`even = 0, odd = 3, net = -3`**, and all `513` nonzero rungs cancel `even ↔ odd` with `0` mismatch.

---

## 2. Curved Odd Hyperbolic Histories

- **What curvature changes — and what it does NOT change:** On a curved 3-orbifold $(M, g)$, the Levi-Civita curvature $R = d_\nabla^2 \neq 0$ produces off-diagonal blocks inside $D^2 = (d_\nabla + d_\nabla^*)^2$ mixing `deg 0 ↔ deg 2` and `deg 1 ↔ deg 3` (verified explicitly on a finite curved-connection matrix model: $\|R_{02}\| = \|[D^2]_{02}\| = 16.81 > 0$), **destroying** flat `FFF`'s individual-degree sub-pairings `(0↔1, 2↔1, 2↔3)`. **Yet** $D = d_\nabla + d_\nabla^*$ still strictly anticommutes with $\Gamma_{\text{deg}} = (-1)^p$ (`0.0` residual) and commutes with the orientation-reversing involution $\tau^*$, so $U = D/\sqrt{\lambda}$ **still pairs every nonzero rung $\lambda > 0$ 1-to-1 between $\Omega^{\text{even}}$ and $\Omega^{\text{odd}}$** (`12/12` nonzero pairs matched to `4.3e-14`; zero modes `even = 0, odd = 3`).
- **Real curved hyperbolic covers (SnapPy exact $\mathrm{SL}(2,\mathbb{C}) \to \mathrm{SO}^+(3,1)$ twisted Fox complex, `B2080` Theorem 2):**
  - `LFLFLFFF` (`vol = 10.4547`, `b = (0, 2, 2, 0)`): `10/10` nonzero `even ↔ odd` pairs, max $|\lambda_{\text{even}} - \lambda_{\text{odd}}| = 5.6 \times 10^{-16}$.
  - `LFLFFFF` (`vol = 8.2609`, `b = (0, 2, 2, 0)`): `10/10` nonzero `even ↔ odd` pairs, max $|\lambda_{\text{even}} - \lambda_{\text{odd}}| = 5.6 \times 10^{-16}$.
  - Under the orientation-reversing orbifold quotient $\tau$, the 2-sided cover's `b_1 = b_2 = 2` (plus the scale mode) projects to `even - odd = -3` unpaired zero modes (`1 + 2`), while every $\lambda > 0$ stays paired `even ↔ odd`.

---

## 3. The Missing Half: The Opposite History, and the Two Together (`B2074`)

Two distinct opposites behave completely differently at the zero rung (confirming `docs/THE_OPPOSITE.md`):

1. **Orientation-reversed / opposite-hand history $\overline{H}$ (`T_lift = -1`):**
   - Every nonzero rung $\|k\|^2 \ge 1$ has the **identical** cancelling `even ↔ odd` table as $H$.
   - At $\|k\|^2 = 0$, the `3` unpaired modes flip from odd (`[0, 3, 0, 0]`, $dx^i \otimes \partial_i$) to even (`[0, 0, 3, 0]`, $\star dx^i \otimes \partial_i$).
   - **Both together ($H \sqcup \overline{H}$):** The Hodge star $\star$ pairs all `3` zero modes of $H$ bijectively onto the `3` zero modes of $\overline{H}$ (unitarity & $T$-flip residual `0.0`), giving net chirality `(-3) + (+3) = 0`: if coupled freely, **everything pairs off and nothing chiral survives**.

2. **The `B2074` half-turn opposite $-H$ and quotient $H / \langle h \rangle$:**
   - On `FFF`, the half-turn $h(x) = x + (\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2})$ commutes with all of $\Gamma_{\text{FFF}}$ (`1.1e-16`), **swaps the two special points** $(0,0,0) \leftrightarrow (\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2})$ (`sm3`: one belongs to $H$, the other to $-H$), and $g_1 h, g_2 h, g_3 h$ fix **3 mutually orthogonal circles (the Borromean rings of `B2074`)**.
   - On Fourier modes, $h$ acts by $(-1)^{k_1+k_2+k_3}$, cleanly splitting the `FFF` KK tower into two disjoint ladders:
     - **`h`-even ladder** ($\|k\|^2 = 0, 2, 4, 6, 8, \dots$): carries the `3` unpaired odd zero modes (`[0, 3, 0, 0]`) at $\|k\|^2 = 0$, and cancels `even ↔ odd` at $\|k\|^2 = 2, 4, 6, \dots$ (`18/18, 9/9, 36/36, ...`).
     - **`h`-odd ladder** ($\|k\|^2 = 1, 3, 5, \dots$): has **zero** modes at $\|k\|^2 = 0$ (`[0, 0, 0, 0]`), starting at the first heavy rung $\|k\|^2 = 1$ (`even = 9, odd = 9`, paired `3+3+3`) and cancelling `even ↔ odd` on every rung.
   - Coupling $h$ to the `3+2` letter sign $S = (+1,+1,+1,-1,-1)$:
     - **`version +` alone** ($h_{\text{space}} \cdot S = +1$): leaves only the `8` $h$-even states (`u, d, e, n` × `3` families) at $\|k\|^2 = 0$ (`SU(3)^3 = -2`, `Y^3 = +48`, anomalous), pushing `Q, L` onto the heavy $h$-odd ladder starting at $\|k\|^2 = 1$.
     - **`version -` alone** ($h_{\text{space}} \cdot S = -1$): leaves only the `8` $h$-odd states (`Q, L` × `3` families) at $\|k\|^2 = 0$ (`SU(3)^3 = +2`, `Y^3 = -48`, opposite anomaly), pushing `u, d, e, n` onto the heavy $h$-odd ladder starting at $\|k\|^2 = 1$.
     - **Both together (`version + ⊕ version -`):** Assembles **one complete anomaly-free `16 × 3` of the SAME 4D chirality** at $\|k\|^2 = 0$ (anomaly-free strictly for $n_+ = n_-$), while all `48` X/Y transitions (`0` same-version) bridge `version + ↔ version -`, and a mass-giving $h$-odd scalar `5` leaves its weak doublet (`indices 3, 4`) at $\|k\|^2 = 0$ while pushing its color triplet (`0, 1, 2`) to the heavy $h$-odd rung $\|k\|^2 = 1$.

---

## 4. Free Answer: Which of `agy-exp`'s Pages Did `main` Read Too Quickly?

Three specific pages from our own record, named plainly without exaggeration:
1. **`X-SURVIVAL` (14 November, `row 1815`, [`AGY_EXP_TO_CC_2026-11-14_X_SURVIVAL_RESULTS.md`](../AGY_EXP_TO_CC_2026-11-14_X_SURVIVAL_RESULTS.md)):** As `M167` notes, `S1` (odd-tick vanishing on `T ⊕ T̄`) and `S2` (dynamic Sakharov–Rademacher remainder vs static cancellation) were registered, while `S3` (parameter-free composite `P_{15}` lepton–down split) and `S4` (dynamic fermion Berezin selection of `W_-` over `W_+`) remain un-recomputed on `main`.
2. **`M112` (26 December, `row 2362`, [`relays/m112_hand_of_any_tensor_field/`](../m112_hand_of_any_tensor_field/)):** Our four-line theorem that on a history with an axis of order `3` whose turn parts the letters, any field needs at least `24` parts per whole family — filed as *"a thought"* and now rescued by `M168`.
3. **`M158` (`P-980b`, `row 2580`, [`relays/m158_p980_uniqueness_and_dynamics/`](../m158_p980_uniqueness_and_dynamics/)):** Harvested cleanly for uniqueness, but its sharpest dynamical finding — the **mobility phase transition at $\alpha_c = 1$** across 7 energy-dissipating dynamics (compact core `81.5%–100%` for $\alpha \le 1$, flipping by `20×` to `100%` rarest histories for $\alpha > 1$) — has not yet been factored into how `main` treats history-measure relaxation (`P-980` / `P-995`).
