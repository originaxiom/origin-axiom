# Card M123 (Blind, P-926, P-928, 0 of 19): A Split That No Place Feels

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `96052661c` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Only `B2086/FINDINGS.md` was read (as explicitly permitted by `M123`); `B2086/a_sign_no_place_feels.py` and main's sealed answer (`5aa2ae81...`) were NOT read.
- **Verification script & outputs:**
  - [m123_split_no_place_feels.py](m123_split_no_place_feels.py)
  - [m123_split_no_place_feels_run.json](m123_split_no_place_feels_run.json)
  - [m123_histories_by_split_and_higgs.plate-data.json](m123_histories_by_split_and_higgs.plate-data.json) (`seat_data_problems == []`)
  - [m123_ceiling_comparison_of_19.plate-data.json](m123_ceiling_comparison_of_19.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers (All of It, Wanted or Not)

Let $X_1(H)$ be a closed odd history with **no axis** ($n = 1$), monodromy $M_H \in \mathrm{GL}(2, \mathbb{Z})$ ($\det M_H = -1$, trace $t = \operatorname{tr}(M_H) \ge 1$), and orbifold fundamental group
$$\pi_1^{\text{orb}}(X_1(H)) \;=\; \bigl\langle A, B, T \;\big|\; T A T^{-1} = \phi_H(A),\;\; T B T^{-1} = \phi_H(B),\;\; T^2 = 1 \bigr\rangle.$$

1. **Question 1 — Commuting flat $\mathrm{SU}(5)$ fields on $X_1(H)$, what the two special points feel, and which subgroup is felt there:**
   - A commuting flat $\mathrm{SU}(5)$ field $\rho : \pi_1^{\text{orb}}(X_1(H)) \to T_{\mathrm{SU}(5)}$ is a completely independent pair:
     1. **Along the run ($\tau = \rho(T)$):** $\tau^2 = I_5$, $\det \tau = 1$ $\implies$ **3 conjugacy classes**: `5 + 0` ($\tau = I_5$), `3 + 2` ($\tau = \operatorname{diag}(+,+,+,-,-)$), and `1 + 4` ($\tau = \operatorname{diag}(+,-,-,-,-)$).
     2. **On the two records ($(a, b) = (\rho(A), \rho(B))$):** Because $a, b, \tau$ commute, $(a, b)$ is any homomorphism from the finite abelian group
        $$G_H \;:=\; \operatorname{coker}(M_H - I_2) \;\cong\; \mathbb{Z}_{d_1} \times \mathbb{Z}_{d_2} \qquad \bigl(|G_H| = d_1 d_2 = |\det(M_H - I_2)| = |t|,\; d_1 \mid d_2\bigr)$$
        into $T_{\mathrm{SU}(5)}$ — i.e., five characters $\chi_1, \dots, \chi_5 \in \widehat{G}_H$ with $\prod_{j=1}^5 \chi_j = 1$.
   - **What the two special points $p_0, p_1$ feel & which subgroup is felt there:** Because the field is abelian, $\rho([A, B]) = a b a^{-1} b^{-1} = I_5$. Therefore **both** special points $p_0$ (stabilizer $\langle T \rangle$) and $p_1$ (stabilizer $\langle [A, B]\, T \rangle$) feel the **exact same element $\tau$**, and feel **nothing at all of $(a, b)$** (while every smooth point has trivial stabilizer and feels $I_5$). Hence the subgroup of $\mathrm{SU}(5)$ felt at $p_0$ and $p_1$ is $Z_{\mathrm{SU}(5)}(\tau)$:
     - $\tau = I_5$ (`5 + 0`): **full $\mathrm{SU}(5)$** at every place on $X_1(H)$, including $p_0, p_1$;
     - $\tau = \operatorname{diag}(+,+,+,-,-)$ (`3 + 2`): **$S(\mathrm{U}(3) \times \mathrm{U}(2))$** at $p_0, p_1$;
     - $\tau = \operatorname{diag}(+,-,-,-,-)$ (`1 + 4`): **$S(\mathrm{U}(1) \times \mathrm{U}(4))$** at $p_0, p_1$.

2. **Question 2 — Is there one that parts the five into `3 + 2` and is felt at no place at all? On which histories?**
   - **YES:** Set $\tau = I_5$ (felt at **no place at all** — full $\mathrm{SU}(5)$ at every smooth point and at both $p_0, p_1$, with zero strands!) and choose five record characters $(\alpha, \alpha, \alpha, \beta, \beta)$ in $\widehat{G}_H$ with $\alpha \neq \beta$ and $\alpha^3 \beta^2 = 1$.
   - **Exact bijection:** $\eta := (\alpha\beta)^{-1} \in \widehat{G}_H \longleftrightarrow (\alpha, \beta) = (\eta^2, \eta^{-3})$, with $\alpha \neq \beta \iff \eta^5 \neq 1$ (verified by brute-force enumeration with `0` mismatches across all `72` cyclic histories for $N \le 9$).
   - **Exact classification of histories:** A placeless `3 + 2` split exists on $X_1(H)$ **if and only if**
     $$\exp\bigl(\operatorname{coker}(M_H - I_2)\bigr) \;\nmid\; 5 \qquad \bigl(\text{giving } |G_H| - |G_H[5]| \text{ ordered splits per } 3+2 \text{ partition}\bigr).$$
     - Across **all `218` cyclic closed odd histories up to $N = 11$ adds**, **only TWO fail**: the single tick **`LP`** ($N = 1, t = 1, G = 0$) and **`L^5 P`** ($N = 5, t = 5, G = \mathbb{Z}_5$). (In general, it fails precisely when $|t| = 1$, $|t| = 5$, or $G_H \cong \mathbb{Z}_5 \times \mathbb{Z}_5$.)
     - **Every other closed odd history works** (`216 / 218` for $N \le 11$), starting with `L^2 P` ($t=2$), `L^3 P` ($t=3$), `(LP)^3` ($t=4$, $G = \mathbb{Z}_2^2$), `L^2 P L P L P` ($t=6$, $G = \mathbb{Z}_6$), and the **very first hyperbolic closed odd history `(LP)^5`** ($N = 5, t = 11, G = \mathbb{Z}_{11}$, `10` splits)!

3. **Question 3 — What stands of matter (forms and forms with a direction) and of a scalar five (function vs 1-form):**
   - **Universal Fox-Jacobian theorem:** For **every** closed odd history $H$ (odd number of $P$'s) and **every** abelian character $\chi \in \widehat{G}_H$, the $2 \times 2$ Fox Jacobian satisfies $\det(J_H(\chi)) = (-1)^k = -1$ (verified across all `72` histories $N \le 9$ and all `1,899` `(H, \chi)` pairs: `max det err = 1.28e-13`, `max eig err from {+1, -1} = 1.84e-13`, **`nonzero_b1_count = 0`**!). Consequently, for every nontrivial $\chi \neq 1$ (with $\tau = +1$):
     $$b_0(X_1; L_\chi) = 0, \qquad b_1(X_1; L_\chi) = 0, \qquad b_2(X_1; L_\chi) = 1, \qquad b_3(X_1; L_\chi) = 0.$$
   - **Matter as forms ($\Omega^\bullet(X_1; \Lambda^{\text{even}}(\mathbf{5})_\rho)$):** On **both** sides of the split ($\nu^c, Q, u^c, e^c, d^c, L$), **exact `1` pure Left-handed mode (`0` Right, zero vector-like pairs!)** stands for every SM multiplet — **one complete generation per single copy (no `B2074` matter doubling!)**. Multiplets with $\chi = 1$ stand as **constant 0-forms** ($b_0 = 1$); multiplets with $\chi \neq 1$ stand as **non-constant harmonic 2-forms** ($b_2 = 1$).
   - **Matter as forms with a direction ($\Omega^\bullet(X_1; TX_1 \otimes \Lambda^{\text{even}}(\mathbf{5})_\rho)$):** Because $\rho(T) = \rho(m T) = I_5$, every SM multiplet on both sides has exact net hand **`-3`** (`3` net Right-handed modes = three net generations!). On flat `(LP)^3` (Hantzsche–Wendt $\mathbb{E}^3$), direct computation confirms **exact purity `(0 L, 3 R)`** for all 4 characters in $\widehat{G}_{(LP)^3} = \mathbb{Z}_2^2$, with degree split **`(0, 3, 0, 0)`** (`3` one-forms) for $\chi = 1$ vs **`(0, 2, 0, 1)`** (`2` one-forms + `1` three-form) for $\chi \neq 1$.
   - **Scalar five as a 0-form function ($\Omega^0(X_1; \mathbf{5}_\rho)$):**
     - **$\operatorname{ord}(\eta) = 3$** ($\alpha = \eta^2 \neq 1, \beta = \eta^{-3} = 1$, exists iff **$3 \mid |t|$**): **`0` triplet, `1` doublet** — **natural doublet–triplet splitting!** (First hyperbolic examples: `[1,1,1,1,3]` [$N=7, t=21$] and `[1,1,1,2,2]` [$N=7, t=24$].)
     - **$\operatorname{ord}(\eta) = 2$** ($\alpha = 1, \beta = -1$, exists iff $2 \mid |t|$): **`1` triplet, `0` doublet** — **wrong way round** (keeps the triplet, kills the Higgs doublet!).
     - **$\operatorname{ord}(\eta) \notin \{2, 3\}$:** **`0` triplet, `0` doublet** — nothing stands!
   - **Scalar five as a 1-form ($\Omega^1(X_1; \mathbf{5}_\rho)$):** **`0` triplet, `0` doublet on EVERY closed odd history** ($b_1(X_1; L_\chi) = 0$ universally!).

4. **Question 4 — Where anomaly cancellation is asked, and whether the placeless field changes what is asked (in $D = 4$ or other even $D$):**
   - **Where asked:** Locally at the **two special points $p_0, p_1$** (no bulk perturbative anomaly in odd dimension $D + 3$, no strands without $h$), and globally on the $D$-dimensional effective unbroken group $G_{\text{unb}} = S(\mathrm{U}(3) \times \mathrm{U}(2))$.
   - **Does it change what is asked?**
     - **Perturbatively (no Green–Schwarz field): NO — neither in $D = 4$ nor in any other even $D$!** Because $\tau = I_5$, both $p_0$ and $p_1$ feel **full unbroken $\mathrm{SU}(5)$** (giving exact localized polynomial $\frac{1}{2} I_{D+2}^{\mathrm{SU}(5)}(F, R)$) and all 16 states stand with the same hand (`A_{Y^3} = A_{SU(3)^3} = 0`, whereas $\tau = 3+2$ on $T$ fails with `A_{Y^3} = -96, A_{SU(3)^3} = +24`). Thus **$D = 4$ remains strictly unique** for $\Lambda^{\text{even}}(\mathbf{5})$.
     - **With a Green–Schwarz $p$-form (`M109` / `B2075`):** In **$D = 8$**, the placeless field is **stricter** than `B2074`'s half-turn $h$: although the global 8D SM anomaly factorizes, the localized anomaly at $p_0, p_1$ is the **irreducible** full $\mathrm{SU}(5)$ $-\frac{1}{4} c_5(F) = -\frac{1}{20}\operatorname{Tr}(F^5) + \dots$ (`err = 1.42e-14`), **shutting the $D = 8$ Green–Schwarz loophole**! ($D = 12, 16, \dots$ remain GS-factorizable.)

5. **Question 5 — How many of the nineteen could come out under both rules, and what is lost beside the half-turn:**

   | Setup | Every gauge-invariant term (incl. non-local Wilson loops or EWSB $H^\dagger F^2 H$) | Every **local** term (bulk + $p_0, p_1$, before EWSB, no Wilson loops) | **Lowest terms alone** (no extra point/higher terms) |
   |---|---:|---:|---:|
   | `B2086` half-turn $h$ (`3` free copies) | `0` | `0` | `0` *(or `2` [`1` w/ running] if strand terms set to 0)* |
   | `B2086` plain $\mathrm{SU}(5)$ + $\mathbf{24}$ | `0` | `0` *(because of $\mathbf{24}$)* | `5` (`4` with running) |
   | **`M123` placeless split (`3` free copies, $\operatorname{ord}(\eta) = 3$)** | **`0`** | **`2` (`1` with running)** | **`5` (`4` with running)** |
   | **`M123` placeless split (`3` waves + `B2084`'s 11 inputs)** | **`0`** | **`2` (`1` with running)** | **`13` (`12` with running)** |

   - **Why `2` (`1` with running) under every LOCAL term (before EWSB):** Because every local point (bulk and $p_0, p_1$) feels full $\mathrm{SU}(5)$ and unbroken gauge zero modes have constant profile $D_m A_\mu = 0$, local gauge-kinetic terms have rank **`1`** on $(g_3^{-2}, g_2^{-2}, g_1^{-2})$, fixing **`2` gauge relations** ($\alpha_1 = \alpha_2 = \alpha_3$; `1` with running). Meanwhile, all `3` $d = e$ mass relations are **lost** under every local term because at $\operatorname{ord}(\eta) = 3$, $L, e^c$ are constant 0-forms while $Q, d^c$ are non-constant harmonic 2-forms (so $\mathrm{SU}(5)$-invariant localized Yukawas at $p_0, p_1$ and bulk derivative terms give distinct overlap factors, rank `2` per entry), and $\theta$ is lost at $p_0, p_1$.
   - **Why `0` if non-local Wilson loops (or EWSB $H^\dagger F^2 H$) are included in "every term":** The three non-local Wilson-loop operators $\operatorname{Tr}(F^2)$, $\operatorname{Re}\operatorname{Tr}(W_A F^2)$, and $|\operatorname{Tr}(W_A F)|^2$ have **exact rank `3`** on $(g_3^{-2}, g_2^{-2}, g_1^{-2})$ (and likewise $\operatorname{Tr}(F^2)$, $H^\dagger F^2 H$, $(H^\dagger F H)^2$ after EWSB have exact rank `3`).
   - **Why `5` (`4` with running) [and `13` (`12` with running) with `B2084`] under the lowest terms alone:** At $\operatorname{ord}(\eta) = 3$, `B2074`'s matter doubling is gone, the Higgs doublet stands as a constant 0-form, and in the `B2083` bilinear $\frac{1}{2}\operatorname{Tr}((f_1 - i\vec{v}_1\cdot\vec{\sigma})(f_2 + i\vec{v}_2\cdot\vec{\sigma})) = f_1 f_2 + \vec{v}_1\cdot\vec{v}_2$, normalized bulk $L^2$ overlaps match ($\int |\psi_Q|^2 = \int |\psi_L|^2 = 1$), restoring all `3` $d = e$ relations (`2 + 3 = 5` for 3 free copies, matching plain $\mathrm{SU}(5)$ without a $\mathbf{24}$; and `12 + 1 = 13` with `B2084`'s 11 inputs since $d$ and $e$ share one overall coupling $y_{de}$ instead of two).
   - **What is lost beside the half-turn:**
     1. **Histories lost:** The single tick **`LP`** ($t = 1$) and **`L^5 P`** ($t = 5$, and any $\exp(G_H) \mid 5$ history) are lost; requiring a standing 0-form Higgs doublet ($3 \mid |t|$) further loses `(LP)^3`, `(LP)^5`, `(L^2 P)^3`, and every $3 \nmid |t|$ history (first hyperbolic survivors appear only at $N = 7$: `[1,1,1,1,3]` and `[1,1,1,2,2]`).
     2. **Split uniqueness lost:** Unlike the single canonical involution $h$ (only `3+2` vs `1+4`), $(a, b) \in \operatorname{Hom}(G_H, T_{\mathrm{SU}(5)})$ allows **any** partition (`1+4`, `2+2+1`, `1^5`, etc.) and any $\eta \in \widehat{G}_H$ with $\eta^5 \neq 1$ — nothing selects `3 + 2` or $\operatorname{ord}(\eta) = 3$.
     3. **Uniform 0-form standing matter lost:** Twisted SM multiplets ($\chi \neq 1$) stand as non-constant harmonic 2-forms rather than constant 0-forms (allowing $\mathrm{SU}(5)$-invariant point/derivative terms to split $d \neq e$).
     4. **`B2074`'s $D = 8$ Green–Schwarz loophole is lost** (shut by irreducible full $\mathrm{SU}(5)$ at $p_0, p_1$).

---

## 1. History Census ($N \le 11$) & Exact Fox-Jacobian Verification ($N \le 9$)

| Adds $N$ | Cyclic histories | Placeless `3+2` ($\exp(G_H) \nmid 5$) | Also 0-form Higgs ($3 \mid |t|$) | Hyperbolic total | Hyperbolic + `3+2` | Hyperbolic + 0-form Higgs |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | **0** (`LP` fails) | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 0 | 0 | 0 | 0 |
| 3 | 2 | 2 | 1 (`L^3 P`) | 0 | 0 | 0 |
| 4 | 2 | 2 | 1 (`L^2 P L P L P`) | 0 | 0 | 0 |
| 5 | 4 | **3** (`L^5 P` fails) | 0 | 1 (`(LP)^5`) | 1 | 0 |
| 6 | 6 | 6 | 3 | 2 | 2 | 0 |
| 7 | 10 | 10 | 5 | 5 | 5 | **2** (`(1,1,1,1,3), (1,1,1,2,2)`) |
| 8 | 16 | 16 | 4 | 10 | 10 | 2 |
| 9 | 30 | 30 | 12 | 23 | 23 | 8 |
| 10 | 52 | 52 | 18 | 44 | 44 | 15 |
| 11 | 94 | 94 | 31 | 85 | 85 | 26 |
| **$\le 11$** | **218** | **216** (`LP, L^5 P` fail) | **75** | **170** | **170** | **53** |

- **Fox verification across all `72` histories ($N \le 9$) and all `1,899` `(H, \chi)` pairs:** `bijection_mismatches = 0`, `max |det J_H(chi) + 1| = 1.28e-13`, `max |eig(J_H(chi)) - {+1, -1}| = 1.84e-13`, **`nonzero_b1_count = 0`**!

---

## 2. Standing Form Degrees by $\operatorname{ord}(\eta)$ & Twisted `TX_1` on `(LP)^3`

| $\operatorname{ord}(\eta)$ | Fermion degrees $(\nu^c, Q, u^c, e^c, d^c, L)$ (`0`-form vs `2`-form) | Scalar `5` as 0-form (`3_alpha`, `2_beta`) | Scalar `5` as 1-form (`3_alpha`, `2_beta`) |
|---:|---|---|---|
| `2` | `(0, 2, 0, 0, 0, 2)` | `(1, 0)` *(wrong way round!)* | `(0, 0)` |
| **`3`** | **`(0, 2, 2, 0, 2, 0)`** | **`(0, 1)` *(doublet–triplet splitting!)* ** | `(0, 0)` |
| `4` | `(0, 2, 0, 2, 2, 2)` | `(0, 0)` | `(0, 0)` |
| `6` | `(0, 2, 2, 0, 2, 2)` | `(0, 0)` | `(0, 0)` |
| `7, 11, 15, ...` | `(0, 2, 2, 2, 2, 2)` | `(0, 0)` | `(0, 0)` |

- **Flat `(LP)^3` twisted $TX_1 \otimes \Omega^\bullet(X_1; L_\chi)$:** `chi = (+1,+1)` gives `betti = [0, 3, 0, 0]` (`0 L, 3 R`); all three nontrivial characters `(+1,-1), (-1,+1), (-1,-1)` give **`betti = [0, 2, 0, 1]`** (`0 L, 3 R`, still pure, with `2` one-forms + `1` three-form!).

---

## 3. Pre-Registered Expectations Scorecard (`96052661c`)

| Expectation | Pre-registered prediction | Verified result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $\rho = (a, b, \tau)$ splits into $\tau \in \{I_5, 3+2, 1+4\}$ and $(a, b) \in \operatorname{Hom}(G_H, T_{\mathrm{SU}(5)})$ ($|G_H| = |t|$); both $p_0, p_1$ feel $\tau$ alone (and subgroup $Z_{\mathrm{SU}(5)}(\tau)$) | Confirmed across all `72` histories ($N \le 9$) and `218` ($N \le 11$) | **PASS** |
| **E2 (Q2)** | Placeless `3+2` ($\tau = I_5$, $\alpha = \eta^2, \beta = \eta^{-3}$, $\eta^5 \neq 1$) exists iff $\exp(G_H) \nmid 5$ (`|G_H| - |G_H[5]|` splits) | Brute-force bijection verified with `0` mismatches (`N \le 9`); only `LP` and `L^5 P` fail out of `218` ($N \le 11$); first hyp = `(LP)^5` | **PASS** |
| **E3 (Q3)** | $\det J_H(\chi) = -1 \implies b_1 = 0$ always, `(0,0,1,0)` for $\chi \neq 1$; pure `1` Left gen (forms), `-3` net (forms w/ dir, `(0,2,0,1)` on `(LP)^3`); 0-form Higgs doublet only at $\operatorname{ord}(\eta)=3$, 1-form Higgs always `0` | Verified across all `1,899` `(H, \chi)` pairs (`0` exceptions, `err <= 1.84e-13`) and exact `(LP)^3` check | **PASS** |
| **E4 (Q4)** | Asked at $p_0, p_1$ (full $\mathrm{SU}(5)$) and globally ($S(\mathrm{U}(3)\times\mathrm{U}(2))$); unchanged perturbatively (`D=4` unique); shuts `B2074`'s $D=8$ GS loophole | Confirmed (`tau=I_5` gives `A=0` vs `tau=3+2` gives `-96, +24`; $D=8$ single-trace $-\frac{1}{10}\operatorname{Tr}(F^5)$ err `1.42e-14`) | **PASS** |
| **E5 (Q5)** | Every local term: `2` (`1` w/ running); incl. non-local Wilson loops/EWSB: `0`; lowest terms alone: `5` (`4` w/ running) for 3 free copies (`ord 3`) and `13` (`12` w/ running) with `B2084` | Exact matrix ranks confirmed (`rank_local=1`, `rank_wilson=3`, `rank_ewsb=3`, `rank_yd_ye_p0=2`); first hyp `3 | |t|` found at $N=7$ | **PASS** |
| **E6 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
