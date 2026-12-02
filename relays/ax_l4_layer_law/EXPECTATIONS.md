# Pre-Registered Expectations — Card `AX-L4` (`M75`, `2026-12-02`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M75` (`P-887`; data-free; expectations committed first before any `AX-L4` script or `mod 6,561` calculation; no claim card; `0 of 19`).

---

## 0. Seen First (Custody Disclosure)

- Read before writing this pre-registration: `B2006`, `B2007`, `B2025`, and our `AX-L1`–`AX-L3` (`bcc265d1b`, `df166ee66`).
- Disclosed: six minutes before `M75` arrived (`16:46Z` vs. `16:52Z`), an automated scratch job printed bare integer rank lists `p3_333_markoff: [2, 2, 3, 7, 7]`, `p3_666_sister: [2, 2, 3, 7, 7]`, `p3_999_rescaled_v2: [0, 2, 2, 2]`, and `p3_18_18_18_rescaled_v2: [0, 2, 2, 2]` through `mod 2,187` (for `nt > 60,000` that script took $|G_7|/|G_6|$ without materializing $L_7$ or checking `IsAbelian`/`Exponent`). None of its output files have been opened, `L_7`'s group structure and the remaining `(a)` families at `mod 2,187` have not been computed, and **`mod 6,561` ($k = 8$) has never been computed anywhere**.

---

## 1. Structural Theorems Derived Before Run

Let $\mathcal{O}_k \subset (\mathbb{Z}/3^k \mathbb{Z})^3$ be an `(a)` orbit through $p_0 = (x_0, x_0, x_0)$ with $m := v_3(x_0) \ge 1$ ($k \ge 2m + 1$), $G_k = \langle C, \sigma \rangle$, and $L_k := \ker(G_k \to G_{k-1})$.

### 1.1 Theorem 1 — Every Step Layer $L_k$ ($k \ge m + 2$) Is Elementary Abelian of Exponent Dividing `3`
For $k \ge m + 2$, every $g \in L_k$ satisfies $g(p) \equiv p + 3^{k-1}\delta_g(p) \pmod{3^k}$. Because $3 \mid x, y$ everywhere on $\mathcal{O}_k$ and $k - 1 \ge m + 1$, $L_k \le \ker(G_k \to G_{m+1}) = \ker(G_k \to S_4)$, so $Dg(p) \equiv I_3 \pmod 3$ identically on $\mathcal{O}_k$. Consequently $\delta_g(p + 3^{k-1}u) \equiv \delta_g(p) \pmod 3$ depends only on $\bar{p} = p \bmod 3^{k-1} \in \mathcal{O}_{k-1}$, and for all $g, h \in L_k$:
$$(h \circ g)(p) \equiv h\big(p + 3^{k-1}\delta_g(\bar{p})\big) \equiv p + 3^{k-1}\big(\delta_g(\bar{p}) + \delta_h(\bar{p})\big) \pmod{3^k}.$$
Thus $g \mapsto \delta_g$ embeds $L_k$ injectively into $\mathrm{Maps}(\mathcal{O}_{k-1}, \mathbb{F}_3^3)$, proving unconditionally for **every $k \ge m + 2$** (in particular for $729 \to 2,187$ on `(3,3,3)`) that **$L_k \cong \mathbb{Z}_3^{d_k}$ is elementary abelian**. Combined with `AX-L3`'s $|G_{2187}|/|G_{729}| = 3^7$, **the step from `729` to `2,187` on `(3,3,3)` is elementary abelian $\mathbb{Z}_3^7$ of rank `7`**.

### 1.2 Theorem 2 — Valuation Delay Law Across Rescaled `(a)` Families ($m = v_3(p_0) \ge 2$)
Writing $p = 3^m u$ with $u_i = \varepsilon_i u_0 + 3^m t_i$ ($\varepsilon_i \in \{\pm 1\}$), the move $\sigma(3^m u) = 3^m(u_2, u_1, 3^m u_1 u_2 - u_3 \bmod 3^{k-m})$ expands as
$$3^m u_1 u_2 = 3^m \varepsilon_1 \varepsilon_2 u_0^2 + 3^{2m} u_0(\varepsilon_1 t_2 + \varepsilon_2 t_1) + 3^{3m} t_1 t_2.$$
Multiplying by $3^m$, the leading cube-parity shift $3^{2m}\varepsilon_1\varepsilon_2 u_0^2$ enters at $k = 2m + 1$ (`rank 2`), while the linear $t$-term $3^{3m} u_0(\varepsilon_1 t_2 + \varepsilon_2 t_1)$ cannot affect the dynamics until $k \ge 3m + 1$ (`and its non-abelian commutator jump to rank 3 occurs at k = 3m + 2`). Hence for $m = 2$ (`(9,9,9), (18,18,18), ...`), the step rank is **`2` across all three steps $k = 5, 6, 7$ (`mod 243, 729, 2,187` — so rank `2`, not `7`, from `729` to `2,187`)**, and jumps to **`3` at $k = 8$ (`mod 6,561`)**.

### 1.3 Theorem 3 — Monotonicity ($d_k \ge d_{k-1}$) & The Symplectic Lie–Lazard Obstruction to Settling at `7` Forever
1. **Monotonicity (`Cubing Injection`):** For $k \ge m + 3$ (so $2(k-2) \ge k$ and $k - 2 \ge m + 1$) and any $\tilde{g} \in \ker(G_k \to G_{k-2})$, write $\tilde{g}(p) \equiv p + 3^{k-2}\Phi(p) \pmod{3^k}$. Since $D\tilde{g}(p) \equiv I_3 + 3M_{\tilde{g}}(p) \pmod 9$, iterating three times gives
   $$\tilde{g}^3(p) \equiv p + 3\cdot 3^{k-2}\Phi(p) + (0 + 1 + 2)\cdot 3^{k-1} M_{\tilde{g}}(p)\Phi(p) \equiv p + 3^{k-1}\Phi(p) \pmod{3^k}.$$
   Thus $\wp_k : L_{k-1} \hookrightarrow L_k$, $(\tilde{g} \bmod N_{k-1}) \mapsto (\tilde{g}^3 \bmod N_k)$, is **injective**, proving **$d_k \ge d_{k-1}$ for all $k \ge m + 3$** (so $d_k \ge 7$ for all $k \ge 6$ on $m = 1$).
2. **Why $d_k$ cannot remain `7` as $k \to \infty$ (`Symplectic Lie–Lazard Obstruction`):**
   - Over $\mathbb{Z}$, $\mathrm{PSL}_2(\mathbb{Z}) = \langle C, \sigma \rangle$ acts faithfully on the infinite Markoff tree $\mathcal{O}_{\mathbb{Z}}(3,3,3)$, which is Zariski-dense in $X : x^2 + y^2 + z^2 - xyz = 0$, so $\bigcap_{k \ge 2} \ker(\mathrm{PSL}_2(\mathbb{Z}) \to G_k) = \{1\}$, embedding the free group $F_5 = \ker(\mathrm{PSL}_2(\mathbb{Z}) \to S_4)$ faithfully into $\widehat{G} = \varprojlim_k G_k$.
   - Both $C$ and $\sigma$ preserve $f$ with ambient Jacobian determinant $+1$, hence preserve the Poincaré residue symplectic $2$-form $\Omega = \frac{du_1 \wedge du_2}{\partial \tilde{f}/\partial u_3}$ on the smooth $3$-adic surface locus.
   - If $d_k = 7$ held for **all** $k \ge 6$, then $|K_k| = 3^{7k - 28}$ would have linear exponent growth, so by Lazard's / Lubotzky–Mann's theorem $\widehat{G}$ would be a `7`-dimensional $3$-adic analytic Lie group acting faithfully by symplectic transformations on a connected 2-dimensional $3$-adic analytic manifold, giving a `7`-dimensional Lie subalgebra $\mathfrak{g} \subset \mathrm{Vect}_\Omega(2)$ over $\overline{\mathbb{Q}}_3$.
   - By Sophus Lie's classification of finite-dimensional Lie algebras of divergence-free (symplectic) vector fields in two variables, the **only** non-solvable algebras have dimension `3` ($\mathfrak{sl}_2$) or `5` ($\mathfrak{asl}_2 = \mathfrak{sl}_2 \ltimes \mathbb{A}^2$), whereas every divergence-free Lie algebra of dimension $\ge 6$ is solvable — impossible because $\widehat{G}$ contains the non-solvable free group $F_5$.
   - Just as $d_3 = d_4 = 2$ plateaued for two steps before $[a,b] \in N_4 \setminus N_5$ woke up at $k = 5$, $d_6 = d_7 = 7$ means the next commutator/degree terms lie in $N_7$, not that they vanish in $N_\infty$.

---

## 2. Pre-Registered Computational Predictions (`L1`–`L4`)

1. **`L1` (`L_7` on `(3,3,3)` at `mod 2,187`):** Explicit materialization of $L_7 = \ker(G_{2187} \to G_{729})$ in GAP confirms `Size(L_7) = 2,187 = 3^7`, `IsAbelian(L_7) = true`, and `Exponent(L_7) = 3` (`elementary abelian` $\mathbb{Z}_3^7$).
2. **`L2` (`Other (a) Families at mod 2,187 and mod 6,561`):**
   - **`L2a` ($v_3 = 1$ `(a)` families at `mod 2,187`):** Across representative `472,392`-point `(a)` orbits covering all `6` `mod 81` `(a)` families (`(3,3,3), (3,3,30), (3,3,33), (6,6,6), (3,3,24), (3,3,39)`), **all `6 / 6`** have $|G_{2187}| = 251,048,476,872 = 3^7 |G_{729}|$, elementary abelian step layer $\mathbb{Z}_3^7$ (`rank 7`), and $|\mathrm{Fix}_C(\mathcal{O}_{2187}/K_\psi)| = 3$.
   - **`L2b` ($v_3 = 2$ rescaled `(a)` families through `mod 6,561`):** On `(9,9,9)` and `(18,18,18)`, the step rank from `729` to `2,187` is **`2`** (`not 7`), and at **`mod 6,561` ($k = 8$, `52,488` pts)** it jumps from **`2` to `3`** (`confirming Theorem 2's k = 3m + 2 = 8 formula`).
3. **`L3` (`Markoff Orbit (3,3,3) at mod 6,561`, $k = 8$, $|\mathcal{O}_{6561}| = 4,251,528$):**
   - Computing the exact step rank $d_8 = \dim_{\mathbb{F}_3}(L_8)$ via exact polycyclic relator evaluation of $G_7$ on $\mathcal{O}_{6561}$ + $\mathbb{F}_3[G_7]$ normal-closure Gaussian elimination (`validated first by reproducing d_5 = 3, d_6 = 7, d_7 = 7`), we predict **$d_8 > 7$** (`the rank jumps above 7 at mod 6,561, refuting "settles at 7"`). *(If $d_8 = 7$ still holds on a longer plateau at $k = 8$, we will report `L3` failed at $k = 8$ and test $k = 9$, `mod 19,683`, if memory allows.)*

0 of 19.
