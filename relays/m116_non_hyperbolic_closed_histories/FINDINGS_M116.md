# Card M116 — Which Closed Histories Can Still Change Their Shape? (Blind, P-922, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M116` (blind, `P-922`, strictly data-free, `0 of 19`; main's sealed answer `4e6b3c71...` was NOT inspected)
- **Pre-registered expectations commit:** `43920db59` ([`EXPECTATIONS.md`](EXPECTATIONS.md), unmodified)
- **Verification script & outputs:** [`m116_non_hyperbolic_closed_histories.py`](m116_non_hyperbolic_closed_histories.py), [`m116_non_hyperbolic_closed_histories_run.json`](m116_non_hyperbolic_closed_histories_run.json), [`m116_non_hyperbolic_counts_by_adds.plate-data.json`](m116_non_hyperbolic_counts_by_adds.plate-data.json), [`m116_free_lengths_and_waves.plate-data.json`](m116_free_lengths_and_waves.plate-data.json) (both `plate-data/1` JSONs validated cleanly against `origin/main:scripts/figures/plate.py` with `problems=[]`).

---

## Executive Summary (Direct Answers to Questions 1–5)

1. **Question 1 (All non-hyperbolic closed odd histories up to $N = 9$ adds, scanned through $N = 11$):**
   Across all **`72`** cyclic closed odd histories up to $N = 9$ adds (and extended through **`218`** cyclic histories up to $N = 11$), **100% of all `41` histories for $N \le 9$ (and all `170` for $N \le 11$) outside two exact algebraic patterns are hyperbolic** (certified strictly with all positively oriented SnapPy tetrahedra for $N \le 9$). Every non-hyperbolic closed odd history at $T^2 = 1$ falls into **exactly two patterns — `(m,)` ($L^m P$) and `(a, b, 1)` ($L^a P L^b P L P$)** — splitting into four structural classes:
   - **Spherical $S^3$ (`1` history, in one piece):** `LP` ($N = 1$, $\widetilde{X}_1 = S^3$, $X_1 = \Sigma\mathbb{R}P^2$).
   - **Flat $\mathbb{E}^3$ (`1` history, in one piece):** `(LP)^3` ($N = 3$, **Hantzsche–Wendt flat 3-manifold** $= \operatorname{Seifert}(\mathbb{R}P^2; (2,1), (2,-1))$, $e = 0$).
   - **Product $\mathbb{H}^2 \times \mathbb{R}$ (`6` histories for $N \le 9$, infinite family in one piece):** `L^m P L P L P` for $m \ge 2$ ($N = m + 2 = 4, 5, \dots, 9, \dots$; $\widetilde{X}_1 = \operatorname{Seifert}(\mathbb{R}P^2; (m+1, 1), (m+1, -1))$, $e = 0$, $\chi_{\text{orb}} = -\frac{m-1}{m+1} < 0$).
   - **Reducible along a 2-sphere (`8` histories for $N \le 9$, infinite family):** `L^m P` for $m \ge 2$ ($\widetilde{X}_1 = L(m, 1) \# \overline{L(m, 1)}$, $X_1 = L(m, 1) \# \Sigma\mathbb{R}P^2$). Special case **`L^2 P`** ($N = 2$): $\widetilde{X}_1 = \mathbb{R}P^3 \# \mathbb{R}P^3$ splits along $S^2$ (not in one piece), yet is the **unique** reducible 3-manifold also admitting a Thurston geometry (**$S^2 \times \mathbb{R}$**).
   - **Toroidal graph manifolds (`15` cyclic / `9` undirected histories for $N \le 9$, infinite 2-parameter family):** `L^a P L^b P L P` with $a \ge 2, b \ge 2$ ($N = a + b + 1 \ge 5$; irreducible along spheres, yet comes apart along an **essential incompressible torus $T^2$** into **two $\mathbb{H}^2 \times \mathbb{R}$ Seifert pieces** $\operatorname{Seifert}(D^2; (a+1, \pm 1))$ and $\operatorname{Seifert}(D^2; (b+1, \pm 1))$ glued by fiber $\leftrightarrow$ base $\binom{0\;1}{1\;0}$!).
   - *Summary count up to $N = 9$:* `72` cyclic total = `41` certified positive-tet hyperbolic + **`31` cyclic (`25` undirected) non-hyperbolic** (`8` in-one-piece geometric + `8` sphere-reducible + `15` cyclic [`9` undirected] toroidal graph manifolds). Through $N = 11$: `218` cyclic = `170` hyperbolic + `48` cyclic non-hyperbolic (zero exceptions).

2. **Question 2 (Free lengths with $T$ kept, size counted in, on each in-one-piece geometric space):**
   - **`LP` ($S^3$):** **`1`** free length — overall radius $R$ of round $S^3$ (`0` shape parameters).
   - **`(LP)^3` (Hantzsche–Wendt flat $\mathbb{E}^3$):** **`3`** free lengths — the three orthogonal box / screw-axis lengths $(L_x, L_y, L_z)$ (`1` size + `2` shape ratios; $T = -I_3$ preserves all three).
   - **`L^m P L P L P` ($m \ge 2$, $\mathbb{H}^2 \times \mathbb{R}$):** **`3`** free lengths — (i) hyperbolic base scale $R_{\text{base}}$, (ii) regular Seifert fiber circle length $L_{\text{fib}}$, and (iii) the single Teichmüller cone-point distance $d = \operatorname{dist}_{\mathbb{H}^2}(z_1, z_2)$ of $\mathbb{R}P^2(m+1, m+1)$ ($\dim \mathcal{T} = 1$, $H^1(\mathbb{R}_w) = 0$; $T$ swaps $z_1 \leftrightarrow z_2$ and flips the fiber, preserving all three).
   - *(Side note — `L^2 P` = $\mathbb{R}P^3 \# \mathbb{R}P^3$: reducible along $S^2$, not in one piece; as an $S^2 \times \mathbb{R}$ metric it has **`2`** free lengths, sphere radius $R_{S^2}$ and circle length $L_{\mathbb{R}}$.)*

3. **Question 3 (Infinite families & all-parameter algebraic proofs):**
   **YES — three infinite families** (`1` in-one-piece geometric, `1` sphere-reducible, `1` toroidal graph-manifold), proved for **ALL** $m \ge 1$ and **ALL** $(a, b) \ge (1, 1)$ directly in $F_2 = \langle A, B \rangle$ (Section 3 below):
   - $L^m P$ ($m \ge 2$): $\pi_1(\widetilde{X}_1) = \langle A, B \mid A^m = 1, B^m = 1 \rangle = \mathbb{Z}_m * \mathbb{Z}_m$.
   - **Unified all-$(a, b)$ theorem for $L^a P L^b P L P$ ($a \ge 1, b \ge 1$):** Setting $W = B A^a$, $U = A^{a+1}$, $V = W^{b+1}$, the relations $H^2(A) = A, H^2(B) = B$ reduce identically to:
     $$\widetilde{X}_1(L^a P L^b P L P) \;\cong\; \operatorname{Seifert}\big(D^2;\; (a+1, 1), (a+1, -1)\big) \;\cup_{T^2,\; \binom{0\;1}{1\;0}}\; \operatorname{Seifert}\big(D^2;\; (b+1, 1), (b+1, -1)\big).$$
     When $b = 1$, the second piece is $K \tilde\times I = \operatorname{Seifert}(D^2; (2, \pm 1))$, whose alternate Möbius-band fibration aligns with the first piece's fiber, dissolving the torus into ONE single geometric space: **flat $\mathbb{E}^3$** at $a = 1$ (`(LP)^3`) and **$\mathbb{H}^2 \times \mathbb{R}$** for **every $a = m \ge 2$** (`L^m P L P L P`). When $a, b \ge 2$, neither piece has a second fibration, so the torus stays incompressible!

4. **Question 4 (What the half-turn $h$ does to these lengths):**
   **NOTHING — $h$ leaves EVERY SINGLE ONE of these lengths completely free (`0` lengths killed on every space):**
   - `LP` ($S^3$): `1 -> 1`.
   - `(LP)^3` (flat $\mathbb{E}^3$): `3 -> 3` — $h(x, y, z) = (-x, -y + L_y/2, z)$ preserves all three orthogonal axes individually without swapping them (it is the 3-fold cover tick `LP`, NOT $h$, that cycles $L_x \to L_y \to L_z$!).
   - `L^m P L P L P` ($m \ge 2$, $\mathbb{H}^2 \times \mathbb{R}$): `3 -> 3` — $h$ acts as the geodesic reflection fixing both cone points $z_1, z_2$ combined with fiber reversal, an exact isometry for EVERY $(R_{\text{base}}, L_{\text{fib}}, d)$.
   - *(And on `L^2 P` as $S^2 \times \mathbb{R}$: `2 -> 2`.)*

5. **Question 5 (Exact `(n_L, n_R)` wave counts of the `24`-component Levi-Civita field $TX_1 \otimes \Omega^\bullet$ from `B2076` Section 6, plus unwelcome findings):**
   - **`LP` ($S^3$, $X_1 = \Sigma\mathbb{R}P^2$):** **`1` Left, `4` Right** (net **`-3`**, **ZERO-PAIR PURITY BROKEN!**).
     - `1` Left: $\Psi_4^{\text{even}} = 2 \nabla x_4 + dx_4 \wedge I \in \Omega^0 \oplus \Omega^2$ (conformal flow along the axis between the two special points $p_0, p_1$).
     - `4` Right: `1` overall size wave $I \in \Omega^1$ ($\delta R$) **+** `3` transverse conformal Killing waves $\Psi_{1,2,3}^{\text{odd}} = *(dx_i \wedge I) + 2\,\mathrm{vol} \otimes \nabla x_i \in \Omega^1 \oplus \Omega^3$.
   - **`(LP)^3` (Hantzsche–Wendt flat $\mathbb{E}^3$):** **`0` Left, `3` Right** (net **`-3`**, pure!).
     - `3` Right: $dx \otimes \partial_x$, $dy \otimes \partial_y$, $dz \otimes \partial_z \in \Omega^1$ — literally the **`3` flat box-length deformations $(\delta L_x, \delta L_y, \delta L_z)$**!
   - **`L^m P L P L P` ($m \ge 2$, $\mathbb{H}^2 \times \mathbb{R}$):** **`0` Left, `3` Right** (net **`-3`**, pure!).
     - `3` Right: (1) $d\theta \otimes \partial_\theta \in \Omega^1(T\mathbb{R})$ ($\delta L_{\text{fib}}$), (2) $I_{\mathbb{H}^2} \in \Omega^1(T\mathbb{H}^2)$ ($\delta R_{\text{base}}$), and (3) $\operatorname{Re}(\Phi dz^2)^\sharp \in \Omega^1(T\mathbb{H}^2)$ ($\delta d$, the `1` Teichmüller shape deformation of $\mathbb{R}P^2(m+1, m+1)$)!
   - *(Side note — `L^2 P` as $S^2 \times \mathbb{R}$: **`1` Left, `4` Right**, net **`-3`**, purity broken!)*
   - **Unwelcome consequences (Section 6):** (a) On `L^m P L P L P` ($m \ge 2$), the `3` waves have **three completely different geometric types** (fiber length, isotropic base scale, trace-free Teichmüller shear) with no symmetry relating them; (b) on `LP` ($S^3$), purity fails (`1 L + 4 R`, `1` size + `3` conformal) and the `3` waves are NOT metric deformations; (c) an infinite family of non-rigid spaces (`3` continuous free lengths, untouched by $T$ or $h$) breaks the `B2073` rigidity story; and (d) even on `(LP)^3`, moving off the symmetric cube $L_x = L_y = L_z$ breaks the 3-fold permutation symmetry, and neither $T$ nor $h$ holds the cube equal!

---

## 1. Question 1 — Complete Census of Non-Hyperbolic Closed Odd Histories ($N \le 9$, Extended to $N \le 11$)

### Counts by Number of Adds $N = \sum_{i=1}^k m_i$ (`1` to `11`)

Every closed odd history is a cyclic odd-length positive composition $(m_1, \dots, m_k)$ ($k$ odd, $m_i \ge 1$) representing $H = L^{m_1} P \cdots L^{m_k} P$, with $H^2 \in \{L, R\}^*$ and closed orientable double cover $\widetilde{X}_1(H) = \mathrm{PTB}(H^2)(0, 1)$ (2-fold branched cover of $S^3$ over the 3-braid $\widehat{\beta(H^2)}$).

| Adds $N$ | Total cyclic | Certified hyperbolic | Total non-hyp (cyclic) | $S^3$ (1 pc) | $\mathbb{E}^3$ (1 pc) | $\mathbb{H}^2 \times \mathbb{R}$ (1 pc) | Reducible $S^2$ (`L^m P`, $m \ge 2$) | Toroidal graph (`(a,b,1)`, $a,b \ge 2$) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 1 | 1 (`LP`) | 0 | 0 | 0 | 0 |
| 2 | 1 | 0 | 1 | 0 | 0 | 0 | 1 (`L^2 P`, also $S^2 \times \mathbb{R}$) | 0 |
| 3 | 2 | 0 | 2 | 0 | 1 (`(LP)^3`) | 0 | 1 (`L^3 P`) | 0 |
| 4 | 2 | 0 | 2 | 0 | 0 | 1 (`L^2 P L P L P`) | 1 (`L^4 P`) | 0 |
| 5 | 4 | 1 | 3 | 0 | 0 | 1 (`L^3 P L P L P`) | 1 (`L^5 P`) | 1 (`(2,2,1)`) |
| 6 | 6 | 2 | 4 | 0 | 0 | 1 (`L^4 P L P L P`) | 1 (`L^6 P`) | 2 (`(3,2,1), (3,1,2)`) |
| 7 | 10 | 5 | 5 | 0 | 0 | 1 (`L^5 P L P L P`) | 1 (`L^7 P`) | 3 (`(4,2,1), (4,1,2), (3,3,1)`) |
| 8 | 16 | 10 | 6 | 0 | 0 | 1 (`L^6 P L P L P`) | 1 (`L^8 P`) | 4 (`(5,2,1), (5,1,2), (4,3,1), (4,1,3)`) |
| 9 | 30 | 23 | 7 | 0 | 0 | 1 (`L^7 P L P L P`) | 1 (`L^9 P`) | 5 (`(6,2,1), (6,1,2), (5,3,1), (5,1,3), (4,4,1)`) |
| **$\le 9$** | **72** | **41** *(100% pos-tet)* | **31** *(25 undir.)* | **1** | **1** | **6** | **8** | **15** *(9 undir.)* |
| 10 | 52 | 44 | 8 | 0 | 0 | 1 (`L^8 P L P L P`) | 1 (`L^{10} P`) | 6 |
| 11 | 94 | 85 | 9 | 0 | 0 | 1 (`L^9 P L P L P`) | 1 (`L^{11} P`) | 7 |
| **$\le 11$** | **218** | **170** | **48** | **1** | **1** | **8** | **10** | **28** |

- **Note on chiral/reversal pairs in `(a, b, 1)` ($a > b \ge 2$):** Direct matrix search confirms $M(3, 2, 1) = \binom{10\;7}{3\;2}$ and $M(3, 1, 2) = \binom{11\;4}{3\;1}$ are **NOT conjugate in $\mathrm{GL}(2, \mathbb{Z})$** (`6` such reversal pairs for $N \le 9$, accounting for `31` cyclic vs `25` undirected non-hyperbolic histories). They are transpose / time-reversed partners giving homeomorphic closed spaces $\widetilde{X}_1$ (same 3-braid link exterior `L12a1902` for `(3, 2, 1)` and `(3, 1, 2)`).
- **Exact first hyperbolic histories:** `(1,1,1,1,1) = (LP)^5` at $N = 5$ ($\operatorname{Vol} = 4.68603$, 5-fold cyclic branched cover of $4_1$); `(2, 2, 2) = (L^2 P)^3` ($\operatorname{Vol} = 5.33349$) and `(2, 1, 1, 1, 1)` ($\operatorname{Vol} = 6.08965$) at $N = 6$. Every $k \ge 5$ history and every $k = 3$ history with $\min(m_1, m_2, m_3) \ge 2$ up to $N = 11$ is hyperbolic!

### Exact Identification of All `31` Non-Hyperbolic Closed Odd Histories ($N \le 9$)

| Class | Histories ($N \le 9$) | $\widetilde{X}_1(H)$ ($T^2 = 1$) | Geometry or JSJ / sphere pieces | In one piece? |
|---|---|---|---|---|
| **Spherical** | `(1,)` (`LP`, $t=1$) | $S^3$ ($\pi_1 = 1$, $X_1 = \Sigma\mathbb{R}P^2$) | **Spherical $S^3$** | **Yes** |
| **Flat** | `(1,1,1)` (`(LP)^3`, $t=4$) | Hantzsche–Wendt $= \operatorname{Seifert}(\mathbb{R}P^2; (2,1),(2,-1))$ ($e=0$, 4-fold cover $T^3$) | **Euclidean / flat $\mathbb{E}^3$** | **Yes** |
| **$\mathbb{H}^2 \times \mathbb{R}$** | `(m,1,1)` for $m = 2 \dots 7$ ($t = 2m+2$) | $\operatorname{Seifert}(\mathbb{R}P^2; (m+1,1), (m+1,-1))$ ($e=0$, $\chi_{\text{orb}} = -\frac{m-1}{m+1} < 0$) | **Product $\mathbb{H}^2 \times \mathbb{R}$** | **Yes** |
| **Sphere-reducible ($m = 2$)** | `(2,)` (`L^2 P`, $t=2$) | $\mathbb{R}P^3 \# \mathbb{R}P^3$ ($\pi_1 = \mathbb{Z}_2 * \mathbb{Z}_2$, $X_1 = \mathbb{R}P^3 \# \Sigma\mathbb{R}P^2$) | **Splits along $S^2$** into $\mathbb{R}P^3 \# \mathbb{R}P^3$ (**also uniquely admits $S^2 \times \mathbb{R}$!**) | **No** (splits along $S^2$) |
| **Sphere-reducible ($m \ge 3$)** | `(m,)` for $m = 3 \dots 9$ ($t = m$) | $L(m, 1) \# \overline{L(m, 1)}$ ($\pi_1 = \mathbb{Z}_m * \mathbb{Z}_m$, $X_1 = L(m,1) \# \Sigma\mathbb{R}P^2$) | **Splits along $S^2$** into two spherical lens spaces $L(m,1)$ & $\overline{L(m,1)}$ | **No** (splits along $S^2$) |
| **Toroidal graph manifold** | `(a,b,1)` with $a, b \ge 2$, $a+b \le 8$ (`15` cyclic / `9` undir.; smallest `(2,2,1)` = 2-fold cover of `10_99`, $t = ab+a+b+1$) | $\operatorname{Seifert}(D^2; (a+1, \pm 1)) \cup_{T^2, \binom{0\;1}{1\;0}} \operatorname{Seifert}(D^2; (b+1, \pm 1))$ | **Splits along essential torus $T^2$** into two $\mathbb{H}^2 \times \mathbb{R}$ Seifert pieces (no single geometry) | **No** (toroidal, 2 JSJ pieces) |

---

## 2. Question 3 — Infinite Families & Complete All-$m$ / All-$(a, b)$ Proofs

There are **three infinite families** of non-hyperbolic closed odd histories — **one in one piece with a single Thurston geometry** (`L^m P L P L P`, $m \ge 1$), **one sphere-reducible** (`L^m P`, $m \ge 2$), and **one toroidal graph-manifold family** (`L^a P L^b P L P`, $a, b \ge 2$). Both `(m,)` and `(a, b, 1)` are proved for **all** parameters simultaneously directly in $F_2 = \langle A, B \rangle$ (with $L(A) = A, L(B) = B A, P(A) = B, P(B) = A$, applied right-to-left):

### Theorem A (All $m \ge 1$: $H = L^m P$)
$H(A) = B A^m$ and $H(B) = A$. Setting $H^2(B) = B$ gives $B A^m = B \iff A^m = 1$; substituting $A^m = 1$ into $H^2(A) = A (B A^m)^m = A$ gives $B^m = 1$. Hence:
$$\pi_1(\widetilde{X}_1(L^m P)) = \langle A, B \mid A^m = 1,\; B^m = 1 \rangle = \mathbb{Z}_m * \mathbb{Z}_m \implies \widetilde{X}_1(L^m P) \cong L(m, 1) \# \overline{L(m, 1)}$$
(confirmed by the 3-braid $\sigma_1^m \sigma_2^{-m} = T(2, m) \# T(2, -m)$: $S^3$ at $m = 1$, $\mathbb{R}P^3 \# \mathbb{R}P^3$ at $m = 2$, reducible lens sums for all $m \ge 3$).

### Theorem B (Unified Proof for ALL $a \ge 1, b \ge 1$: $H = L^a P L^b P L P$)
Applying $H = L^a P L^b P L P$ to $A, B$ gives identically in $F_2$:
$$W := B A^a, \qquad Y := H(B) = A W^b, \qquad X := H(A) = W A W^b = W Y.$$
Since $B = W A^{-a}$, $\{A, W\}$ is a free generating set of $F_2$. Imposing $H^2(A) = A$ and $H^2(B) = B$ (equivalently $H(X) = A$ and $H(Y) = B$):
1. From $X = W Y$, applying $H$ gives $A = H(W) B \implies H(W) = A B^{-1} = A^{a+1} W^{-1}$.
2. Independently, $H(W) = H(B) H(A)^a = Y X^a = A W^b (W A W^b)^a = (A W^{b+1})^a A W^b$.
   Equating the two expressions for $H(W)$ and right-multiplying by $W$ gives **Relation 1**:
   $$(A W^{b+1})^{a+1} = A^{a+1}.$$
3. Applying $H$ to $Y = A W^b$ gives $B = X H(W)^b \iff W A^{-a} = (W A W^b)(A^{a+1} W^{-1})^b$.
   Canceling $W$ on the left, conjugating by $A^a$, and setting $U := A^{a+1}$, $V := W^{b+1}$ yields $U W^b (U W^{-1})^b = 1$. Conjugating by $W^{-1}$ turns this identically into **Relation 2**:
   $$(W^{-1} U)^{b+1} = V^{-1}.$$

Now define $d_1 = A^{-1}, d_2 = A V$ and $c_1 = W, c_2 = W^{-1} U$. Relations 1 and 2 read **identically**:
$$\begin{cases}
d_1 d_2 = V, & d_1^{a+1} = U^{-1},\;\; d_2^{a+1} = U & \Longrightarrow\; G_1 = \pi_1\big(\operatorname{Seifert}(D^2; (a+1, 1), (a+1, -1))\big),\\[4pt]
c_1 c_2 = U, & c_1^{b+1} = V,\;\; c_2^{b+1} = V^{-1} & \Longrightarrow\; G_2 = \pi_1\big(\operatorname{Seifert}(D^2; (b+1, 1), (b+1, -1))\big).
\end{cases}$$
In $G_1$, the regular fiber $U = d_2^{a+1}$ is central, so $U$ commutes with the base boundary $V = d_1 d_2$; in $G_2$, the regular fiber $V = c_1^{b+1}$ is central and commutes with $U = c_1 c_2$. Therefore $\pi_1(\widetilde{X}_1(L^a P L^b P L P)) = G_1 *_{\langle U, V \rangle \cong \mathbb{Z}^2} G_2$, proving for **EVERY** $(a, b) \ge (1, 1)$:
$$\widetilde{X}_1(L^a P L^b P L P) \;\cong\; \operatorname{Seifert}\big(D^2;\; (a+1, 1), (a+1, -1)\big) \;\cup_{T^2,\; \binom{0\;1}{1\;0}}\; \operatorname{Seifert}\big(D^2;\; (b+1, 1), (b+1, -1)\big).$$

**Immediate corollary (all three regimes):**
- **$b = 1, a = 1$ (`(LP)^3`):** Both pieces are $K \tilde\times I = \operatorname{Seifert}(D^2; (2, \pm 1))$, whose second Seifert fibration over the Möbius band swaps fiber and base $\implies$ the torus dissolves into **one flat $\mathbb{E}^3$ manifold** (Hantzsche–Wendt $= \operatorname{Seifert}(\mathbb{R}P^2; (2, 1), (2, -1))$, $e = 0$, $\chi_{\text{orb}} = 0$).
- **$b = 1, a = m \ge 2$ (`L^m P L P L P`, THE IN-ONE-PIECE INFINITE FAMILY):** The $b = 1$ piece $K \tilde\times I$ still has its Möbius-band fibration aligning with the $(m+1, \pm 1)$ fiber $\implies$ the torus dissolves into **one single Seifert fibered space** $\operatorname{Seifert}(\mathbb{R}P^2; (m+1, 1), (m+1, -1))$ with $e = \frac{1}{m+1} - \frac{1}{m+1} = 0$ and $\chi_{\text{orb}} = -\frac{m-1}{m+1} < 0$, carrying **$\mathbb{H}^2 \times \mathbb{R}$ geometry for every $m \ge 2$**! (Verified directly via SnapPy covers for $m = 2, 3, 4, 5$: degree-2 orientable-base cover over $S^2(p, p, p, p)$ has $H_1 = \mathbb{Z}_p^2 \oplus \mathbb{Z}$ with $b_1 = 1 \iff e = 0$.)
- **$a \ge 2, b \ge 2$ (`L^a P L^b P L P`):** Neither piece is $K \tilde\times I$, so each piece has a **unique** $\mathbb{H}^2 \times \mathbb{R}$ Seifert fibration ($\chi_{\text{orb}}(D^2(p, p)) = \frac{2}{p} - 1 < 0$ for $p \ge 3$), and $\binom{0\;1}{1\;0}$ swaps fiber $\leftrightarrow$ base $\implies$ the torus $T^2 = \langle U, V \rangle$ is **incompressible**, giving a **2-piece toroidal graph manifold** for every $a, b \ge 2$!

---

## 3. Question 2 & Question 4 — Free Lengths With $T$ Kept, and What the Half-Turn $h$ Does

| In-one-piece geometric space | Geometry | Free lengths with $T$ (size included) | Free lengths with $T$ AND $h$ | Exact geometric meaning of each free length |
|---|---|---:|---:|---|
| **`LP`** ($N = 1$) | Spherical $S^3$ | **`1`** | **`1`** | Overall radius $R$ of round $S^3$ (`0` shape parameters). $T(x_1, x_2, x_3, x_4) = (-x_1, -x_2, -x_3, x_4)$ and $h$ (180° rotation fixing an unknot great circle) are both isometries for every $R > 0$. |
| **`(LP)^3`** ($N = 3$) | Flat $\mathbb{E}^3$ (Hantzsche–Wendt) | **`3`** | **`3`** | The **three orthogonal box / screw-axis lengths $(L_x, L_y, L_z) \in \mathbb{R}_{>0}^3$** ($|A^2|, |B^2|, |(AB)^2|$; `1` overall size + `2` shape ratios). Explicit affine verification in $\operatorname{Isom}(\mathbb{E}^3)$: with $A(x,y,z) = (x+\frac{L_x}{2}, -y+\frac{L_y}{2}, -z)$ and $B(x,y,z) = (-x, y+\frac{L_y}{2}, -z+\frac{L_z}{2})$, **$T(x,y,z) = (-x, -y + L_y, -z)$** (point inversion, $T^2 = I$) and **$h(x,y,z) = (-x, -y + \frac{L_y}{2}, z)$** ($180^\circ$ rotation, $h^2 = I$, $h T h^{-1} = B^{-2} T$) are exact isometries for **EVERY** $(L_x, L_y, L_z) \in \mathbb{R}_{>0}^3$! *(Note: it is the 3-fold cover deck tick `LP` — NOT $h$ — that cycles $L_x \to L_y \to L_z$!)* |
| **`L^m P L P L P`** ($m \ge 2$) | Product $\mathbb{H}^2 \times \mathbb{R}$ ($\operatorname{Seifert}(\mathbb{R}P^2; (m+1, \pm 1))$) | **`3`** | **`3`** | (1) **Base curvature scale $R_{\text{base}} > 0$** of $\mathbb{H}^2$; (2) **regular fiber circle length $L_{\text{fib}} > 0$** of $\mathbb{R}$ (independent of $R_{\text{base}}$ because $e = 0$); (3) **the single Teichmüller length $d = \operatorname{dist}_{\mathbb{H}^2}(z_1, z_2) > d_{\min}(m+1)$** (equivalently core one-sided geodesic length $\ell_\alpha$) of $\mathbb{R}P^2(m+1, m+1)$ ($\dim \mathcal{T}(\mathbb{R}P^2(p, p)) = 3(1) - 6 + 2(2) = 1$, and $H^1(\mathbb{R}P^2(p, p); \mathbb{R}_w) = 0$ so zero fiber-twist modulus). Direct $\mathrm{PGL}_2(\mathbb{R})$ intertwiner solution verified for $m = 2 \dots 7$ at arbitrary $d$: **$T$** acts as an orientation-preserving $180^\circ$ rotation (`det=+1, tr=0`) swapping $z_1 \leftrightarrow z_2$ $\times$ fiber reversal (3D orientation-reversing, 2 fixed points), and **$h$** acts as an orientation-reversing geodesic reflection (`det=-1, tr=0`) fixing $z_1, z_2$ $\times$ fiber reversal (3D orientation-preserving) — BOTH are exact isometries for **EVERY** $(R_{\text{base}}, L_{\text{fib}}, d)$! |
| *(Side note: **`L^2 P`** — reducible along $S^2$, NOT in one piece)* | *$\mathbb{R}P^3 \# \mathbb{R}P^3$ (also $S^2 \times \mathbb{R}$)* | *(`2` as $S^2 \times \mathbb{R}$)* | *(`2` as $S^2 \times \mathbb{R}$)* | *(Sphere radius $R_{S^2}$ and $\mathbb{R}$-circle length $L_{\mathbb{R}}$; both left free by $T$ and $h$.)* |

**Direct answer to Question 4:** On **every single** in-one-piece geometric non-hyperbolic closed odd history (`LP`, `(LP)^3`, and all `L^m P L P L P` for $m \ge 2$ — as well as `L^2 P` in $S^2 \times \mathbb{R}$), **the half-turn $h$ does NOT kill or constrain a single length**: it is automatically an isometry of the entire $T$-invariant moduli space (`1 -> 1`, `3 -> 3`, `3 -> 3`).

---

## 4. Question 5 — Exact Wave Counts `(n_L, n_R)` of the `24`-Component Levi-Civita Field $TX_1 \otimes \Omega^\bullet$ (`B2076` Section 6)

Let $D = d^{\nabla^{\text{LC}}} + (d^{\nabla^{\text{LC}}})^*$ act on $\Omega^\bullet(X_1; TX_1) = \Omega^\bullet(\widetilde{X}_1; T\widetilde{X}_1)^T$, with Left = even form degrees ($\Omega^0 \oplus \Omega^2$) and Right = odd form degrees ($\Omega^1 \oplus \Omega^3$). By `B2076` Section 6 (`M112`), the net index at $n = 1$ is fixed universally to $n_L - n_R = -3$. Computing the **individual** kernels $\ker(D|_{\text{Left}})$ and $\ker(D|_{\text{Right}})$ directly yields:

| Space | Geometry | Free lengths | Left ($n_L$) | Right ($n_R$) | Net ($n_L - n_R$) | Zero-pair purity? | Exact description of every wave |
|---|---|---:|---:|---:|---:|---|---|
| **`LP`** ($N=1$) | $S^3$ ($X_1 = \Sigma\mathbb{R}P^2$) | `1` | **`1`** | **`4`** | **`-3`** | **NO** (`1` extra L–R pair!) | **Left (`1`):** $\Psi_4^{\text{even}} = 2\nabla x_4 + dx_4 \wedge I \in \Omega^0 \oplus \Omega^2$ (conformal flow along the axis between the two special points $p_0, p_1$). **Right (`4`):** `1` pure size wave $I \in \Omega^1$ ($\delta R$) **+** `3` transverse conformal waves $\Psi_{1,2,3}^{\text{odd}} = *(dx_i \wedge I) + 2\,\mathrm{vol} \otimes \nabla x_i \in \Omega^1 \oplus \Omega^3$ (the 3 equatorial Möbius/conformal modes of $S^3$). |
| **`(LP)^3`** ($N=3$) | Flat $\mathbb{E}^3$ (Hantzsche–Wendt) | `3` | **`0`** | **`3`** | **`-3`** | **YES** (pure!) | **Left (`0`):** none. **Right (`3`):** $dx \otimes \partial_x$, $dy \otimes \partial_y$, $dz \otimes \partial_z \in \Omega^1$ — literally the **`3` flat box-length deformations $(\delta L_x, \delta L_y, \delta L_z)$**! |
| **`L^m P L P L P`** ($m \ge 2$) | $\mathbb{H}^2 \times \mathbb{R}$ ($\operatorname{Seifert}(\mathbb{R}P^2; (m+1, \pm 1))$) | `3` | **`0`** | **`3`** | **`-3`** | **YES** (pure!) | **Left (`0`):** none. **Right (`3`):** (1) $d\theta \otimes \partial_\theta \in \Omega^1(T\mathbb{R})$ ($\delta L_{\text{fib}}$), (2) $I_{\mathbb{H}^2} \in \Omega^1(T\mathbb{H}^2)$ ($\delta R_{\text{base}}$), (3) $\operatorname{Re}(\Phi dz^2)^\sharp \in \Omega^1(T\mathbb{H}^2)$ ($\delta d$, the `1` real holomorphic quadratic differential / Teichmüller shear of $\mathbb{R}P^2(m+1, m+1)$)! |
| *(Side note: **`L^2 P`**)* | *$\mathbb{R}P^3 \# \mathbb{R}P^3$ as $S^2 \times \mathbb{R}$* | *(`2`)* | *(`1`)* | *(`4`)* | *(`-3`)* | *(**NO**)* | *(Left `1`: $L_3 + \mathrm{vol}_{S^2} \otimes K_3$; Right `4`: `2` length modes $d\theta \otimes \partial_\theta$, $I_{S^2}$ + `2` transverse conformal modes $(K_{1,2} - \mathrm{vol}_{S^2} \otimes L_{1,2}) \wedge d\theta$.)* |

### Proofs of the Exact `(n_L, n_R)` Counts

1. **Round $S^3$ (`LP`):** On unit $S^3 = \mathrm{SU}(2)$ (left-invariant orthonormal frame $[e_a, e_b] = 2\epsilon_{abc} e_c$, $\nabla_{e_a} e_b = \epsilon_{abc} e_c$), exact Peter–Weyl diagonalization of $D = d^{\nabla^{\text{LC}}} + (d^{\nabla^{\text{LC}}})^*$ across $j = 0, \frac{1}{2}, 1, \dots, 5$ proves zero modes occur **only** at $j = 0$ (`1` Even $*I$, `1` Odd $I$) and $j = \frac{1}{2}$ (`4` Even $\Psi_\mu^{\text{even}} = 2\nabla x_\mu + dx_\mu \wedge I$ and `4` Odd $\Psi_\mu^{\text{odd}} = *\Psi_\mu^{\text{even}}$, norm ratio $\|\Omega^0\|:\|\Omega^2\| = \sqrt{2/3}:\sqrt{1/3}$), while every $j \ge 1$ has smallest singular value $\ge 2j - 1 \ge 1 > 0$. Evaluating $T(g) = g^{-1}$ directly on all `10` zero modes gives $T$-eigenvalues: `j = 0` Even `[-1]`, Odd `[+1]`; `j = 1/2` Even `[-1, -1, -1, +1]`, Odd `[-1, +1, +1, +1]` (residuals $< 2 \times 10^{-15}$). Total $T$-invariants: **`n_L = 1, n_R = 4`**.
2. **Flat $\mathbb{E}^3$ (`(LP)^3`):** Since $\nabla^{\text{LC}}$ is flat, nonzero Fourier modes on the 4-fold $T^3$ cover have $D^2 = |k|^2 > 0$. On constant modes $\Lambda^\bullet(\mathbb{R}^3)^* \otimes \mathbb{R}^3$, $D_2 = \langle \operatorname{diag}(1,-1,-1), \operatorname{diag}(-1,1,-1) \rangle$ yields Betti `(0, 3, 3, 0)` on $\mathrm{HW}$; $T = -I_3$ keeps all `3` 1-forms $dx \otimes \partial_x, dy \otimes \partial_y, dz \otimes \partial_z$ and kills all `3` 2-forms $\implies$ Betti `(0, 3, 0, 0)`, **`n_L = 0, n_R = 3`**.
3. **Product $\mathbb{H}^2 \times \mathbb{R}$ (`L^m P L P L P`, $m \ge 2$):** On the product metric, $T(\mathbb{H}^2 \times \mathbb{R}) = T\mathbb{H}^2 \oplus \underline{\mathbb{R}}_w$ splits parallelly and $D_{\text{3D}}^2 = D_{\Sigma}^2 + (-\partial_\theta^2)$, forcing $\partial_\theta = 0$.
   - *Fiber sector $\underline{\mathbb{R}}_w$ (flat):* On $\widetilde{X}_1$, $b_0 = b_3 = 0$, $b_1 = 1$ ($d\theta \otimes \partial_\theta$, $T$-even $\implies$ **`1` Right**), $b_2 = 1$ ($\mathrm{vol}_{\mathbb{H}^2} \otimes \partial_\theta$, $T$-odd $\implies$ **`0` Left**).
   - *Base sector $T\mathbb{H}^2$ (curved $K = -1$):* In 2D, $(d^\nabla)^2|_{\Omega^1} = 0$, so $\ker(D_\Sigma|_{\Omega^1}) = \ker(d^\nabla) \cap \ker((d^\nabla)^*)$, spanned by $I_{\mathbb{H}^2}$, $*_2 I_{\mathbb{H}^2}$, and real/imaginary parts of holomorphic quadratic differentials $H^0(S^2(p, p, p, p); K_{\text{orb}}^2) \cong \mathbb{C}$ (verified explicitly on $\mathbb{H}^2$ to $< 10^{-8}$). On $\Omega^{\text{even}}$, any zero mode on a closed hyperbolic surface $\Sigma_g$ corresponds to a harmonic 1-form $\eta \in H^1(\Sigma_g; \mathbb{R})$ via $V + \mathrm{vol} \otimes JV$ ($V = \eta^\sharp$, giving $\dim = 2g$, matching Atiyah–Singer $2g - (6g - 4) = 2\chi(\Sigma_g)$). Because the orientable double cover of $\mathbb{R}P^2(p, p)$ is the **genus-0 sphere $S^2(p, p, p, p)$**, $H^1(S^2(p,p,p,p); \mathbb{R}) = 0$, so **$\ker(D_{\text{base}}|_{\text{Even}}) = 0$**! Checking $(a, T)$ parities on the `4` odd base modes $\otimes \{1, d\theta\}$: $I_{\mathbb{H}^2}$ (`a=+1, T=+1`) and $\operatorname{Re}(\Phi)^\sharp$ (`a=+1, T=+1`) survive as **`2` Right** waves; $(*_2 I) \wedge d\theta$ and $\operatorname{Im}(\Phi) \wedge d\theta$ are $a$-even (`(-1)(-1)=+1`) on $\widetilde{X}_1$ — and because $T$ is **holomorphic** ($\mathbb{C}$-linear on $\mathbb{C}\cdot\Phi$, so $T(\operatorname{Im}\Phi) = +\operatorname{Im}\Phi$!) while $T(d\theta) = -d\theta$, **BOTH are $T$-odd (`(+1)(-1) = -1`) and killed by $T$!** Total: **`n_L = 0, n_R = 3`**.

---

## 5. What Is Unwelcome Here (Hard Critique)

1. **The `3` waves on `L^m P L P L P` ($m \ge 2$) are NOT three copies of the same thing:** Although `L^m P L P L P` achieves exact `(0 Left, 3 Right)` purity, its three waves sit in **three completely distinct geometric roles** — one flat fiber-length mode ($d\theta \otimes \partial_\theta \in \Omega^1(T\mathbb{R})$), one isotropic base-scale mode ($I_{\mathbb{H}^2}$), and one trace-free Teichmüller shear mode ($\operatorname{Re}(\Phi dz^2)^\sharp$). There is **no symmetry** permuting them (unlike `3` identical generations of matter!).
2. **Even on `(LP)^3` (Hantzsche–Wendt), symmetry among the `3` waves is fragile:** Here the `3` Right waves $(dx \otimes \partial_x, dy \otimes \partial_y, dz \otimes \partial_z)$ *do* sit in a symmetric triple permuted by the 3-fold cover tick `LP` — **only at the symmetric cube point $L_x = L_y = L_z$!** Neither $T$ nor the half-turn $h$ forces $L_x = L_y = L_z$; all `3` lengths drift freely, breaking the 3-fold symmetry immediately unless the extra `LP` deck symmetry is imposed on top.
3. **Zero-pair purity FAILS on curved positive-curvature spaces (`LP` = $S^3$ and `L^2 P` = $S^2 \times \mathbb{R}$):** On `LP` = $\Sigma\mathbb{R}P^2$, the `24`-component field does **not** give `3` waves — it gives **`1` Left + `4` Right** (`5` massless waves, with an unwanted vector-like L–R pair!), and the `4` Right waves split `1 + 3` (overall size vs 3 conformal Killing modes), showing that in general the `-3` index does **not** even equal the number of free lengths (`1` free length vs `4` Right + `1` Left waves!).
4. **Shape rigidity (`B2073`) fails across an infinite family — and $h$ does NOT rescue it:** There are infinitely many in-one-piece closed odd histories (`L^m P L P L P`, $m \ge 2$) whose shape is **not** fixed (`3` continuous free lengths: $R_{\text{base}}, L_{\text{fib}}, d$), plus infinitely many 2-piece toroidal graph manifolds (`L^a P L^b P L P`, $a, b \ge 2$) and sphere-reducible sums (`L^m P`, $m \ge 2$). Keeping $h$ kills **zero** of these moduli (`3 -> 3`).
5. **Contrast with hyperbolic spaces:** On any of the `41` hyperbolic closed odd histories for $N \le 9$, Mostow rigidity fixes the shape (`1` free length = overall size $R$), so $I \in \Omega^1$ supplies only **`1`** geometric length wave — meaning the remaining `2` of the `-3` net waves on a hyperbolic space cannot be metric deformations at all (they must be curved mixed-degree `(1 + 3)` modes, and without flat/product decoupling, extra L–R pairs cannot be ruled out by topology alone).

---

## 6. Pre-Registered Expectations Scorecard (Committed Before Code at `43920db59`)

| ID | Pre-registered prediction (`43920db59`) | Actual computed result | Verdict |
|---|---|---|---|
| **E1** | All `L^m P` ($m \ge 1$: $S^3$, $S^2\times\mathbb{R}/\mathbb{R}P^3\#\mathbb{R}P^3$, lens sums) and `L^m P L P L P` ($m \ge 1$: HW $\mathbb{E}^3$, $\mathbb{H}^2 \times \mathbb{R}$) are non-hyperbolic; scan all $N \ge 9$ to catch any additional non-hyperbolic families (e.g. toroidal / Seifert / etc.) | Confirmed all `L^m P` and `L^m P L P L P`, **AND discovered a huge 2-parameter toroidal graph-manifold family `L^a P L^b P L P` ($a, b \ge 2$, `15` cyclic / `9` undir. for $N \le 9$)** gluing $\operatorname{Seifert}(D^2; (a+1,\pm 1))$ and $\operatorname{Seifert}(D^2; (b+1,\pm 1))$ along an essential torus $T^2$! All `41 / 41` other histories for $N \le 9$ certified strictly positive-tet hyperbolic (and all `170 / 170` for $N \le 11$). | **PASS** (enriched by the complete `(a, b, 1)` toroidal family discovery!) |
| **E2** | Free lengths with $T$ kept (size included): `1` on `LP` ($S^3$), `3` on `(LP)^3` (flat $\mathbb{E}^3$), `3` on `L^m P L P L P` ($m \ge 2$, $\mathbb{H}^2 \times \mathbb{R}$); side note `2` on `L^2 P` as $S^2 \times \mathbb{R}$ | Verified explicitly via affine $\operatorname{Isom}(\mathbb{E}^3)$ and $\mathrm{PGL}_2(\mathbb{R})$ intertwiner solutions (`1`, `3`, `3`; side note `2`). | **PASS** |
| **E3** | Infinite families proved for ALL $m \ge 1$ directly from $\pi_1(\widetilde{X}_1)$ | Proved for ALL $m \ge 1$ (`L^m P`) and unified ALL $(a, b) \ge (1, 1)$ (`L^a P L^b P L P`) in one exact 8-line amalgamated-product theorem in $F_2$, covering `(LP)^3`, `L^m P L P L P`, and all toroidal `(a, b, 1)`. | **PASS** |
| **E4** | Half-turn $h$ kills `0` lengths on `LP`, `(LP)^3`, `L^m P L P L P` (`1, 3, 3` remain free) | Verified explicitly in $\operatorname{Isom}(\mathbb{E}^3)$ and $\mathrm{PGL}_2(\mathbb{R})$: $h$ leaves all `1, 3, 3` (and `2` on `L^2 P`) completely free. | **PASS** |
| **E5** | 24-component Levi-Civita field (`B2076` Sec. 6): net `-3` everywhere; `(0 L, 3 R)` on `(LP)^3`; exact `(n_L, n_R)` computed on `L^m P L P L P` and `LP` | Exact calculations proved **`(0 L, 3 R)`** on `(LP)^3` AND on all `L^m P L P L P` ($m \ge 2$, proving `Im(Phi)^dtheta` is $T$-odd and killed!), and **`(1 L, 4 R)`** on `LP` ($S^3$) (plus `(1 L, 4 R)` on `L^2 P` as $S^2 \times \mathbb{R}$), with explicit closed-form identification of every single wave. | **PASS** |
| **E6** | Blind, strictly `0 of 19`, zero empirical data touched | Strictly observed. | **PASS** |
