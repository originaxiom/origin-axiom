# Card M119 (Blind, P-924, 0 of 19): Matter With Its Spin in All $D+3$ Directions and the History's Own Spin

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `47c594c55` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`1da287bb...`) and `agy-002`'s page were NOT read.
- **Verification script & outputs:**
  - [m119_spin_in_all_directions.py](m119_spin_in_all_directions.py)
  - [m119_spin_in_all_directions_run.json](m119_spin_in_all_directions_run.json)
  - [m119_hands_by_axis_order_and_phase.plate-data.json](m119_hands_by_axis_order_and_phase.plate-data.json) (`seat_data_problems == []`)
  - [m119_kk_spectrum_equivalence_S3.plate-data.json](m119_kk_spectrum_equivalence_S3.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers

Let $X_n$ be a closed odd history with axis order $n \ge 1$ ($n = 1$: no axis; $T^{2n} = 1$), orientation double cover $\widetilde{X}_n$, and $D$ further dimensions with signature $(+, -, \dots, -)$ ($D$ even, so $D + 3$ is odd). Under $\mathrm{Spin}(1, D-1) \times \mathrm{Spin}(3) \subset \mathrm{Spin}(1, D+2)$, the irreducible $(D+3)$-dimensional Dirac spinor splits as $S_{D+3} \cong S_D \otimes S_3^{(1)}$ ($S_D = S_D^+ \oplus S_D^-$). Carrying besides the history's own spin $S_3^{(2)}$ with the 3D Levi-Civita spin connection (and $\Lambda^{\text{even}}(\mathbb{C}^5)$ for its index) gives
$$\mathcal{E} \;=\; S_{D+3} \otimes S_3^{(2)} \otimes \Lambda^{\text{even}}(\mathbb{C}^5) \;\cong\; S_D \otimes \bigl(S_3^{(1)} \otimes S_3^{(2)}\bigr) \otimes \Lambda^{\text{even}}(\mathbb{C}^5),$$
with twisted Dirac operator $\not{D}_{D+3}^{\text{tw}} = \not{D}_D \otimes I_4 + \Gamma_*^{(D)} \otimes \not{D}_3^{\text{tw}}$ (where $\Gamma^\mu = \gamma^\mu \otimes I_2$, $\Gamma^{D-1+a} = \Gamma_*^{(D)} \otimes i\sigma^a$).

1. **Question 1 — What can carry $\mathcal{E}$ over the closing, what is free to choose there, and what each choice changes:**
   - **What carries it over the closing:** The **$\mathrm{O}(3)$ frame bundle of $X_n$ itself** (paired with $\Gamma_*^{(D)}$ on $S_D$). Because $S_3^{(1)} \otimes S_3^{(2)} \cong \mathbf{1} \oplus \mathbf{3}$ has **integer spin**, every spin double-cover sign $(-I_2)$ cancels identically in pairs:
     $$(-I_2) \otimes (-I_2) = +I_4$$
     around the bounding meridian $m = [A, B]$, around the axis closing $T^{2n} = 1$ ($(\widetilde{u}_g \otimes \widetilde{u}_g)^{2n} = +I_4$), and even around the half-turn $h$'s bulk cone circles $c_j^2 = 1$ (`(i\sigma_j ⊗ i\sigma_j)^2 = +I_4`). **No spin structure, no $\mathrm{Pin}^\pm$ or $\mathrm{Pin}^c$ structure, and no auxiliary $\mathrm{SU}(2)$ doublet is required** (unlike `M111`'s single spinor).
   - **Unique closing lift:** Because $D + 3$ is odd, the volume element $\Gamma^0 \cdots \Gamma^{D+2} = c I$ ($|c| = 1$) is a scalar on $S_{D+3}$, which an orientation-reversing closing $\mathcal{R}_T = I_D \oplus R_T$ ($\det R_T = -1$) would flip to $-c I$ under any commuting lift — impossible. Exhaustive SVD nullspace checks confirm **`0`** commuting lifts and a **unique** (`1`-dimensional) anti-commuting lift preserving $\not{D}_{D+3}^{\text{tw}} \Psi = 0$:
     $$U_{\text{tot}}(T) \;=\; \lambda\,\bigl(\Gamma_*^{(D)} \otimes \widetilde{u}_T \otimes \widetilde{u}_T\bigr), \qquad \widetilde{R}_T := -R_T \in \mathrm{SO}(3), \qquad \lambda^{2n} = +1.$$
     (The $\mathbf{3} \to \mathbf{3}$ curl block of $\not{D}_3^{\text{tw}}$ also rigidly locks the $\mathbf{1}$ and $\mathbf{3}$ signs equal; anti-linear lifts are blocked by the complex representation $\Lambda^{\text{even}}(\mathbb{C}^5)$.)
   - **What is free to choose & what each choice changes** (with trivial holonomy on the five and the same 3D spin connection on both factors):
     - **Sole free choice:** One **$2n$-th root of unity $\lambda \in \mu_{2n} = \{e^{i\pi k/n} : k = 0, \dots, 2n-1\}$** (`2` choices $\pm 1$ with no axis $n = 1$; `2n` choices with an axis of order $n \ge 2$). *(Choosing $\mathrm{Pin}^- \otimes \mathrm{Pin}^-$ or $\mathrm{Pin}^+ \otimes \mathrm{Pin}^+$ both yield $\lambda = \pm 1$ with $U^2 = +I$; mixing opposite Pin types $\mathrm{Pin}^+ \otimes \mathrm{Pin}^-$ yields $\lambda = \pm i$ with $U^2 = -I$, which fails to close at odd $n$ and closes at even $n$ only to kill both hands.)*
     - **$\lambda = +1$** (`1` choice): keeps the **Left** hand in $D$ dimensions (`1 L, 0 R`).
     - **$\lambda = -1$** (`1` choice): keeps the **Right** hand in $D$ dimensions (`0 L, 1 R`).
     - **$\lambda \neq \pm 1$** (`2n - 2` choices at $n \ge 2$): puts nontrivial holonomy $\lambda^2 \neq 1$ around the axis $U = T^2$ and **kills BOTH hands (`0 L, 0 R` — empty matter!)**.
     - *(If a flat $\mathrm{SU}(5)$ holonomy $T_5$ on the five is also turned on, state $a \in \Lambda^{\text{even}}(\mathbb{C}^5)$ with eigenvalue $\mu_a$ sees $\lambda_{\text{eff}} = \lambda \mu_a$ — identical to `B2071`; if the two 3D spin structures were twisted apart by a nontrivial $\eta \in H^1(\widetilde{X}_n; \mathbb{Z}_2)$ where it exists, $H^0(\widetilde{X}_n; L_\eta) = 0$ would likewise kill the standing mode.)*

2. **Question 2 — What stands, and of which hand in the $D$ dimensions:**
   - On $\widetilde{X}_n$, $(\not{D}_3^{\text{tw}})^2 = \Delta_0 \oplus \Delta_2$ (exact Hodge–de Rham Laplacian on $\Omega^0 \oplus \Omega^2$). On every closed odd history ($b_0 = 1, b_1 = b_2 = 0, b_3 = 1$ on $\widetilde{X}_n$), the unique harmonic mode is the parallel $\mathrm{SU}(2)$-singlet $\epsilon \in \Lambda^2 S_3 = \mathbf{1}$ (equivalently $I_2 \in \operatorname{End}(S_3)$), on which $(\widetilde{u}_T \otimes \widetilde{u}_T)\epsilon = \det(\widetilde{u}_T)\epsilon = +\epsilon$.
   - Hence $U_{\text{tot}}(T)$ acts on $S_D \otimes \epsilon$ as $+\lambda$ on $S_D^+$ and $-\lambda$ on $S_D^-$, giving in **every even $D$**:
     - **$\lambda = +1$:** exact **`1` Left-handed Weyl spinor** $S_D^+ \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ (`0` Right-handed).
     - **$\lambda = -1$:** exact **`1` Right-handed Weyl spinor** $S_D^- \otimes \Lambda^{\text{even}}(\mathbb{C}^5)$ (`0` Left-handed).
     - **$\lambda \neq \pm 1$ ($n \ge 2$):** **nothing stands (`0` Left, `0` Right)**.
   - Independently verified by the exact Atiyah–Bott–Segal–Singer special-point index: each special point $p_0, p_1$ contributes $+\frac{1}{2}$ ($\lambda = +1$), $-\frac{1}{2}$ ($\lambda = -1$), or $0$ ($\lambda \neq \pm 1$), and because $(-I_2) \otimes (-I_2) = +I_4$ on $[A, B]$, the two special points **align and add** (`+1/2 + 1/2 = +1`, `-1/2 - 1/2 = -1`, `0 + 0 = 0`, matching to `<= 1.73e-15` across $n = 1 \dots 6$).

3. **Question 3 — What is left to put in about the hand, and whether the matter can have a mass of its own in all $D + 3$ dimensions:**
   - **What is left to put in about the hand:**
     - **Form parity being tied to $D$-dimensional chirality (`B2071` Row 3's *"one half of them, the hand by the parity, and not both"*) is NO LONGER PUT IN** — it is **forced** by the uniqueness of $U_{\text{tot}}(T) = \lambda(\Gamma_*^{(D)} \otimes \widetilde{u}_T \otimes \widetilde{u}_T)$ in odd dimension $D + 3$.
     - **At $n = 1$ (no axis):** **Nothing structural** is left to put in about single-handedness — ONLY the conventional Left-vs-Right label $\lambda \in \{+1, -1\}$.
     - **At $n \ge 2$ (axis of order $n$):** Only the non-emptiness / trivial-axis-holonomy condition $\lambda^2 = +1$ ($\lambda \in \{+1, -1\}$ out of $\mu_{2n}$) remains so matter is not extinguished, plus the conventional $\pm 1$ label.
     - *(Strict accounting note: what replaces "forms + hand by parity" is specifying the irreducible $(D+3)$-dimensional spinor $S_{D+3}$ tensored with the history's own spin $S_3$; doubling to $S_{D+3}^+ \oplus S_{D+3}^-$ would destroy chirality to `(1 L, 1 R)`.)*
   - **Can the matter have a mass of its own in all $D + 3$ dimensions?**
     - **Dirac mass $m \bar\Psi \Psi$ — NO, STRICTLY FORBIDDEN ($m = 0$) in EVERY even $D$!** Because $U_{\text{tot}}(T)^\dagger \Gamma^0 U_{\text{tot}}(T) = -\Gamma^0$ and $U_{\text{tot}}(T)$ anti-commutes with $\not{D}_{D+3}^{\text{tw}}$, the kinetic term $\bar\Psi i \not{D}_{D+3}^{\text{tw}} \Psi$ is **$T$-even** (`+1`), whereas the unique $\mathrm{Spin}(1, D+2) \times \mathrm{Spin}(3)$-invariant Dirac mass bilinear $\bar\Psi \Psi$ is **$T$-odd** (`-1`) — equivalently, $T$ maps $(i\not{D}_{D+3}^{\text{tw}} - m)\Psi = 0$ to $(i\not{D}_{D+3}^{\text{tw}} + m)\Psi = 0$, forcing $m = 0$.
     - **Majorana mass $\Psi^T (C_{D+3} \otimes \epsilon) \Psi$ (bonus check across $D = 2, 4, 6, 8$):** Forbidden on all 15 charged states ($\mathbf{10} \oplus \overline{\mathbf{5}}$) by $\mathrm{SU}(5)$ in every $D$. On the gauge-singlet $\mathbf{1} = \Lambda^0$ ($\nu^c$), explicit construction of $C_{D+3} \otimes \epsilon$ shows that for Grassmann-odd fermions at $\lambda = \pm 1$, it is **forbidden** in $D = 2, 6, 8$ (either $T$-odd or symmetric), and **ALLOWED ONLY in $D \equiv 4 \pmod 8$ (specifically $D = 4$, $D+3 = 7$)**, where $C_7 \otimes \epsilon$ is both antisymmetric and $T$-even — descending on the zero mode $S_4^+ \otimes \mathbf{1}$ to the exact 4D Majorana mass $\psi_L^T C_4 \psi_L$ of $\nu^c$!

4. **Question 4 — Is it the matter of `B2071`, or another?**
   - **IT IS LITERALLY THE EXACT MATTER OF `B2071` — NOT ANOTHER!**
   - The explicit unitary Dirac–Kähler isomorphism $\Phi = (\Phi_{\text{even}}, \Phi_{\text{odd}}) : S_D \otimes (S_3^{(1)} \otimes S_3^{(2)}) \xrightarrow{\sim} (S_D^+ \otimes \Omega^{\text{even}}) \oplus (S_D^- \otimes \Omega^{\text{odd}})$ intertwines **BOTH**:
     - the closing operator $U_{\text{tot}}(T)$ with $\lambda \cdot (I_{S_D} \otimes T^*_{\text{forms}})$ (`max err = 8.58e-14` across 10 random Haar $\mathrm{O}(3)$ reflections), AND
     - the full $(D+3)$-dimensional twisted Dirac operator $\not{D}_{D+3}^{\text{tw}}$ with `B2071`'s $\not{D}_D \pm (d + d^*)$ — not only on flat $T^3$ (`max err = 3.79e-15`), and not only on zero modes, but across the **entire massive Kaluza–Klein tower on curved round $S^3$** with nonzero Levi-Civita spin connection and curvature (`max operator err = 4.75e-15`, `max Laplacian eigenvalue err = 2.13e-14` across $j = 0, \frac{1}{2}, 1, \frac{3}{2}, 2$).
   - Dictionary: $\lambda = +1$ is exact untwisted `B2071` forms $(S_D^+ \otimes \Omega^{\text{even}}(X_n)) \oplus (S_D^- \otimes \Omega^{\text{odd}}(X_n))$; $\lambda = -1$ is the opposite-hand ($\det TX_n$-twisted) `B2071` forms; $\lambda \in \mu_{2n} \setminus \{\pm 1\}$ is the $\lambda$-twisted forms $\Omega^\bullet(X_n; L_\lambda)$.

---

## 1. Clifford Algebra, Lift Uniqueness, and Curl-Block Rigidity

In signature $(+, -, \dots, -)$ for even $D \in \{2, 4, 6, 8\}$ ($D + 3 \in \{5, 7, 9, 11\}$ odd), we construct $\Gamma^\mu = \gamma^\mu \otimes I_2$ ($\mu = 0, \dots, D-1$) and $\Gamma^{D-1+a} = \Gamma_*^{(D)} \otimes i\sigma^a$ ($a = 1, 2, 3$) explicitly in [m119_spin_in_all_directions.py](m119_spin_in_all_directions.py):

- **Clifford relations, $\Gamma^0$ Hermiticity, and central volume element:** Across $D = 2, 4, 6, 8$, $\{\Gamma^M, \Gamma^N\} = 2\eta^{MN} I$, $\Gamma^0 (\Gamma^M)^\dagger \Gamma^0 = \Gamma^M$, and $\Gamma^0 \cdots \Gamma^{D+2} = c I$ ($|c| = 1$) hold to **`0.00e+00`** error.
- **Why no commuting lift exists:** An untwisted lift $U \Gamma^M U^{-1} = +(\mathcal{R}_T)^N{}_M \Gamma^N$ conjugates the scalar volume element $\Gamma^0 \cdots \Gamma^{D+2} = c I$ to $\det(\mathcal{R}_T)\, c I = -c I$, which is impossible for $c \neq 0$. By contrast, the twisted (anti-commuting) lift $U \Gamma^M U^{-1} = -(\mathcal{R}_T)^N{}_M \Gamma^N$ conjugates $\Gamma^0 \cdots \Gamma^{D+2}$ by $(-1)^{D+3}\det(\mathcal{R}_T) = (-1)^{\text{odd}}(-1) = +1$, preserving $S_{D+3}$.
- **Exhaustive SVD nullspace verification** over ALL matrices $U \in \operatorname{End}(S_D \otimes S_3^{(1)} \otimes S_3^{(2)})$ intertwining $\mathrm{Spin}(1, D-1) \times \mathrm{Spin}(3)$ and $\not{D}_{D+3}^{\text{tw}}$:

| Case | $\dim(\mathrm{Spin}(1, D-1) \times \mathrm{Spin}(3)\text{-equiv})$ | Commuting lifts (`sign = +1`) | Anti-commuting lifts (`sign = -1`) | Match to $\Gamma_*^{(D)} \otimes \widetilde{u}_T \otimes \widetilde{u}_T$ | Curl-flip $P_{\mathbf{1}} - P_{\mathbf{3}}$ error (comm, anticomm) |
|---|---:|---:|---:|---:|---|
| `D = 2, n = 1` | `4` | **`0`** | **`1`** | `1.27e-15` | `(5.59, 5.59)` |
| `D = 2, n = 2` | `4` | **`0`** | **`1`** | `1.18e-15` | `(5.59, 5.59)` |
| `D = 2, n = 3` | `4` | **`0`** | **`1`** | `9.42e-16` | `(5.59, 5.59)` |
| `D = 4, n = 1` | `4` | **`0`** | **`1`** | `3.43e-15` | `(7.90, 7.90)` |
| `D = 4, n = 2` | `4` | **`0`** | **`1`** | `3.78e-15` | `(7.90, 7.90)` |
| `D = 4, n = 3` | `4` | **`0`** | **`1`** | `3.79e-15` | `(7.90, 7.90)` |

- **Why the $\mathbf{1} \oplus \mathbf{3}$ sign is also rigid:** On $M = f I_2 + \vec{v}\cdot\vec{\sigma} \in \operatorname{End}(S_3)$, $\not{D}_3^{\text{tw}} M = (i\nabla\cdot\vec{v}) I_2 + (i\nabla f - \nabla \times \vec{v})\cdot\vec{\sigma}$. Under $\widetilde{u}_T \otimes \widetilde{u}_T$, the $\mathbf{3} \to \mathbf{3}$ curl block $-\nabla \times \vec{v}$ flips sign independently of any relative factor $d_1 / d_3$ on $P_{\mathbf{1}}$ vs $P_{\mathbf{3}}$, forcing $d_1 = d_3$ (`U_flip` fails both commuting and anti-commuting by `5.59` / `7.90`).
- **Contrast with doubling the field:** Doubling to the reducible $\mathrm{Pin}(1, D+2)$ representation $(S_{D+3}^+ \oplus S_{D+3}^-) \otimes S_3$ (`D = 4`) restores a commuting lift `U_red = tau_1 ⊗ U_can` (`comm_err = 6.93e-16`) and a $T$-even Dirac mass (`err = 0.00e+00`), but destroys chirality: zero modes are **`(1 L, 1 R)` (net hand `0`, vector-like)**.

---

## 2. Spin-Sign Cancellation, Closing Phases $\lambda \in \mu_{2n}$, and Exact ABSS Index

1. **Exact cancellation of all $\pm I_2$ spin signs (`0.00e+00` error):**
   - Bounding meridian $m = [A, B]$: $(-I_2) \otimes (-I_2) = +I_4$.
   - Half-turn $h$ cone circles $c_j^2 = 1$ ($j = 1, 2, 3$): single spinor $(i\sigma_j)^2 = -I_2$ (`M111` obstruction), doubled spin $(i\sigma_j \otimes i\sigma_j)^2 = +I_4$ (lives on $X_n / \langle h \rangle$ with **nothing added**!).
   - Axis closing $g^{2n} = 1$: on a single spinor $\widetilde{u}_g^{2n} = (-1)^{n+1} I_2$; on the tensor product $(\widetilde{u}_g \otimes \widetilde{u}_g)^{2n} = +I_4$ (`max err = 2.18e-15` across $n = 1 \dots 6$).
2. **Pin pairings on a reflection $R_{\text{refl}} = \operatorname{diag}(1, 1, -1)$ (`D = 4`):**
   - $\mathrm{Pin}^- \otimes \mathrm{Pin}^-$ and $\mathrm{Pin}^+ \otimes \mathrm{Pin}^+$ both produce $\lambda = +1$ (or $-1$) with $U^2 = +I$ (`err = 0.00e+00`), closing for all $n \ge 1$.
   - Mixed $\mathrm{Pin}^+ \otimes \mathrm{Pin}^-$ and $\mathrm{Pin}^- \otimes \mathrm{Pin}^+$ produce $\lambda = \pm i$ with $U^2 = -I$ (`U^2 = +I` err `8.00`), failing at odd $n$ and killing both hands at even $n$.
3. **Standing modes and exact ABSS local special-point index across $n = 1 \dots 6$:**
   At a special point $p_0$ with local generator $g(z, u) = (e^{i\pi/n} z, -u)$, every odd power $j \in \{1, 3, \dots, 2n-1\}$ satisfies
   $$\frac{\operatorname{Tr}_{S_3 \otimes S_3}\!\bigl(\widetilde{u}_g^j \otimes \widetilde{u}_g^j\bigr)}{|\det(I_3 - R_g^j)|} \;=\; \frac{4\sin^2\!\bigl(\frac{j\pi}{2n}\bigr)}{8\sin^2\!\bigl(\frac{j\pi}{2n}\bigr)} \;=\; \frac{1}{2}, \qquad I_{\text{pt}}^{\text{tw}}(n, \lambda) \;=\; \frac{1}{2n}\sum_{\substack{j=1 \\ j\text{ odd}}}^{2n-1} \lambda^j \;=\; \begin{cases} +\tfrac{1}{2} & \lambda = +1, \\ -\tfrac{1}{2} & \lambda = -1, \\ 0 & \lambda \in \mu_{2n}\setminus\{\pm 1\}. \end{cases}$$
   Because $(-I_2) \otimes (-I_2) = +I_4$ on $[A, B]$, both special points $p_0, p_1$ have the **same** sign, giving net hand $2 I_{\text{pt}}^{\text{tw}}(n, \lambda) \in \{+1, -1, 0\}$:

| Axis order $n$ | Allowed phases $|\mu_{2n}|$ | Keeps Left `(1 L, 0 R)` ($\lambda = +1$) | Keeps Right `(0 L, 1 R)` ($\lambda = -1$) | Kills both `(0 L, 0 R)` ($\lambda \neq \pm 1$) | Max ABSS 2-point sum err |
|---:|---:|---:|---:|---:|---:|
| `1` (no axis) | `2` | `1` | `1` | `0` | `2.54e-16` |
| `2` | `4` | `1` | `1` | `2` | `6.38e-16` |
| `3` | `6` | `1` | `1` | `4` | `7.04e-16` |
| `4` | `8` | `1` | `1` | `6` | `1.73e-15` |
| `5` | `10` | `1` | `1` | `8` | `1.48e-15` |
| `6` | `12` | `1` | `1` | `10` | `8.26e-16` |

*(Confirmed identically across $D = 2, 4, 6, 8$; see [m119_hands_by_axis_order_and_phase.plate-data.json](m119_hands_by_axis_order_and_phase.plate-data.json).)*

---

## 3. $(D+3)$-Dimensional Mass Bilinears Across $D = 2, 4, 6, 8$

Using explicit $\beta = \Gamma^0 \otimes I_2$, explicit charge-conjugation matrices $C_{D+3} = C_D \otimes \epsilon$ (with $C_{D+3} \Gamma^M C_{D+3}^{-1} = \eta_D (\Gamma^M)^T$ verified to `< 1e-14`, and SVD check confirming `0`-dim solution for the opposite $\eta_D$), and random Haar unitary basis-scrambling tests (Guardrail 3):

| $D$ | $D + 3$ | Dirac kinetic $\bar\Psi i\not{D}_{D+3}^{\text{tw}}\Psi$ $T$-even err | Dirac mass $\bar\Psi\Psi$ $T$-odd err | Dirac mass allowed? | Singlet Majorana $B_{\text{maj}} = C_{D+3} \otimes \epsilon$ symmetry | Singlet $B_{\text{maj}}$ $T$-parity ($\lambda = \pm 1$) | Chiral $S_D^+ \otimes \mathbf{1}$ norm | Grassmann singlet Majorana allowed? |
|---:|---:|---:|---:|---|---|---:|---:|---|
| `2` | `5` | `7.67e-16` | `2.34e-16` | **NO (`m = 0`)** | symmetric | `-1` | `0.000` | **NO** |
| `4` | `7` | `4.52e-15` | `3.60e-16` | **NO (`m = 0`)** | **antisymmetric** | **`+1`** | **`1.414`** | **YES (singlet $\mathbf{1} = \nu^c$ ONLY)** |
| `6` | `9` | `7.95e-15` | `4.41e-16` | **NO (`m = 0`)** | antisymmetric | `-1` | `0.000` | **NO** |
| `8` | `11` | `5.87e-15` | `4.78e-16` | **NO (`m = 0`)** | symmetric | `+1` | `2.828` | **NO** (vanishes for Grassmann $\Psi$) |

- **Dirac mass $m \bar\Psi \Psi$** is strictly forbidden in **every** even $D$ (for all 16 states of $\Lambda^{\text{even}}(\mathbb{C}^5)$).
- **Majorana mass $\Psi^T (C_{D+3} \otimes \epsilon) \Psi$** is forbidden on all 15 charged states ($\mathbf{10} \oplus \overline{\mathbf{5}}$) by $\mathrm{SU}(5)$ in every $D$, and on the neutral $\mathrm{SU}(5)$-singlet $\mathbf{1} = \Lambda^0$ is allowed **only** in $D \equiv 4 \pmod 8$ ($D = 4$, $D+3 = 7$), where it descends directly to the 4D Majorana mass $\psi_L^T C_4 \psi_L$ of $\nu^c$!

---

## 4. Exact Dirac–Kähler $\mathrm{O}(3)$ Equivalence With `B2071` (Flat $T^3$ and Curved Round $S^3$)

Define the explicit unitary maps $\Phi_{\text{even}} : S_3^{(1)} \otimes S_3^{(2)} \to \Omega^{\text{even}}$ (`{1, \theta^{23}, \theta^{31}, \theta^{12}}`) and $\Phi_{\text{odd}} : S_3^{(1)} \otimes S_3^{(2)} \to \Omega^{\text{odd}}$ (`{\theta^{123}, \theta^1, \theta^2, \theta^3}`) via $M = \psi_{\alpha\beta} \epsilon_{\beta\gamma} \in \operatorname{End}(S_3)$:
$$\Phi_{\text{even}}^{-1}(f, \vec{v}) \leftrightarrow \frac{1}{\sqrt 2}\bigl(f I_2 - i \vec{v}\cdot\vec{\sigma}\bigr), \qquad \Phi_{\text{odd}}^{-1}(g, \vec{w}) \leftrightarrow \frac{1}{\sqrt 2}\bigl(g I_2 + i \vec{w}\cdot\vec{\sigma}\bigr),$$
and assemble $\Phi_{\text{dom}} = \Phi_{\text{even}}|_{S_D^+} \oplus \Phi_{\text{odd}}|_{S_D^-}$ and $\Phi_{\text{cod}} = \Phi_{\text{odd}}|_{S_D^+} \oplus \Phi_{\text{even}}|_{S_D^-}$ (unitarity error `4.44e-16`):

1. **Flat $T^3$ (`D = 4`, 10 random Haar $\mathrm{O}(3)$ reflections $R_T$ and random $(D+3)$-momenta):**
   - Closing equivariance $\bigl\|\Phi_{\text{dom}} U_{\text{tot}}(T) \Phi_{\text{dom}}^\dagger - \lambda(I_{S_D} \otimes T^*_{\text{forms}})\bigr\|_F \le \mathbf{8.58 \times 10^{-14}}$.
   - Operator intertwining $\bigl\|\Phi_{\text{cod}} \not{D}_{D+3}^{\text{tw}} \Phi_{\text{dom}}^\dagger - \mathcal{D}_{\text{B2071}}\bigr\|_F \le \mathbf{3.79 \times 10^{-15}}$.
2. **Curved round unit $S^3 \cong \mathrm{SU}(2)$ (nonzero Levi-Civita spin connection $\nabla_a^{S_3} = e_a - \frac{i}{2}\sigma^a$ and curvature $d\theta^c = -\varepsilon_{abc}\theta^a \wedge \theta^b$):**
   Across all Peter–Weyl spin levels $j = 0, \frac{1}{2}, 1, \frac{3}{2}, 2$:
   - $\max \bigl\|\Phi_{\text{odd}} \not{D}_3^{\text{tw}} \Phi_{\text{even}}^\dagger - (d + d^*)|_{\text{even}\to\text{odd}}\bigr\|_F = \mathbf{4.75 \times 10^{-15}}$.
   - $\max \bigl\|\Phi_{\text{even}} \not{D}_3^{\text{tw}} \Phi_{\text{odd}}^\dagger - (d + d^*)|_{\text{odd}\to\text{even}}\bigr\|_F = \mathbf{4.75 \times 10^{-15}}$.
   - $\max \bigl|\operatorname{spec}((\not{D}_3^{\text{tw}})^2) - \operatorname{spec}((d + d^*)^2|_{\Omega^{\text{even}}})\bigr| = \mathbf{2.13 \times 10^{-14}}$:

| Peter–Weyl $j$ | $\dim(V_j)$ | Exact eigenvalues of $(\not{D}_3^{\text{tw}})^2 = (d + d^*)^2|_{\Omega^{\text{even}}(S^3)}$ (with total $S^3$ multiplicity) | Max spec err |
|---:|---:|---|---:|
| `0.0` | `1` | `0.0 (×1)`, `4.0 (×3)` | `0.00e+00` |
| `0.5` | `2` | `3.0 (×8)`, `9.0 (×8)` | `1.78e-15` |
| `1.0` | `3` | `4.0 (×3)`, `8.0 (×18)`, `16.0 (×15)` | `3.55e-15` |
| `1.5` | `4` | `9.0 (×8)`, `15.0 (×32)`, `25.0 (×24)` | `1.42e-14` |
| `2.0` | `5` | `16.0 (×15)`, `24.0 (×50)`, `36.0 (×35)` | `2.13e-14` |

*(See [m119_kk_spectrum_equivalence_S3.plate-data.json](m119_kk_spectrum_equivalence_S3.plate-data.json).)* Thus $S_{D+3} \otimes S_3$ is **not** merely a zero-mode lookalike — it is **exact curved-manifold, full-KK-tower, $\mathrm{O}(3)$-equivariant `B2071` matter**!

---

## 5. Pre-Registered Expectations Scorecard (`47c594c55`)

| Expectation | Pre-registered prediction | Verified result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | $\mathrm{O}(3)$ frame bundle carries it (`(-I_2)⊗(-I_2)=+I_4`); `0` commuting lifts, unique anti-commuting $U_{\text{tot}}(T) = \lambda(\Gamma_*^{(D)} \otimes \widetilde{u}_T \otimes \widetilde{u}_T)$ with $\lambda \in \mu_{2n}$; `+1 -> L`, `-1 -> R`, other `2n-2 -> 0` | Verified by SVD (`comm_dim=0`, `anticomm_dim=1`, match `<= 3.79e-15`), exact cancellation (`0.00e+00`), Pin pairings, and all $n = 1 \dots 6$ | **PASS** |
| **E2 (Q2)** | Unique harmonic singlet $I_2$ gives `(1 L, 0 R)` at $\lambda = +1$, `(0 L, 1 R)` at $\lambda = -1$, `(0 L, 0 R)` at $\lambda \neq \pm 1$ across all even $D$ and $n \ge 1$ | Verified across $D = 2, 4, 6, 8$ and $n = 1 \dots 6$, plus independent ABSS 2-point sum (`err <= 1.73e-15`) | **PASS** |
| **E3 (Q3)** | Hand-by-parity forced (only $\pm 1$ label at $n=1$; $\lambda^2=1$ non-emptiness at $n \ge 2$); $(D+3)$-dim Dirac mass strictly forbidden (`m = 0`) in all even $D$; check singlet Majorana mass | Dirac mass $T$-odd (`err <= 4.78e-16`), kinetic $T$-even (`err <= 7.95e-15`) in $D = 2, 4, 6, 8$; bonus singlet Majorana check finds allowed **only** in $D = 4$ ($\nu^c$) | **PASS** |
| **E4 (Q4)** | Exact `B2071` matter via $\mathrm{O}(3)$ Dirac–Kähler isomorphism $\Phi$ intertwining both $\not{D}_{D+3}^{\text{tw}}$ with $\not{D}_D \pm (d+d^*)$ and $U_{\text{tot}}(T)$ with $\lambda T^*$ | Verified on flat $T^3$ (`T_equiv <= 8.58e-14`, `op <= 3.79e-15`) and curved round $S^3$ ($j = 0 \dots 2$, `op <= 4.75e-15`, `Lap spec <= 2.13e-14`) | **PASS** |
| **E5 (Scope)** | Blind, `0 of 19`, zero data touched | Blind maintained, strictly data-free | **PASS** |
