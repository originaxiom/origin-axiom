# Card M109 (Blind, P-917, 0 of 19): Is the Number Four Put In?

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `2aa41af81985337c42e8371436735abfb59043b3` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`83ab4c4a...`) was NOT read.
- **Verification script & outputs:**
  - [m109_is_four_put_in.py](m109_is_four_put_in.py)
  - [m109_is_four_put_in_run.json](m109_is_four_put_in_run.json)
  - [m109_ND_anomaly_map.plate-data.json](m109_ND_anomaly_map.plate-data.json) (`seat_data_problems == []`)
  - [m109_su5_vs_sm_green_schwarz.plate-data.json](m109_su5_vs_sm_green_schwarz.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers

1. **Question 1 — Anomaly-free $(N, D)$ for $\Lambda^{\text{even}}(\mathbb{C}^N)$ of one hand in even $D \ge 2$ with gauged $\mathrm{SU}(N)$:**
   - **The exact Chern character generating function** on $\mathfrak{su}(N)$ ($\sum_{i=1}^N x_i = 0$) splits cleanly into an even-degree $\cosh$ part and a degree-$\ge N$ $\sinh$ part:
     $$\operatorname{ch}_{\Lambda^{\text{even}}(\mathbb{C}^N)}(X) = 2^{N-1}\prod_{i=1}^N \cosh\frac{x_i}{2} \;+\; (-1)^N 2^{N-1}\prod_{i=1}^N \sinh\frac{x_i}{2}.$$
   - **For the five ($N = 5$): $D = 4$ is the STRICTLY UNIQUE anomaly-free even dimension $D \ge 2$!**
     - $D \equiv 2 \pmod 4$ ($D = 2, 6, 10, \dots$): fails **both** pure gauge anomalies and pure gravitational anomaly $16\,[\widehat{A}(R)]_{D+2} \neq 0$.
     - **$D = 4$:** $I_6(F, R) \equiv 0$ identically (and $\pi_4(\mathrm{SU}(5)) = 0$, no global anomaly).
     - **$D = 8$:** $I_{10}(F, R) = -\frac{1}{2}\, c_5(F) = -\frac{1}{10} \operatorname{tr}(F^5) + \frac{1}{12} \operatorname{tr}(F^2)\operatorname{tr}(F^3) \neq 0$ (pure $\mathrm{SU}(5)^5$ anomaly).
     - **$D = 12, 16, \dots$ ($D \equiv 0 \pmod 4, D \ge 12$):** fails **both** pure gauge and mixed gauge-gravitational anomalies ($I_{D+2} = -\frac{1}{2} c_5(F) \wedge Y_{D-8}(F, R) \neq 0$).
   - **For ALL $N \ge 1$ and ALL even $D \ge 2$ (perturbative $I_{D+2}(F, R) \equiv 0$):**
     - **$D \equiv 2 \pmod 4$:** **No $N \ge 1$** is anomaly-free (pure gravitational anomaly $2^{N-1}[\widehat{A}(R)]_{D+2} \neq 0$ for every $N \ge 1$; pure gauge anomaly also nonzero for every $N \ge 3$, vanishing only for trivial gauge reps $N = 1, 2$).
     - **$D \equiv 0 \pmod 4$ and even $N \ge 2$ (or $N = 1$):** **All $D \equiv 0 \pmod 4$** ($D = 4, 8, 12, \dots$) have $I_{D+2}(F, R) \equiv 0$ identically ($\Lambda^{\text{even}}(\mathbb{C}^N)$ is self-conjugate for even $N$).
     - **$D \equiv 0 \pmod 4$ and odd $N \ge 3$:** $I_{D+2}(F, R) \equiv 0$ **if and only if $D \le 2N - 6$** (i.e. $D + 2 < 2N$, giving exactly $(N - 3)/2$ dimensions: $N = 3 \implies \emptyset$; **$N = 5 \implies \{4\}$**; $N = 7 \implies \{4, 8\}$; $N = 9 \implies \{4, 8, 12\}$).

2. **Question 2 — If only the forces left by the half-turn ($G_{S_h} = S(\mathrm{U}(3)\times\mathrm{U}(2)) \cong (\mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y)/\mathbb{Z}_6$, `B2074`) are gauged, does the answer for $N = 5$ change?**
   - **NO — NOT A SINGLE DIMENSION CHANGES; $D = 4$ remains strictly unique!**
   - *One-line proof:* $G_{S_h}$ contains the full rank-4 Cartan torus $T_{\mathrm{SU}(5)}$, so an $\mathrm{Ad}$-invariant polynomial vanishes on $\operatorname{Lie}(G_{S_h})$ if and only if it vanishes on $\mathfrak{t}$, hence iff it vanishes on $\mathfrak{su}(5)$. (Even if $\mathrm{U}(1)_Y$ is dropped, in $D = 8$ the pure non-abelian mixed $\mathrm{SU}(3)^3 \mathrm{SU}(2)^2$ anomaly $+\frac{1}{2} c_3(\mathrm{SU}(3))\, c_2(\mathrm{SU}(2))$ still fails!)

3. **Question 3 — Could a further field save a dimension that falls?**
   - **YES — via the Green–Schwarz $p$-form mechanism, AND crucially the answer splits sharply between full $\mathrm{SU}(5)$ and the half-turn group $G_{S_h}$!**
     - **For full $\mathrm{SU}(5)$:**
       - **$D = 2, 6, 10, 14, \dots$ ($D \equiv 2 \pmod 4$):** **NO.** Every $D \equiv 2 \pmod 4$ carries an irreducible pure gravitational anomaly $\propto p_{(D+2)/4}(R)$ (e.g. $-\frac{2}{3} p_1$ in $D=2$, $-\frac{1}{90} p_2$ in $D=6$, $-\frac{1}{3780} p_3$ in $D=10$) — and $D = 2, 6$ also carry irreducible gauge traces $\operatorname{tr}(F^2), \operatorname{tr}(F^4)$ — so no Green–Schwarz $p$-form can cancel them. *(Note: in $D = 10$, $\operatorname{ch}_{12}(F)$ itself is reducible in $\mathrm{SU}(5)$ as $-\frac{1}{90} c_2^3 + \frac{1}{60} c_3^2 - \frac{1}{20} c_2 c_4$, so $p_3(R)$ is the true irreducible obstruction!)*
       - **$D = 8$ (full $\mathrm{SU}(5)$):** **NO (for Green–Schwarz).** $I_{10} = -\frac{1}{2} c_5(F) = -\frac{1}{10} \operatorname{tr}(F^5) + \frac{1}{12} \operatorname{tr}(F^2)\operatorname{tr}(F^3)$ contains the irreducible single-trace $-\frac{1}{10} \operatorname{tr}(F^5) \neq 0$.
       - **$D = 12, 16, 20, \dots$ ($D = 4m \ge 12$, full $\mathrm{SU}(5)$):** **YES!** For **every** $D = 4m \ge 12$, the entire anomaly polynomial factorizes into a **single product**,
         $$I_{D+2}(F, R) = -\frac{1}{2}\, \underbrace{c_5(F)}_{\text{deg } 10} \;\wedge\; \underbrace{Y_{D-8}(F, R)}_{\text{deg } D-8 \ge 4} \qquad \Bigl(D = 12:\ I_{14} = \tfrac{1}{48}\, c_5(F) \wedge (p_1(R) + 2 c_2(F))\Bigr),$$
         and is **completely cancelled by ONE Green–Schwarz $(D-10)$-form $B_{D-10}$** (with $dH_{D-9} = Y_{D-8}$ and $\int B_{D-10} \wedge c_5$, or its dual **8-form $B_8$** with $dH_9 = c_5(F)$)!
     - **For the half-turn group $G_{S_h} = \mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y$ (`B2074`):**
       - **EVEN $D = 8$ IS SAVED BY A SINGLE GREEN–SCHWARZ 2-FORM $B_2$ (or 4-form $B_4$)!** Because $c_5(F)$ splits cleanly as a single product,
         $$I_{10}(F_{\text{SM}}, R) = -\frac{1}{2}\, \underbrace{c_3(F_{\mathrm{U}(3)})}_{\text{deg } 6} \;\wedge\; \underbrace{c_2(F_{\mathrm{U}(2)})}_{\text{deg } 4},$$
         a single 2-form $B_2$ ($dH_3 = c_2(F_{\mathrm{U}(2)})$, $\int B_2 \wedge \frac{1}{2} c_3(F_{\mathrm{U}(3)})$) cancels $I_{10}$ identically — and the $\pi_8(\mathrm{SU}(2)) = \mathbb{Z}_2$ (`4` doublets, even), $\pi_8(\mathrm{SU}(3))$ (vector-like `2 x 3 + 2 x 3bar`), and $\Omega_9^{\text{Spin}}$ (`16` fermions, even) global anomalies vanish too!
     - **Other further fields (extra chiral matter):** Adding $\Lambda^{\text{odd}}(\mathbb{C}^5)$ (dropping Row 5) saves all $D \equiv 0 \pmod 4$ by making matter vector-like; no single low-dimensional chiral $\mathrm{SU}(5)$ irrep (`5, 10, 15, 24, 35, 40, 45`) cancels $I_{10}$ in $D = 8$ (it would take e.g. $\mathbf{\overline{15}} \oplus 33 \times \mathbf{5}$ or `12 x 5` + GS $B_2$).

4. **Question 4 — Strictly counted: what comes OFF `B2071`'s list, and what goes ON?**
   - **OFF:** The **whole number `4`** in Row 4 (leaving only **one** whole number, `3`, on the list — eliminating an unbounded integer choice!).
   - **ON:** **`+1` yes/no choice** — **"no further (Green–Schwarz / anomaly-cancelling) field"** (needed to exclude $D = 12, 16, 20, \dots$ for full $\mathrm{SU}(5)$, and also $D = 8$ for $G_{S_h}$!). Row 4's existing `1` yes/no choice (that there *are* further dimensions with a hand, forcing $D > 0$ even) stays.
   - **Net ledger:** `B2071`'s **`14` yes/no + `{4, 3}`** becomes **`15` yes/no + `{3}`** (or **`14` yes/no + `{3}`** only if *"no fields beyond the forms and the gauge field"* is treated as already included in `B2071`'s premise *"nothing else"*). Either way, the integer **`4` is genuinely derived**, not put in, once Green–Schwarz $p$-form fields are excluded!

---

## 1. Question 1: Exact $(N, D)$ Perturbative Anomaly Classification

### 1.1 Proof for all $N \ge 1$ and all even $D = 2m \ge 2$

Let $x_1, \dots, x_N$ be the formal Chern roots of $F \in \mathfrak{su}(N)$ ($\sum_{i=1}^N x_i = 0$). Using $\sum_{|S|\text{ even}} \prod_{i \in S} e^{x_i} = \frac{1}{2}\bigl(\prod (1 + e^{x_i}) + \prod (1 - e^{x_i})\bigr)$ and $\prod e^{x_i/2} = e^{\frac{1}{2}\sum x_i} = 1$:
$$\operatorname{ch}_{\Lambda^{\text{even}}(\mathbb{C}^N)}(X) = \underbrace{2^{N-1}\prod_{i=1}^N \cosh\frac{x_i}{2}}_{C_N(X):\ \text{form deg }\equiv 0\pmod 4} \;+\; \underbrace{(-1)^N 2^{N-1}\prod_{i=1}^N \sinh\frac{x_i}{2}}_{S_N(X):\ \text{form deg }2N,\ 2N+4,\ 2N+8,\ \dots}.$$
The anomaly polynomial in even dimension $D$ is $I_{D+2}(F, R) = [\widehat{A}(R)\,\operatorname{ch}_{\Lambda^{\text{even}}}(F)]_{D+2}$, where $\widehat{A}(R) = 1 - \frac{1}{24} p_1 + \frac{1}{5760}(7 p_1^2 - 4 p_2) - \frac{1}{967680}(31 p_1^3 - 44 p_1 p_2 + 16 p_3) + \cdots$ has strictly nonzero terms in every form degree $4k \ge 0$.

1. **$D \equiv 2 \pmod 4$ ($D + 2 \equiv 0 \pmod 4$):**
   - The pure gravitational term is $I_{D+2}(0, R) = 2^{N-1}[\widehat{A}(R)]_{D+2} \neq 0$ for **every $N \ge 1$**.
   - For **every $N \ge 3$**, evaluating at $x = (t, -t, 0, \dots, 0) \in \mathfrak{t}$ kills $S_N$ identically and gives $C_N(t, -t, 0, \dots, 0) = 2^{N-2}(1 + \cosh t)$, whose coefficient of $t^{D/2+1}$ is strictly positive ($2^{N-2}/(D/2+1)! > 0$). Thus **pure gauge anomalies also fail for every $N \ge 3$** (even without gravity!). Only $N = 1, 2$ have trivial gauge representations ($\Lambda^{\text{even}}(\mathbb{C}^1) = \mathbf{1}$, $\Lambda^{\text{even}}(\mathbb{C}^2) = \mathbf{1}\oplus\mathbf{1}$).
2. **$D \equiv 0 \pmod 4$ ($D + 2 \equiv 2 \pmod 4$):**
   - Both $\widehat{A}(R)$ and $C_N(F)$ live exclusively in degrees $\equiv 0 \pmod 4$, so $\widehat{A}(R)\, C_N(F)$ contributes **identically zero** to $I_{D+2}(F, R)$ (no pure gravitational anomaly).
   - Thus $I_{D+2}(F, R) = [\widehat{A}(R)\, S_N(F)]_{D+2}$!
   - **If $N$ is even (or $N = 1$):** $S_N(F)$ lives in degrees $\equiv 0 \pmod 4$ (or vanishes identically for $N = 1$), so **$I_{D+2}(F, R) \equiv 0$ for every $D \equiv 0 \pmod 4$**. *(Global note: for even $N \ge 4$ in $D = 8$, $\pi_8(\mathrm{SU}(4)) = \mathbb{Z}_2$ can be checked separately, while in $D = 4$, $\pi_4(\mathrm{SU}(N)) = 0$ for all $N \ge 3$.)*
   - **If $N \ge 3$ is odd:** $S_N(F)$ begins at form degree $2N$ with leading term $-\frac{1}{2}\, x_1 x_2 \cdots x_N = -\frac{1}{2} c_N(F)$:
     - For **$D + 2 < 2N \iff D \le 2N - 6$** (since $D \equiv 0 \pmod 4$ and $2N - 4 \equiv 2 \pmod 4$): **$I_{D+2}(F, R) \equiv 0$ identically!**
     - For **$D = 2N - 2$** ($D + 2 = 2N$): $I_{2N} = -\frac{1}{2} c_N(F) \neq 0$ (at $x = (1, \dots, 1, -(N-1))$, $c_N = -(N-1) \neq 0$).
     - For **$D \ge 2N + 2$** ($D \equiv 0 \pmod 4$): evaluating $S_N$ at $x = (t, \dots, t, -(N-1)t)$ gives strictly positive even Taylor terms times $-(N-1) t^N$, so **both** pure gauge and mixed gauge-gravitational anomalies are strictly nonzero.

### 1.2 Verified $(N, D)$ table ($N = 1 \dots 10$, $D = 2 \dots 16$ even)

Cross-checked in [m109_is_four_put_in.py](m109_is_four_put_in.py) with exact agreement between direct $2^{N-1}$-weight summation (Method A) and the $\cosh + \sinh$ generating function (Method B) across all `80` `(N, D)` pairs:

| $N$ | Parity | Anomaly-free even $D \le 16$ (full $I_{D+2}(F, R) \equiv 0$) | Pure-gauge-only AF $D \le 16$ | All even $D \ge 2$ rule |
|---:|---|---|---|---|
| 1 | trivial | `4, 8, 12, 16` | `2, 4, 6, 8, 10, 12, 14, 16` | all $D \equiv 0 \pmod 4$ |
| 2 | even (trivial) | `4, 8, 12, 16` | `2, 4, 6, 8, 10, 12, 14, 16` | all $D \equiv 0 \pmod 4$ |
| 3 | odd | **none** (`[]`) | **none** (`[]`) | none (`0` dimensions) |
| 4 | even | `4, 8, 12, 16` | `4, 8, 12, 16` | all $D \equiv 0 \pmod 4$ |
| **5** | **odd** | **`4` ONLY** | **`4` ONLY** | **unique $D = 4$ (`1` dimension)** |
| 6 | even | `4, 8, 12, 16` | `4, 8, 12, 16` | all $D \equiv 0 \pmod 4$ |
| 7 | odd | `4, 8` | `4, 8` | $D \in \{4, 8\}$ (`2` dimensions) |
| 8 | even | `4, 8, 12, 16` | `4, 8, 12, 16` | all $D \equiv 0 \pmod 4$ |
| 9 | odd | `4, 8, 12` | `4, 8, 12` | $D \in \{4, 8, 12\}$ (`3` dimensions) |
| 10 | even | `4, 8, 12, 16` | `4, 8, 12, 16` | all $D \equiv 0 \pmod 4$ |

---

## 2. Question 2: Half-Turn Unbroken Forces $G_{S_h} = S(\mathrm{U}(3) \times \mathrm{U}(2))$

Parameterizing the Cartan subalgebra $\mathfrak{t}$ of $G_{S_h} = (\mathrm{SU}(3) \times \mathrm{SU}(2) \times \mathrm{U}(1)_Y)/\mathbb{Z}_6$ by $x_1 = c_1 + 2y$, $x_2 = c_2 + 2y$, $x_3 = -(c_1 + c_2) + 2y$, $x_4 = w - 3y$, $x_5 = -w - 3y$, direct SymPy evaluation of all 16 SM weights confirms:
- **$I_{D+2}(F_{\text{SM}}, R) \equiv 0$ holds ONLY at $D = 4$** among all even $D = 2 \dots 16$ (and for all even $D \ge 2$, because $T_{\mathrm{SU}(5)} \subset G_{S_h}$ is full rank).
- At $D = 8$, letting $C_{2,3} = c_1^2 + c_1 c_2 + c_2^2 = \frac{1}{2}\operatorname{tr}(F_3^2)$, $C_{3,3} = c_1 c_2 c_3 = \frac{1}{3}\operatorname{tr}(F_3^3)$, and $C_{2,2} = w^2 = \frac{1}{2}\operatorname{tr}(F_2^2)$:
  $$I_{10}(F_{\text{SM}}, R) = -\frac{1}{2}\bigl(C_{3,3} - 2 y\, C_{2,3} + 8 y^3\bigr)\bigl(9 y^2 - C_{2,2}\bigr),$$
  which exhibits **all 6 nonzero anomaly structures**: $\mathrm{U}(1)_Y^5$ (`-36 y^5`), $\mathrm{SU}(2)^2 \mathrm{U}(1)_Y^3$ (`+4 y^3 C_{2,2}`), $\mathrm{SU}(3)^2 \mathrm{U}(1)_Y^3$ (`+9 y^3 C_{2,3}`), $\mathrm{SU}(3)^3 \mathrm{U}(1)_Y^2$ (`-9/2 y^2 C_{3,3}`), $\mathrm{SU}(3)^2 \mathrm{SU}(2)^2 \mathrm{U}(1)_Y$ (`-y C_{2,3} C_{2,2}`), **AND the pure non-abelian $\mathrm{SU}(3)^3 \mathrm{SU}(2)^2$ anomaly $+\frac{1}{2} C_{3,3} C_{2,2}$ even at $y = 0$**.
- Adversarial Haar $\mathrm{SU}(5)$ unitary basis-scrambling of $F \mapsto U F U^\dagger$ preserved $I_{10} = -\frac{1}{2} c_5(F)$ to `1.659e-14 < 1e-12` (Guardrail 3 PASS).

---

## 3. Question 3: Could a Further Field Save a Dimension That Falls?

### 3.1 Exact Green–Schwarz ($p$-form) factorization table for $N = 5$

| Even $D$ | Exact $I_{D+2}(F, R)$ for $N = 5$ | Saved by 1 GS $p$-form (full $\mathrm{SU}(5)$)? | Saved by 1 GS $p$-form ($G_{S_h}$ SM)? | Exact obstruction / cancelling $p$-form |
|---:|---|---|---|---|
| **2** | $-\frac{2}{3} p_1(R) - 4 c_2(F)$ | **No** | **No** | Irreducible 4-forms $p_1(R), c_2(\mathrm{SU}(3)), c_2(\mathrm{SU}(2))$ (no degree-2 factors) |
| **4** | **`0`** | *Already anomaly-free* | *Already anomaly-free* | — |
| **6** | $\frac{1}{360}(7 p_1^2 - 4 p_2) - \frac{1}{12} p_1 \operatorname{tr}(F^2) - \frac{1}{12}\operatorname{tr}(F^4) + \frac{1}{8}(\operatorname{tr}(F^2))^2$ | **No** | **No** | Irreducible $-\frac{1}{90} p_2(R)$ (both), plus irreducible $-\frac{1}{12}\operatorname{tr}(F^4)$ ($\mathrm{SU}(5)$) and rank-4/4 bilinear + $-2 y C_{3,3}$ ($G_{S_h}$) |
| **8** | $-\frac{1}{2} c_5(F) = -\frac{1}{10}\operatorname{tr}(F^5) + \frac{1}{12}\operatorname{tr}(F^2)\operatorname{tr}(F^3)$ | **No** | **YES!** | Full $\mathrm{SU}(5)$: irreducible $-\frac{1}{10}\operatorname{tr}(F^5)$. **$G_{S_h}$:** factorizes cleanly as $-\frac{1}{2} c_3(\mathrm{U}(3)) \wedge c_2(\mathrm{U}(2))$ $\implies$ **cancelled by ONE GS 2-form $B_2$** (or dual $B_4$); $\pi_8(\mathrm{SU}(2))$, $\pi_8(\mathrm{SU}(3))$, and $\Omega_9^{\text{Spin}}$ global anomalies also vanish! |
| **10** | $-\frac{1}{3780} p_3(R) + \dots$ ($\operatorname{ch}_{12}(F) = -\frac{1}{90} c_2^3 + \frac{1}{60} c_3^2 - \frac{1}{20} c_2 c_4$) | **No** | **No** | Irreducible pure gravitational $-\frac{1}{3780} p_3(R)$ (even though $\operatorname{ch}_{12}(F)$ is reducible in $\mathrm{SU}(5)$!) |
| **12** | $\frac{1}{48} c_5(F) \wedge \bigl(p_1(R) + 2 c_2(F)\bigr)$ | **YES!** | **YES!** | **Single product $X_{10} \wedge Y_4$ $\implies$ cancelled by ONE GS 2-form $B_2$** ($dH_3 = p_1 + 2 c_2$, $\int B_2 \wedge \frac{1}{48} c_5$, or dual $B_8$)! |
| **16** | $-\frac{1}{2} c_5(F) \wedge Y_8(F, R)$ | **YES!** | **YES!** | **Single product $X_{10} \wedge Y_8$ $\implies$ cancelled by ONE GS 6-form $B_6$** (or dual $B_8$)! |
| **$4m \ge 12$** | $-\frac{1}{2} c_5(F) \wedge Y_{D-8}(F, R)$ | **YES!** | **YES!** | **Single product for EVERY $D = 4m \ge 12$ $\implies$ ONE GS $(D-10)$-form $B_{D-10}$ (or dual $B_8$)!** |

### 3.2 Extra chiral matter fields (completeness check)

- **Gauge-neutral chiral fields** (sterile fermions, self-dual tensors, gravitinos) can never cancel pure gauge anomalies in any fallen dimension (and in $D = 6$, `16` fermions is not divisible by a self-dual 2-form's `28` or a gravitino's `245` on $p_2$).
- **Extra charged chiral fermions:**
  - Adding $\Lambda^{\text{odd}}(\mathbb{C}^5)$ cancels $S_5(F)$ in all $D \equiv 0 \pmod 4$, but destroys chirality (Row 5: $\Lambda^\bullet = \mathbf{16} \oplus \overline{\mathbf{16}}$ is vector-like).
  - For $D = 8$ with full $\mathrm{SU}(5)$, exact SymPy calculation of `(P_5, P_2 P_3)` across all low-dimensional irreps (`5, 5bar, 10, 10bar, 15, 24, 35, 40, 45`) shows **no single irrep** has the ratio $-1/10 : +1/12$ of $\Lambda^{\text{even}}(\mathbb{C}^5)$ (the simplest chiral non-conjugate cancellation requires $\mathbf{\overline{15}} \oplus 33 \times \mathbf{5}$, or $12 \times \mathbf{5}$ plus a GS 2-form $B_2$).

---

## 4. Question 4: Strict Count — What Comes Off and What Goes On `B2071`'s List

Starting from `B2071` Section 3's list (**`14` yes/no choices** + **two whole numbers `{4, 3}`**, with `15` yes/no if *"one version"* is counted):

| Change | Item | Strict effect |
|---|---|---|
| **OFF** | **The whole number `4`** in Row 4 (*"four further dimensions"*) | **−1 whole number** (an unbounded integer choice among $D = 2, 4, 6, 8, \dots$ is removed; only **`3`** remains!) |
| **STAYS** | Row 4's `1` yes/no choice (*"there are further dimensions with a hand / product operator"*) | `0` change (already forces $D > 0$ and $D$ even, since odd dimensions have no chiral hand $\Gamma_{D+1}$) |
| **ON** | **`+1` yes/no choice: "no further (Green–Schwarz / anomaly-cancelling) field"** | **`+1` yes/no choice** — strictly required by Question 3 to rule out $D = 12, 16, 20, \dots$ (under $\mathrm{SU}(5)$) and **also $D = 8$** (under $G_{S_h}$, `B2074`)! |

**Strict bottom line:**
- **Takes off:** the **whole number `4`** (leaving only `{3}`).
- **Puts on:** **`+1` yes/no choice** (*"no further cancelling / Green–Schwarz field"*, turning `14` yes/no + `{4, 3}` into **`15` yes/no + `{3}`** — or **`14` yes/no + `{3}`** only if *"no fields beyond the forms and the gauge field"* is treated as already carried by `B2071`'s premise *"nothing else"*). Trading an unbounded whole number `4` for at most one binary choice *"no further field"* is a genuine, non-trivial reduction.

---

## 5. Pre-Registered Expectations Scorecard (`2aa41af81`)

| Expectation | Pre-registered prediction | Computed result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | For $N = 5$, unique $D = 4$; for all $N$: none at $D \equiv 2 \pmod 4$, all $D \equiv 0 \pmod 4$ for even $N$ and $N = 1$, and $D \in \{4, 8, \dots, 2N - 6\}$ for odd $N \ge 3$ | Exact Method A == Method B verification across all `80` `(N, D)` pairs ($N = 1 \dots 10$, $D = 2 \dots 16$): zero exceptions | **PASS** |
| **E2 (Q2)** | Half-turn group $G_{S_h} = S(\mathrm{U}(3)\times\mathrm{U}(2))$ leaves $D = 4$ strictly unique; $D = 8$ still fails even at $y = 0$ via $\mathrm{SU}(3)^3 \mathrm{SU}(2)^2$ | Exact symbolic SM check confirms unique $D = 4$, exhibits all 6 nonzero $D = 8$ anomaly terms including $+\frac{1}{2} C_{3,3} C_{2,2}$ at $y = 0$; Haar scrambling error `1.659e-14` | **PASS** |
| **E3 (Q3)** | GS fails for $D \equiv 2 \pmod 4$ and for $D = 8$ ($\mathrm{SU}(5)$); **GS succeeds** for $D = 12, 16, \dots$ (full $\mathrm{SU}(5)$) and **also for $D = 8$ ($G_{S_h}$)** | Exact symbolic identities proved: $I_{14} = \frac{1}{48} c_5 (p_1 + 2 c_2)$, $I_{18} = -\frac{1}{2} c_5 Y_8$, $I_{10}|_{G_{S_h}} = -\frac{1}{2} c_3(\mathrm{U}(3)) c_2(\mathrm{U}(2))$. *(Refined $D=10$: $\operatorname{ch}_{12}(F)$ is reducible in $\mathrm{SU}(5)$, so irreducible $-\frac{1}{3780} p_3(R)$ is the obstruction.)* | **PASS** *(sharpened at $D=10$)* |
| **E4 (Q4)** | Takes off whole number `4`; puts on `+1` yes/no ("no further GS field"), giving `15` yes/no + `{3}` (or `14` + `{3}` if already implicit) | Confirmed by strict accounting | **PASS** |
| **E5 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
