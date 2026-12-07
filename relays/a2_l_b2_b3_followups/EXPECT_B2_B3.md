# Pure Listening Follow-Up `A2-L-B2-B3` — Pre-Registered Expectations for `H16` (Product Replacement $\Gamma_n(G)$) and `H17` (Heisenberg Prime Tower) (`0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Protocol:** Expectations committed **prior** to running any `A2-L-B2-B3` computation. Pure mathematics in the objects' own terms only; **no Claim Card**, **0 of 19**, **whole-family baselines**, **`plate-data/1`** attached beside outputs (`M97`).

---

## 1. Module B2 (`H16`) — Product Replacement Graphs $\Gamma_n(G) = \operatorname{Epi}(F_n, G) / \operatorname{Aut}(G)$

- **Prior (`H16`):** Tested $S_3, Q_8, D_4, A_4, 2T, S_4, A_5$ at $n = 2$ and $S_3..2T$ at $n = 3$: only $(Q_8, n = 2)$ had a 1-point class; $(A_5, n = 2)$ split into `2` $T$-systems (`10 + 9`), separated by commutator order $\operatorname{ord}([a, b])$.
- **Planned push:**
  1. Extend **$n = 2$** across the larger finite family: **`S_3, Q_8, D_4, D_5, D_6, A_4, 2T, S_4, A_5, SL(2, 5)=2I (120), S_5 (120), PSL(2, 7) (168)`** (and `A_6 (360)` if tractable via canonical conjugacy + commutator binning), computing exact component counts ($T$-systems), component sizes, diameters, and **normalized adjacency spectral gaps** $1 - \lambda_2/k$ on each largest component.
  2. Extend **$n = 3$** to **`S_4` (`24`) and `A_5` (`60`)** (and `D_5`, `D_6`), and **$n = 4$** to **`S_3, Q_8, D_4, A_4, 2T`**.
- **Open listening questions:**
  - Does $A_5$'s $10 + 9$ $T$-system split at $n = 2$ **collapse to 1 component at $n = 3$** (Pak–Wigderson stabilization at $n \ge 3$), or remain split?
  - How many $T$-systems appear for $2I = \operatorname{SL}(2, 5)$ (`120`), $S_5$ (`120`), and $\operatorname{PSL}(2, 7)$ (`168`) at $n = 2$, and is commutator conjugacy class / order still sufficient to separate all components?
  - How does the spectral gap of the product replacement random walk vary across rank $n = 2, 3, 4$ and group structure (solvable vs simple)?

## 2. Module B3 (`H17`) — Heisenberg Prime Tower & Symplectic Rank-4 Operators

- **Prior (`H17`):** At $g = 1$ ($n = 2$ records, $\mathbb{F}_p^2 \setminus \{0\}$), $[W_+, W_-] = 0$ held at all primes $p \in \{2, 3, 5, 7, 11\}$, `fix_C3 = 2` only at $p = 3$, and exact even-moment halving held only at $p = 3$.
- **Planned push:**
  1. Push **$g = 1$** across **$p \in \{2, 3, 5, 7, 11, 13, 17, 19\}$**: compute exact `[W_+, W_-]`, `C_3`-fixed points, FULL eigenvalue spectra of `W_6`, `W_+`, `W_-`, and spectral gaps!
  2. Push **$g = 2$** ($n = 4$ records, $\mathbb{F}_p^4 \setminus \{0\}$, sizes `15, 80, 624` for **$p \in \{2, 3, 5\}$**) using the canonical `Sp(4, \mathbb{Z})` transvection & order-3/order-5 lifted symmetries: test `[W_+, W_-] = 0` at $g = 2$, exact fixed-point counts, and full spectrum across $p = 2, 3, 5$!
- **Open listening questions:**
  - How does the gap of `W_6` on $\mathbb{F}_p^2 \setminus \{0\}$ scale with $p$ ($p = 2..19$ — expander vs collapsing)?
  - At higher rank $g = 2$ ($\mathbb{F}_p^4 \setminus \{0\}$), does `[W_+, W_-] = 0` persist for natural transvection splits, and what distinguishes $p = 2, 3, 5$ in the `g = 2` spectrum?

0 of 19.
