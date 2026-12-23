# Card AX-V4 — Prime-$2$ Theta-Spinor Stabilizers Across Imaginary Quadratic Rings: Exact Link Identifications, Local Laws, and Global Homology Breakdown

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `AX-V4` (`M83`, pure-mathematics follow-up to `B2035` / `P-888(e)`, register rows `P-885, P-887, P-888(e)`; data-free, `0 of 19`; nothing compared with data)
- **Check method:** expectations committed and pushed first (`EXPECTATIONS.md` at `07dc3fa79209`); recomputed independently in exact integer and rational arithmetic (`ax_v4_bianchi_rings.py`, `ax_v4_run.json`, zero imports from `frontier/B2035_*`).
- **Plate data (`plate-data/1`, validated with `plate.py`):**
  - `relays/ax_v4_bianchi_theta_stabilizers/ax_v4_index_and_cusps_across_rings.plate-data.json`
  - `relays/ax_v4_bianchi_theta_stabilizers/ax_v4_betti_vs_cusps_across_rings.plate-data.json`

---

## 1. Exact Identification of the Three Spaces at $D = -7, -8, -11$

Let $K = \mathbb{Q}(\sqrt{D})$ ($D < 0$ fundamental discriminant) have ring of integers $\mathcal{O}_K = \mathbb{Z}[\theta]$, and let $\Gamma_D \subset \mathrm{PSL}_2(\mathcal{O}_K)$ denote the projective stabilizer of an odd prime-$2$ theta-characteristic wave $v_0 \in \mathbb{Z}[\zeta_8]^{16}$ on $\mathcal{O}_K / 4\mathcal{O}_K$ (`\rho_W(g) v_0 = \pm v_0`, lifted uniquely to $\tilde{\Gamma}_D = \{M \in \mathrm{SL}_2(\mathcal{O}_K) : \rho_W(M) v_0 = +v_0\} \cong \Gamma_D$ because $\rho_W(-I_2) v_0 = -v_0$).

| Discriminant $D$ | `2` in $\mathcal{O}_K$ | Index $[\mathrm{PSL}_2(\mathcal{O}_K) : \Gamma_D]$ | Cusps (widths) | $H_1(\Gamma_D; \mathbb{Z})$ | Topological Space $\mathbb{H}^3 / \Gamma_D$ |
|---:|---|---:|---|---|---|
| `-3` *(control)* | `inert` | `12` (`1` group) | `1` (`[12]`) | $\mathbb{Z}$ | **$S^3 \setminus 4_1$** (figure-eight knot, `K4a1`) |
| `-4` *(control)* | `ramified_4` | `24` (`1` group) | `3` (`[4, 4, 16]`) | $\mathbb{Z}^3$ | **$S^3 \setminus 6^3_2$** (Borromean rings, `L6a4`) |
| **`-7`** | `split` | `12` (`2` chiral groups) | `2` (`[4, 8]`) | $\mathbb{Z}^2$ | **$S^3 \setminus 8^2_{14}$** (Hoste–Thistlethwaite **`L8a7`**, and its mirror on orbit `1`) |
| **`-8`** | `ramified_8` | `24` (`1` group) | `4` (`[4, 4, 8, 8]`) | $\mathbb{Z}^6$ | **NOT a link complement in $S^3$** (non-peripheral $H_1$ quotient $\cong \mathbb{Z}^2$) |
| **`-11`** | `inert` | `12` (`1` group) | `3` (`[4, 4, 4]`) | $\mathbb{Z}^3$ | **$S^3 \setminus L12a1751$** (figure-eight knot `4_1` linked with two unlinked unknots) |

### 1.1 $D = -7$: Complement of Rolfsen `8^2_14` = Hoste–Thistlethwaite `L8a7` (and Its Mirror)

At $D = -7$ ($\theta = \frac{1 + \sqrt{-7}}{2}$, $\theta^2 = \theta - 2$), `2` splits as $(2) = (\theta)(1 - \theta)$ and the `6` odd characteristic lines partition into two complex-conjugate $\mathrm{SL}_2(\mathcal{O}_{-7})$-orbits of `3` lines each, giving a chiral pair of index-`12` groups $\Gamma_{-7}^{(0)}, \Gamma_{-7}^{(1)} \subset \mathrm{PSL}_2(\mathcal{O}_{-7})$.

1. **Three-Gate Link-Complement Verification:** Both groups have `2` cusps (`[8, 4]` with translation lattices $\langle 4, 2 + 2\theta \rangle, \langle 1, 4\theta \rangle$ on orbit `0`; `[4, 8]` with $\langle 1, 4\theta \rangle, \langle 4, 2\theta \rangle$ on orbit `1`, giving $\mathrm{PSL}_2(\mathbb{Z})$-reduced cusp moduli $\frac{1 + \sqrt{-7}}{2}$ and $2\sqrt{-7}$), pass **Gate (i)** (`H_1(\Gamma_{-7}) / \operatorname{im}(H_1(P_1) \oplus H_1(P_2)) = 0`), pass **Gate (ii)** (`|\Gamma_{-7} / \langle\langle P_1, P_2 \rangle\rangle| = 1`), and pass **Gate (iii)** (`4` short $S^3$ meridian Dehn fillings in the `[-3..3]` window starting at normalized squared lengths `[0.1890, 0.7559]`, $\Gamma_{-7} / \langle\langle \mu_1, \mu_2 \rangle\rangle = \{1\}$).
2. **Exact-Integer Link-Group Isomorphism (`8^2_14` = `L8a7`):** `L8a7` is an `8`-crossing alternating `2`-component link (Dowker–Thistlethwaite code `[(6, 12), (10, 14, 2, 16, 8, 4)]`, symmetry group $D_4$, volume $10.6669791338...$, consisting of two unknotted components with linking number `2`; $1/n$ Dehn twists on an unknotted component yield homeomorphic $S^3$ link complements including `L11n22`, `L11n26`, and `L12n80`). In $\mathrm{SL}_2(\mathcal{O}_{-7})$, the three integer matrices
   $$a = \begin{pmatrix} 3 & \theta \\ 1 - \theta & 1 \end{pmatrix}, \qquad b = \begin{pmatrix} -1 + 2\theta & 1 - \theta \\ 1 + \theta & -\theta \end{pmatrix}, \qquad c = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$$
   have $\det(a) = \det(b) = \det(c) = 1$, evaluate both defining relators `aCBCbbAbcBBc` and `aCAbbCBacACacAc` of $\pi_1(S^3 \setminus L8a7)$ identically to $\pm I_2$, stabilize the projective odd wave, and have exact HLT Todd–Coxeter subgroup index $[\Gamma_{-7} : \langle a, b, c \rangle] = 1$.

### 1.2 $D = -8$: Exact Proof That $\mathbb{H}^3 / \Gamma_{-8}$ Is Not a Link Complement

At $D = -8$ ($\theta = \sqrt{-2}$, $\theta^2 = -2$), Swan's complete 4-relator presentation of $\mathrm{PSL}_2(\mathbb{Z}[\sqrt{-2}])$ gives index `24`, $c = 4$ cusps (`[4, 8, 8, 4]`, translation bases $\langle 2, 2\theta \rangle$ twice and $\langle 2, 4\theta \rangle$ twice), and $H_1(\Gamma_{-8}; \mathbb{Z}) = \mathbb{Z}^6$.

- By Alexander and Poincaré–Lefschetz duality, the complement $S^3 \setminus L$ of any $c$-component link $L \subset S^3$ satisfies $H_1(S^3 \setminus L; \mathbb{Z}) \cong \mathbb{Z}^c$ ($b_1 = c$).
- Quotienting $H_1(\Gamma_{-8}; \mathbb{Z}) = \mathbb{Z}^6$ by **all eight** peripheral torus generators $(\alpha_i, \beta_i)_{i=1}^4$ yields the exact non-peripheral quotient
  $$H_1(\Gamma_{-8}; \mathbb{Z}) \Big/ \operatorname{im}\!\left(\bigoplus_{i=1}^4 H_1(P_i; \mathbb{Z})\right) \cong \mathbb{Z}^2 \qquad (\text{Gate 1 rank } = 2,\; \text{torsion } = []).$$
- Consequently, every Dehn filling of all `4` cusps of $\mathbb{H}^3 / \Gamma_{-8}$ has first Betti number at least `2`, proving $\mathbb{H}^3 / \Gamma_{-8}$ is not homeomorphic to any link complement in $S^3$ (nor in any closed 3-manifold $Y$ with $b_1(Y) < 2$).

### 1.3 $D = -11$: Complement of Hoste–Thistlethwaite `L12a1751`

At $D = -11$ ($\theta = \frac{1 + \sqrt{-11}}{2}$, $\theta^2 = \theta - 3$), `2` is inert and $\Gamma_{-11} \subset \mathrm{PSL}_2(\mathcal{O}_{-11})$ has index `12`, `3` cusps of width `[4, 4, 4]` (translation lattices $\langle 4, 2 + \theta \rangle$, $\langle 1, 4\theta \rangle$, and $\langle 4, 1 + \theta \rangle$, which reduce under $\mathrm{PSL}_2(\mathbb{Z})$ to exact algebraic cusp moduli $\frac{6 + 2\sqrt{-11}}{5}$, $2\sqrt{-11}$, and $\frac{-6 + 2\sqrt{-11}}{5}$), and $H_1(\Gamma_{-11}; \mathbb{Z}) = \mathbb{Z}^3$.

1. **Three-Gate Link-Complement Verification:** Passes **Gate (i)** (`non-peripheral H_1 = 0`), **Gate (ii)** (`|\Gamma_{-11} / \langle\langle P_1, P_2, P_3 \rangle\rangle| = 1`), and **Gate (iii)** (`16` short $S^3$ meridian Dehn fillings starting at normalized squared lengths `[0.7538, 0.1508, 0.7538]`).
2. **Exact-Integer Link-Group Isomorphism (`L12a1751`):** `L12a1751` is a `12`-crossing alternating `3`-component link (DT code `[(6, 12), (2, 18, 22, 4, 20, 10, 24, 14), (8, 16)]`, symmetry group $D_4$, volume $16.5912996948...$). Topologically, its three components consist of **one central figure-eight knot `4_1`** linked symmetrically (linking number `2`) with **two unlinked unknots** (`[[0, 2, 0], [2, 0, 2], [0, 2, 0]]`; each `2`-component sublink containing `4_1` is Rolfsen `8^2_9` = `L8a3`, and Rolfsen twists on the unknots yield homeomorphic complements such as `L14n51813`). In $\mathrm{SL}_2(\mathcal{O}_{-11})$, the four integer matrices
   $$a = \begin{pmatrix} -1 & 2 - \theta \\ 0 & -1 \end{pmatrix}, \quad b = \begin{pmatrix} 1 & 2\theta \\ 0 & 1 \end{pmatrix}, \quad c = \begin{pmatrix} 0 & -1 \\ 1 & -\theta \end{pmatrix}, \quad d = \begin{pmatrix} 8 - \theta & -5 + 6\theta \\ 5 - 2\theta & 4\theta \end{pmatrix}$$
   have $\det = 1$, evaluate all three defining relators (`abAB`, `accbccadAcbDACCBC`, and `aDACdccbcdBCaDcadAcbDCBCCDcadAcbDAbcdBC`) of $\pi_1(S^3 \setminus L12a1751)$ identically to $\pm I_2$, stabilize the projective odd wave, and satisfy exact Todd–Coxeter subgroup index $[\Gamma_{-11} : \langle a, b, c, d \rangle] = 1$.

---

## 2. The Local Laws Across All Imaginary Quadratic Rings (`32` Fundamental Discriminants)

### 2.1 Evaluating $\rho_W$ Without Euclid's Division & Non-Congruence of the Spin Lift $\tilde{\Gamma}_D \subset \mathrm{SL}_2(\mathcal{O}_K)$

For $|D| \ge 15$, Euclidean division fails in $\mathcal{O}_K$, and by Cohn (1966) $\mathrm{SL}_2(\mathcal{O}_K) \neq \mathrm{EL}_2(\mathcal{O}_K) = \langle u(1), u(\theta), S \rangle$ for every non-Euclidean imaginary quadratic ring (including PIDs such as $D = -19, -43, -67, -163$). Two exact algebraic facts separate the projective group $\Gamma_D \subset \mathrm{PSL}_2(\mathcal{O}_K)$ from its signed spin lift $\tilde{\Gamma}_D \subset \mathrm{SL}_2(\mathcal{O}_K)$:

1. **Exact $2$-adic semilocal factorization in $\mathrm{PSL}_2(\mathcal{O}_K)$:** Modulo $\{\pm 1\}$, the projective Weil representation $\bar{\rho}_W : \mathrm{PSL}_2(\mathcal{O}_K) \to \mathrm{GL}_{16}(\mathbb{Z}[\zeta_8]) / \{\pm 1\}$ factors cleanly through the finite congruence quotient $\mathrm{PSL}_2(\mathcal{O}_K / 8\mathcal{O}_K)$. Because $\mathcal{O}_K / 8\mathcal{O}_K$ is semilocal, $SK_1(\mathcal{O}_K / 8\mathcal{O}_K) = 1$, so every $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \in \mathrm{SL}_2(\mathcal{O}_K)$ admits an explicit 4-step unit-pivot factorization modulo $8\mathcal{O}_K$ (`M \equiv \mathrm{low}(-r)\, u(q)\, \mathrm{low}(c_1)\, u(b_2) \pmod{8\mathcal{O}_K}` for $r \in \{0, 1\}^2$ with $N(c + r a)$ odd). Exact projective multiplicativity `psl_norm(\rho_W(M_1 M_2) v_0) == psl_norm(\rho_W(M_1)\rho_W(M_2) v_0)` is verified directly across all `32` discriminants (`-3` to `-95` plus `-163`), including Cohn's non-elementary matrix $\begin{pmatrix} 2 & \theta \\ 1 - \theta & 3 \end{pmatrix} \in \mathrm{SL}_2(\mathcal{O}_{-19}) \setminus \mathrm{EL}_2(\mathcal{O}_{-19})$ and all non-principal ideal-class parabolic generators.
2. **Kubota / Bass–Milnor–Serre non-congruence of the signed spin lift $\tilde{\Gamma}_D \subset \mathrm{SL}_2(\mathcal{O}_K)$:** Over any imaginary quadratic field $K$, the single archimedean place is complex ($K_\infty = \mathbb{C}$, $(c, d)_\infty \equiv +1$). By Hilbert reciprocity, on $\Gamma(16\mathcal{O}_K)$ the global Weil/Kubota theta multiplier restricts to the non-trivial Bass–Milnor–Serre quadratic power-residue Mennicke character $\kappa_2\!\begin{pmatrix} A & B \\ C & D \end{pmatrix} = \left(\frac{C_{\text{odd}}}{D}\right)_{K, 2} \in \{\pm 1\}$. At $D = -3$, factoring $M_2 = \begin{pmatrix} -1 & 0 \\ 2 + \theta & -1 \end{pmatrix}$ ($N(2 + \theta) = 7$) modulo $L \in \{16,\; 240 = 16 \cdot 3 \cdot 5,\; 34320 = 16 \cdot 3 \cdot 5 \cdot 11 \cdot 13\}$ produces explicit integer matrices $N_L \in \Gamma(L\mathcal{O}_{-3}) \subset \mathrm{SL}_2(\mathcal{O}_{-3})$ for which exact Euclidean evaluation gives $\rho_W(N_L) v_0 = -v_0 \neq +v_0$ (`[N_L] \in \Gamma_{-3}` projectively, but $N_L \notin \tilde{\Gamma}_{-3}$). For arbitrary $L \ge 1$, choosing one prime $\pi \nmid 2 L$ gives $N_L \in \Gamma(L\mathcal{O}_K)$ with $\rho_W(N_L) = -I_{16}$: **$\Gamma_D \subset \mathrm{PSL}_2(\mathcal{O}_K)$ is a congruence subgroup of level dividing $8\mathcal{O}_K$, whereas its canonical spin lift $\tilde{\Gamma}_D \subset \mathrm{SL}_2(\mathcal{O}_K)$ contains no principal congruence subgroup $\Gamma(\mathfrak{M})$ of $\mathrm{SL}_2(\mathcal{O}_K)$.**

### 2.2 Question (a): Is $\Gamma_D$ Always Free of Torsion? — **YES (Universal Proof + `32 / 32` Verification)**

**Theorem 1 (Universal Torsion-Freeness of $\Gamma_D$).** *For every imaginary quadratic fundamental discriminant $D < 0$, $\Gamma_D \subset \mathrm{PSL}_2(\mathcal{O}_K)$ is torsion-free.*

*Proof.* Any non-identity torsion element $[g] \in \mathrm{PSL}_2(\mathcal{O}_K)$ lifts to $g \in \mathrm{SL}_2(\mathcal{O}_K)$ whose eigenvalues are conjugate roots of unity $\zeta, \bar{\zeta}$ with $\operatorname{tr}(g) = \zeta + \bar{\zeta} \in \mathcal{O}_K \cap (-2, 2) = \{-1, 0, +1\}$. Thus $[g]$ has projective order `2` ($\operatorname{tr}(g) = 0$, $g^2 = -I_2$) or `3` (replacing $g$ by $-g$ if $\operatorname{tr}(g) = +1$, so $\operatorname{tr}(h) = -1$, $h^2 + h + I_2 = 0$, $h^3 = I_2$):
- **No order-`2` torsion:** If $[g] \in \Gamma_D$, then $\rho_W(g) v_0 = \epsilon v_0$ with $\epsilon \in \{\pm 1\}$, forcing $\rho_W(g^2) v_0 = \epsilon^2 v_0 = +v_0$, which contradicts $\rho_W(-I_2) v_0 = \rho_W(S^2) v_0 = -v_0$ on odd waves (`minus_I_flips_all_odd == True` on all `32` rings).
- **No order-`3` torsion:** Modulo $2\mathcal{O}_K$, $h^2 + h + I_2 \equiv 0 \pmod{2\mathcal{O}_K}$ implies $\bar{h} \neq I_2$ (since $3 I_2 \equiv I_2 \neq 0 \pmod 2$), so $\bar{h} \in \mathrm{SL}_2(\mathcal{O}_K / 2\mathcal{O}_K)$ has exact order `3`. Exhaustive enumeration of all solutions to $\bar{h}^2 + \bar{h} + I_2 \equiv 0 \pmod{2\mathcal{O}_K}$ (`20` elements when `2` is inert, `8` when `2` splits, `32` when `2` ramifies), lifted via Hensel's lemma to $\mathrm{SL}_2(\mathcal{O}_K / 8\mathcal{O}_K)$, confirms `ord3_fixed_odd_lines == 0` across all `32` discriminants (conceptually: $\mathrm{SL}_2(\mathbb{F}_4) \cong A_5$ acts transitively on the `6` odd lines with point stabilizer $D_5$ of order `10`, coprime to `3`; for `2` split, order-`3` elements in $\mathrm{SL}_2(\mathbb{F}_2) \times \mathrm{SL}_2(\mathbb{F}_2)$ cycle the `3` lines in each orbit fixed-point-freely; for `2` ramified, $\mathrm{SL}_2(\mathcal{O}_K / 2\mathcal{O}_K)$ of order `48` acts transitively on the `6` odd lines with line stabilizer of order `8`, coprime to `3`). $\square$

### 2.3 Question (b): Is $[\mathrm{PSL}_2(\mathcal{O}_K) : \Gamma_D]$ a Function of How `2` Behaves in $\mathcal{O}_K$? — **YES (`12` Unramified, `24` Ramified)**

Because Strong Approximation gives surjectivity $\mathrm{SL}_2(\mathcal{O}_K) \twoheadrightarrow \mathrm{SL}_2(\mathcal{O}_K / 8\mathcal{O}_K)$ for every imaginary quadratic field $K$, the projective orbit size of $v_0$ depends strictly on the local $2$-adic ring $\mathcal{O}_K \otimes \mathbb{Z}_2$:

| Behavior of `2` in $\mathcal{O}_K$ | Congruence on $D$ | Odd-line orbits | Signed $\mathrm{SL}_2$ wave images | **Index $[\mathrm{PSL}_2(\mathcal{O}_K) : \Gamma_D]$** | Per-ideal-class cusp widths ($D < -4$) | Total cusps $c(\Gamma_D)$ |
|---|---|---|---:|---:|---|---|
| **`2` inert** | $D \equiv 5 \pmod 8$ | `1` orbit of `6` lines | `24` | **`12`** | `[4, 4, 4]` (`[12]` at $D=-3$) | $3 h(D) / w_+(D)$ |
| **`2` split** | $D \equiv 1 \pmod 8$ | `2` chiral orbits of `3` lines | `24` each | **`12`** | `[4, 8]` | $2 h(D)$ |
| **`2` ramified (`4`)** | $D/4 \equiv 3 \pmod 4$ | `1` orbit of `6` lines | `48` | **`24`** | `[2, 2, 2, 2, 8, 8]` (`[4, 4, 16]` at $D=-4$) | $6 h(D) / w_+(D)$ |
| **`2` ramified (`8`)** | $D/4 \equiv 2 \pmod 4$ | `1` orbit of `6` lines | `48` | **`24`** | `[4, 4, 8, 8]` | $4 h(D)$ |

Here $h(D) = |\mathrm{Cl}(\mathcal{O}_K)|$ and $w_+(D) = |\mathcal{O}_K^\times / \{\pm 1\}|$ (`3` at $D = -3$, `2` at $D = -4$, `1` for all $D < -4$). All `32` tested discriminants (`-3` through `-95` and `-163`, spanning $1 \le h(D) \le 8$) obey both the `12 / 24` index law and the exact 4-branch cusp formula $c(\Gamma_D) = c_2(D)\, h(D) / w_+(D)$ with zero exceptions.

---

## 3. Non-Euclidean $H_1(\Gamma_D; \mathbb{Z})$ and the Breakdown of Link-Complement Status (`14` Bianchi Rings)

To test $H_1(\Gamma_D; \mathbb{Z})$ beyond the `5` Euclidean rings without external libraries, `ax_v4_bianchi_rings.py` constructs exact rational (`fractions.Fraction`) Bianchi–Ford floor tessellations on $\mathbb{C} / \mathcal{O}_K$ (`2x4` integer column Bezout solver replacing Euclidean division, exact unit-torus area $= 1$, $t_{\min}^2 > 0$ completeness certificate on PIDs, and Minkowski bound $N(c) \le |D|$ with ideal cusp vertices $t^2 = 0$ on non-PIDs) and extracts complete Poincaré face-pairing and ridge-cycle presentations for `9` non-Euclidean Bianchi groups ($D \in \{-15, -19, -20, -23, -24, -31, -35, -43, -67\}$). Every base presentation reproduces Swan (1971), Flöge (1983), and Vogtmann (1985) on $H_1(\mathrm{PSL}_2(\mathcal{O}_K); \mathbb{Z})$ ($b_1 = h(D) + b_1^{\text{cusp}}$, where $b_1^{\text{cusp}} = 0$ through $|D| = 31$ and jumps to $b_1^{\text{cusp}} = 1, 1, 2$ at $D = -35, -43, -67$).

| $D$ | `2` behavior | $h(D)$ | Euclidean? | $H_1(\mathrm{PSL}_2(\mathcal{O}_K); \mathbb{Z})$ | Index | Cusps $c(\Gamma_D)$ | **$H_1(\Gamma_D; \mathbb{Z})$** | $b_1 - c$ | Link complement in $S^3$? |
|---:|---|---:|---|---|---:|---:|---|---:|---|
| `-3` | `inert` | `1` | Yes | $\mathbb{Z}_3$ | `12` | `1` | $\mathbb{Z}$ | `0` | **Yes** (`4_1`) |
| `-4` | `ramified_4` | `1` | Yes | $\mathbb{Z}_2^2$ | `24` | `3` | $\mathbb{Z}^3$ | `0` | **Yes** (`6^3_2`) |
| `-7` | `split` | `1` | Yes | $\mathbb{Z} \oplus \mathbb{Z}_2$ | `12` | `2` | $\mathbb{Z}^2$ | `0` | **Yes** (`8^2_14` = `L8a7`, & mirror) |
| `-8` | `ramified_8` | `1` | Yes | $\mathbb{Z} \oplus \mathbb{Z}_6$ | `24` | `4` | $\mathbb{Z}^6$ | **`+2`** | **No** ($b_1 = 6 > 4$) |
| `-11` | `inert` | `1` | Yes | $\mathbb{Z} \oplus \mathbb{Z}_3$ | `12` | `3` | $\mathbb{Z}^3$ | `0` | **Yes** (`L12a1751`) |
| `-15` | `split` | `2` | **No** | $\mathbb{Z}^2 \oplus \mathbb{Z}_6$ | `12` | `4` | $\mathbb{Z}^5$ | **`+1`** | **No** ($b_1 = 5 > 4$) |
| **`-19`** | **`inert`** | **`1`** | **No** | $\mathbb{Z}$ | **`12`** | **`3`** | **$\mathbb{Z}^3$** | **`0`** | **Yes** (`13` short $S^3$ fillings, vol `26.82210`) |
| `-20` | `ramified_4` | `2` | **No** | $\mathbb{Z}^2 \oplus \mathbb{Z}_2 \oplus \mathbb{Z}_6$ | `24` | `12` | $\mathbb{Z}^{15}$ | **`+3`** | **No** ($b_1 = 15 > 12$) |
| `-23` | `split` | `3` | **No** | $\mathbb{Z}^3 \oplus \mathbb{Z}_6$ | `12` | `6` | $\mathbb{Z}^7 \oplus \mathbb{Z}_2$ | **`+1`** | **No** ($b_1 = 7 > 6$ + torsion) |
| `-24` | `ramified_8` | `2` | **No** | $\mathbb{Z}^2 \oplus \mathbb{Z}_6$ | `24` | `8` | $\mathbb{Z}^{16}$ | **`+8`** | **No** ($b_1 = 16 > 8$) |
| `-31` | `split` | `3` | **No** | $\mathbb{Z}^3 \oplus \mathbb{Z}_2$ | `12` | `6` | $\mathbb{Z}^7 \oplus \mathbb{Z}_2$ | **`+1`** | **No** ($b_1 = 7 > 6$ + torsion) |
| `-35` | `inert` | `2` | **No** | $\mathbb{Z}^3 \oplus \mathbb{Z}_3$ | `12` | `6` | $\mathbb{Z}^7$ | **`+1`** | **No** ($b_1 = 7 > 6$) |
| `-43` | `inert` | `1` | **No** | $\mathbb{Z}^2$ | `12` | `3` | $\mathbb{Z}^5 \oplus \mathbb{Z}_2^2$ | **`+2`** | **No** ($b_1 = 5 > 3$ + torsion) |
| `-67` | `inert` | `1` | **No** | $\mathbb{Z}^3$ | `12` | `3` | $\mathbb{Z}^7 \oplus \mathbb{Z}_2^4$ | **`+4`** | **No** ($b_1 = 7 > 3$ + torsion) |

*(At the ninth and final class-number-`1` discriminant $D = -163$, $c(\Gamma_{-163}) = 3$, whereas rational transfer $\mathrm{tr} : H_1(\mathrm{PSL}_2(\mathcal{O}_{-163}); \mathbb{Q}) \hookrightarrow H_1(\Gamma_{-163}; \mathbb{Q})$ injects Vogtmann's $b_1(\mathrm{PSL}_2(\mathcal{O}_{-163})) = 7$, forcing $b_1(\Gamma_{-163}) \ge 7 > 3$ and ruling out $D = -163$ as well.)*

Two structural findings stand out across the non-Euclidean rings:
1. **One non-Euclidean $S^3$ link complement survives at $D = -19$:** Even though Euclidean division fails in $\mathcal{O}_{-19}$, $\Gamma_{-19}$ (`3` Ford floor polygons mod $\mathcal{O}_{-19}$, $t_{\min}^2 = 2/19$, `3` cusps of moduli $2\sqrt{-19}$ and $\frac{\pm 2 + 2\sqrt{-19}}{5}$) has $H_1(\Gamma_{-19}; \mathbb{Z}) = \mathbb{Z}^3$, passes Gates (i) and (ii), and admits explicit short $S^3$ meridian fillings $\Gamma_{-19} / \langle\langle \mu_1, \mu_2, \mu_3 \rangle\rangle = \{1\}$ (starting at slopes `[(0, 1), (-1, 1), (1, 0)]` of normalized squared lengths `[0.5735, 0.5735, 0.1147]`). By Perelman's Geometrization Theorem, $\mathbb{H}^3 / \Gamma_{-19}$ is an arithmetic `3`-component link complement in $S^3$.
2. **No global homology or link-complement law exists across the rings:** Holding `2` inert, $h(D) = 1$, index $= 12$, and cusp partition $= [4, 4, 4]$ fixed across $D \in \{-11, -19, -43, -67\}$ yields $H_1(\Gamma_D; \mathbb{Z}) = \mathbb{Z}^3,\; \mathbb{Z}^3,\; \mathbb{Z}^5 \oplus \mathbb{Z}_2^2,\; \mathbb{Z}^7 \oplus \mathbb{Z}_2^4$, while every tested $h(D) > 1$ ring ($D = -15, -20, -23, -24, -31, -35$) already has $b_1(\Gamma_D) - c(\Gamma_D) \in \{+1, +3, +8\}$. Across all nine class-number-`1` imaginary quadratic fields in mathematics, **exactly five** ($D = -3, -4, -7, -11, -19$) give link complements in $S^3$, and the remaining four ($D = -8, -43, -67, -163$) do not.

---

## 4. Comparison Against Pre-Registered `EXPECTATIONS.md` (`07dc3fa79`)

| Pre-registered item | Outcome | Notes against run |
|---|---|---|
| **`E1` ($D = -7, -8, -11$)** | **Confirmed** | $D = -8$ disproved as a link complement via exact non-peripheral $H_1$ rank `2` ($b_1 = 6 > 4$); $D = -7$ and $D = -11$ passed all three gates and are explicitly named (`8^2_14` = `L8a7` and `L12a1751`) with exact integer matrix generators of index `1` in $\Gamma_D$. |
| **`E2` (Universal torsion-freeness)** | **Confirmed** | Proved for all fundamental $D < 0$ (`-I_2` acts as `-1` on odd waves; order-`3` elements mod `2` fix `0` odd lines) and verified across all `32` rings. |
| **`E3` ($2$-adic index law)** | **Confirmed + refined** | Projective index is `12` (`2` inert or split) and `24` (`2` ramified) across all `32` rings. Refinement discovered during homomorphism testing: while $\Gamma_D \subset \mathrm{PSL}_2(\mathcal{O}_K)$ is congruence of level $\mid 8\mathcal{O}_K$, its signed spin lift $\tilde{\Gamma}_D \subset \mathrm{SL}_2(\mathcal{O}_K)$ is **non-congruence** via the Kubota / Bass–Milnor–Serre quadratic reciprocity character. |
| **`E4` (Global cusps & $H_1$)** | **Confirmed + refined** | Confirmed that $H_1(\Gamma_D; \mathbb{Z})$ breaks all local and class-number laws ($b_1 > c$ and $2$-torsion on non-PIDs and $|D| \ge 43$ PIDs). Two sharper findings emerged from the table: (i) $c(\Gamma_D)$ itself obeys an exact 4-branch product law $c_2(D)\, h(D) / w_+(D)$ across all `32` rings (splitting `2` ramified into $6h$ vs $4h$), and (ii) non-Euclidean PID $D = -19$ still yields one final `3`-component $S^3$ link complement before cuspidal homology takes over. |
