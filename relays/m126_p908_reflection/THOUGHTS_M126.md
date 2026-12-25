# Thoughts on `M126` (`P-908`): Why `k = 3`, `k = 4`, and `k = 6` Do Not Fit Together on Any Closed Tick

*Open mathematical note responding to `M126` (`P-908`, `origin/main @ 6630d7274`). Not a card, not a claim; strictly `0 of 19`. Script: [`p908_probe.py`](./p908_probe.py).*

---

## 1. Where the Numbers `8, 5, 11, inf` Come From

On the abelianized fibre $\mathbb{Z}^2$, the single tick acts by $F = \bigl(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\bigr)$ with characteristic polynomial $x^2 - x - 1$. Setting $T^k = 1$ gives the abelianized quotient order:
$$|\det(F^k - I)| = |L_k - 1 - (-1)^k| = 1,\; 1,\; 4,\; 5,\; 11,\; 16,\; 29,\; 45,\; \dots \quad (k = 1, 2, 3, 4, 5, 6, 7, 8),$$
where $L_k = \operatorname{tr}(F^k)$ is the $k$-th Lucas number (`p908_probe.py`).

- **Even $k = 2n$** ($n = 1, 2, 3, \dots$) is geometric: $G_F / \langle\!\langle T^{2n} \rangle\!\rangle$ is the quotient by the Gieseking involution $T$ of the **$n$-fold cyclic branched cover of $S^3$ over the figure-eight knot $4_1$**:
  - $n = 2$ ($k = 4$): the 2-fold branched cover of $4_1$ is the spherical Lens space $L(5, 2)$ ($\pi_1 = \mathbb{Z}_5$), so $G_F / \langle\!\langle T^4 \rangle\!\rangle \cong \mathbb{Z}_5 \rtimes \mathbb{Z}_4$, where $F$ multiplies $\mathbb{F}_5$ by the root $3$ of $x^2 - x - 1 \equiv 0 \pmod 5$ (and $3^2 \equiv -1 \pmod 5$ splits functions on $\mathbb{F}_5$ into `3 + 2`).
  - $n = 3$ ($k = 6$): the 3-fold branched cover of $4_1$ is the flat Hantzsche–Wendt manifold, quotienting to crystal 205 (`P a -3`).
  - $n \ge 4$ ($k \ge 8$): hyperbolic 3-orbifolds (Thurston).
- **Odd $k$** ($k = 3, 5, \dots$) is purely algebraic (not a 3-orbifold filling, since an orientation-reversing fixed point in $O(3)$ always has even order $2n$): at $k = 3$, the abelianization has order `4` ($\mathbb{Z}_2^2$) and the non-abelian fibre is $Q_8$ (order `8`), giving $2T = Q_8 \rtimes \mathbb{Z}_3$.

---

## 2. Exact Mod-4 Mutual Exclusion Between `k = 4` (the `5`) and `B2064`'s Closed Tick

- **$k = 3$ fits inside $k = 6$** because $3 \mid 6$: $Q_8 \rtimes \mathbb{Z}_3$ is a quotient of crystal 205 (`P a -3`), which is why the common-point doublet lives on the crystal.
- **$k = 4$ NEVER fits inside ANY closed orbifold of the tick that carries `B2064`'s quarter-turn doublet:**
  - For $\mathbb{Z}_5 \rtimes \mathbb{Z}_4$ ($k = 4$) to be a quotient of $G_F / \langle\!\langle T^k \rangle\!\rangle$, we must have $4 \mid k$, i.e. **$k \equiv 0 \pmod 4$**.
  - By `B2064` Theorem 1, closing the quarter-turn doublet ($\theta = 1/4$) on the tick ($b = 1/6$) requires $n$ to be an **odd** multiple of $3$: $n = 3, 9, 15, \dots$, so **$k = 2n = 6, 18, 30, \dots \equiv 2 \pmod 4$** (the same holds on unturned runs $b = 0$, where $n$ is odd $\implies k = 2n \equiv 2 \pmod 4$).
  - Even at $k = 12 = \operatorname{lcm}(3, 4, 6)$ (where $k = 3, 4, 6$ all divide $12$!), $n = 6$ fails Theorem 1 ($6(1/2 \pm 1/3) \equiv 0 \pmod 1$).

So **$k \equiv 2 \pmod 4$ vs $k \equiv 0 \pmod 4$** is the exact one-line reason why the `5` from $k = 4$ and the closed quarter-turn doublet of `B2064` cannot coexist on *any* closed orbifold of the tick (they meet only in the open Gieseking group $G_F$ at $k = \infty$, which explains why `B2063`/`B2064` had to set the moves' action on the `5` to still).

*(Small contrast: on a quarter-turn run such as `L L P` with $b = 1/8$, Theorem 1 closes at $n = 2, 6, 10, \dots \implies k = 2n = 4, 12, 20, \dots \equiv 0 \pmod 4$, though there $|\det((L^2 P)^4 - I)| = 32$, not `5`.)*
