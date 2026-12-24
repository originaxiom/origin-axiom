# Card M96 — One Phase Over All of $K$ (Blind, P-900, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `7c535fac5` with explicit pass/fail criteria before writing or running any code; unchanged since).
- **Blind rule upheld:** `main`'s sealed answer (`0c8408e2...`) was not searched for or inspected; no other seat was consulted.
- **Computation & outputs:** [m96_phase_over_kernel_k.py](m96_phase_over_kernel_k.py), [m96_phase_over_kernel_k_run.json](m96_phase_over_kernel_k_run.json), and `plate-data/1` figures [m96_longer_runs_whole_fraction.plate-data.json](m96_longer_runs_whole_fraction.plate-data.json) and [m96_shortest_runs_net_gens.plate-data.json](m96_shortest_runs_net_gens.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**).

---

## 1. First Homology of $K$ as an $S_4$-Module, Shortest Odd Runs, and $L^4$

By exact Reidemeister–Schreier abelianization + exact integer Smith Normal Form of $K = \ker(\mathrm{PGL}_2(\mathbb{Z}) \twoheadrightarrow O \cong S_4)$ (`49` Schreier generators, `120` lifted relators from $\mathrm{PGL}_2(\mathbb{Z}) = \langle S, U, P \mid S^2 = U^3 = P^2 = 1,\ PSP = S,\ PUP = U^{-1} \rangle$, `Rmat @ V_free == 0` verified exactly):

- **$H_1(K; \mathbb{Z}) \cong \mathbb{Z}^3$ (rank `3`, torsion-free)**, carrying the **3D cube rotation representation $\mathbf{3}_{\text{rot}}$** of $O \cong S_4 \subset \mathrm{SO}(3)$ ($\det M_L = \det M_P = \det M_{LP} = +1$).
- Realized canonically as the **BCC lattice** $\Lambda_{\text{BCC}} = \{(x, y, z) \in \mathbb{Z}^3 : x \equiv y \equiv z \pmod 2\}$:
  - **Shortest odd runs ($(LP)^3$ and its images under the moves):** The **`8` body diagonals $(\pm 1, \pm 1, \pm 1)$** (`4` axes up to sign: $v_1 = (1, 1, 1) = [(LP)^3]$, $v_2 = (1, -1, -1)$, $v_3 = (-1, 1, -1)$, $v_4 = (-1, -1, 1)$, satisfying $v_1 + v_2 + v_3 + v_4 = 0$; any `3` form a $\mathbb{Z}$-basis of $H_1(K; \mathbb{Z})$).
  - **$L^4$ (and its images under the moves):** The **`6` face axes $(\pm 2, 0, 0), (0, \pm 2, 0), (0, 0, \pm 2)$** (with $[L^4] = (0, 0, 2)$, and $(2,0,0) + (0,2,0) + (0,0,2) = 2(1,1,1)$ matching the $\mathbb{R}P^2 \setminus \{3\text{ pts}\}$ relation $c_1 c_2 c_3 \gamma^2 = 1$).
  - **Tick $LP$:** Acts by the exact cyclic coordinate permutation $M_{LP}(x, y, z) = (y, z, x)$ (`order 3`, fixing $v_1 = (1, 1, 1)$ and cycling $v_2 \to v_3 \to v_4 \to v_2$).

---

## 2. Homomorphisms $\psi : K \to \mu_5$ Giving One Whole Generation on Every Shortest Odd Run

Writing $\psi(x, y, z) = \omega_5^{a x + b y + c z}$ for $(a, b, c) \in (\mathbb{Z}/5\mathbb{Z})^3$ (`125` total homomorphisms), each shortest odd run $v_i$ carries one whole generation (of either hand) iff $\langle (a, b, c), v_i \rangle \in \{2, 3\} \pmod 5$. Because $v_1 + v_2 + v_3 + v_4 = 0$, exact `2` of the `4` must take `2` and `2` must take `3`. Exhaustive check over all `125` homomorphisms yields **exact `6` solutions** — the **`6` face axes**:
$$(a, b, c) \in \{(2, 0, 0),\ (3, 0, 0),\ (0, 2, 0),\ (0, 3, 0),\ (0, 0, 2),\ (0, 0, 3)\} \pmod 5.$$

---

## 3. Action of One Tick $LP$ on Those `6` $\psi$'s

- $LP$ acts by cycling the three coordinates, partitioning the `6` solutions into **two 3-cycles**:
  - $\mathcal{O}_+ = \{(2, 0, 0),\ (0, 2, 0),\ (0, 0, 2)\}$,
  - $\mathcal{O}_- = \{(3, 0, 0),\ (0, 3, 0),\ (0, 0, 3)\}$.
- **Does `LP` keep any fixed?** **NO (`0` fixed points).**

---

## 4. Minimal Tick-Invariant Collection of Whole-Generation Copies and Net Counts

- Because every orbit of $LP$ on the `6` whole-generation $\psi$'s has length `3`, a tick-invariant collection requires **at least `3` copies** (one full 3-cycle, $\mathcal{O}_+$ or $\mathcal{O}_-$).
- **Net generation counts on the `4` shortest odd runs $(v_1 = (LP)^3,\ v_2,\ v_3,\ v_4)$:**
  - For $\mathcal{O}_+$: **`(+3, -1, -1, -1)`** — **net `3` generations on $(LP)^3$** (all `3` copies add with the same hand), and **net `1` generation of the opposite hand** on each of the other `3` shortest odd runs (`+1 - 1 - 1 = -1`).
  - For $\mathcal{O}_-$: **`(-3, +1, +1, +1)`** (opposite overall hand).

---

## 5. Continuous Circle Phase $\phi : K \to \mathbb{R}/\mathbb{Z}$ Acting by Hypercharge $6Y$

Parameterizing $\phi$ by its values $(s_1, s_2, s_3, s_4)$ on $(v_1, v_2, v_3, v_4)$ subject to $s_1 + s_2 + s_3 + s_4 \equiv 0 \pmod 1$:

- **Inside `B2056`'s range $(1/6, 1/4) \cup (3/4, 5/6)$:** Four values in $(1/6, 1/4)$ sum to $(2/3, 1)$ (no integer); three in $(1/6, 1/4)$ and one in $(-1/4, -1/6)$ sum to $(1/4, 7/12)$ (no integer). Thus exact `2` must be positive and `2` negative, splitting the solution space into **exact `6` disjoint open components** (`++--`, `+-+-`, `+--+`, `-++-`, `-+-+`, `--++`) thickened around the `6` $\mu_5$ solutions. $LP$ permutes these `6` components in two 3-cycles with **`0` fixed points**, so a tick-invariant collection **still requires at least `3` copies** and gives **net `(+3, -1, -1, -1)`** (or `(-3, +1, +1, +1)`).
- **At the edge $\{1/4, 3/4\}$:** Four copies of $1/4$ sum to $1 \equiv 0 \pmod 1$! There are `8` solutions total and **`2` fixed points of $LP$**: $(1/4, 1/4, 1/4, 1/4)$ and $(3/4, 3/4, 3/4, 3/4)$. Thus at the edge, **minimum `1` copy** is kept by the tick (giving $Q, L$ one hand and $u, d, e, \nu^c$ on the wall across all `4` shortest runs). Stepping off the edge into $(1/6, 1/4)$ destroys the fixed point and forces **`3` copies**.

---

## 6. What Is Put In, and What Happens on Longer Runs of $K$

- **What happens on longer odd runs of $K$:** Across all **`132`** cube-unturned odd cyclic runs up to $N = 15$ (every odd run has all `3` BCC coordinates $(x, y, z)$ odd), a copy $\psi = (2, 0, 0)$ stays whole iff $x \equiv \pm 1 \pmod 5$; when $x \equiv \pm 2 \pmod 5$ it splits $\mathbf{10}$ opposite to $\mathbf{\bar 5}$, and when $x \equiv 0 \pmod 5$ it hits the wall (`0`).
  - Only **`17` of `132`** runs keep all `3` copies of $\mathcal{O}_+$ whole (`1/1` at $N=3$, `0/1` at $N=7$, `1/4` at $N=9$, `1/7` at $N=11$, `5/28` at $N=13$, `9/91` at $N=15$, approaching $(2/5)^3 = 8/125 = 6.4\%$ asymptotically): `6` give net `+3`, `7` give net `+1`, `4` give net `-1`.
  - The remaining **`115` of `132`** runs have at least one split or walled copy (e.g., `(LP)^9 = (3, 3, 3)` splits all `3` copies; `(LP)^15 = (5, 5, 5)` walls all `3` copies).
- **What is put in:** (1) $\Lambda^{\text{even}}(\mathbb{C}^5)$ and its half-choice (`1` copy vs `2`), (2) demanding wholeness on the `4` shortest odd runs (selecting the `6` face-axis $\psi$'s), and (3) demanding invariance under the tick $LP$ (which forces `3` copies and net `3` on $(LP)^3$ without invoking `I-31`, while failing to keep all `3` copies whole on `~93.6%` of longer runs in $K$).

---

## 7. Verdict Against Pre-Registered Pass / Fail Criteria (`7c535fac5`)

All `6 / 6` pre-registered expectations (**E1–E6**) **PASS 100%**. Strictly `0 of 19`, blind.
