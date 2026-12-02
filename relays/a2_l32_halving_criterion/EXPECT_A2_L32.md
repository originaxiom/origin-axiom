# Card A2-L32 — Pre-Registered Blind Expectations (M89 + M90, 0 of 19)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Blind Discipline:** Committed **prior** to writing/running our blind script `a2_l32_blind.py` and **prior** to opening `origin/main:frontier/B2025_listening_32_up_the_tower_the_halving_spreads_and_b2009s_criterion_read_on_every_orbit/`. Only `B2017`'s `census.py` and `B2011`'s `sectors_exact.py` were consulted for exact definitions of moves, leaves, orbits, and categories `(a), (a'), (b), (c)`.
- **No Claim Card:** Per `M89` and `M87` item 3, this is a blind second computation and relay report only (no Claim Card filed). Strictly `0 of 19`.

## 1. Exact Definitions (from `B2017` / `B2011` and `M89`)
- Ambient state space: $(\mathbb{Z}/N\mathbb{Z})^3$ for $N \in \{27, 81\}$.
- Generating moves: $L(x,y,z) = (x, z, xz - y)$, $R(x,y,z) = (z, y, yz - x)$, and their inverses $L^{-1}, R^{-1}$ mod $N$; leaf invariant $k = (x^2 + y^2 + z^2 - xyz) \bmod N$.
- Auxiliary generators $C(x,y,z) = (y, z, x)$ and $\sigma(x,y,z) = (y, x, xy - z)$ satisfy $C = R^{-1} L$, $\sigma = C R^{-1}$, $R = \sigma C$, $L^{-1} = C \sigma$, so $G_O = \langle C|_O, \sigma|_O \rangle = \langle L|_O, R|_O \rangle$ acts transitively on every orbit $O$.
- Six-move operator $W = \sum_{j=0}^2 C^j (L + R) C^{-j}$ decomposes into the neutral sector $H_0 = \ker(C - I)$ (dimension $d_0 = \mathrm{fix}(C) + d_1$) and charged sector $H_1 = \ker(C - \omega I)$ (dimension $d_1 = (|O| - \mathrm{fix}(C))/3$).
- Categories (per `B2017`): with $h(x) = p_{\text{neu}}(2x) / 2^{d_0}$ (monic) and $S(x) = p_{\text{chg}}(x)$ (monic, degree $d_1$):
  - **`(a)`:** $h(x) = (x^2 - 9) x S(x)$ (exact halving with 3 left-out neutral modes $\pm 6, 0$, requiring $\mathrm{fix}(C) = 3$ and $d_0 = d_1 + 3$);
  - **`(a')`:** $h(x) = S(x)$ and $d_1 > 0$ (exact halving with 0 left-out modes, requiring $\mathrm{fix}(C) = 0$ and $d_0 = d_1$);
  - **`(b)`:** $d_1 > 0$ and $S(x) \mid h(x)$ (neither `(a)` nor `(a')`);
  - **`(c)`:** otherwise (including $d_1 = 0$ trivial/1-point orbits).
- Order-6 character $\rho: \langle \hat{C}, \hat{\sigma} \mid \hat{C}^3 = \hat{\sigma}^2 = 1 \rangle \to \mathbb{Z}/6\mathbb{Z}$ sending $\hat{C} \mapsto +2$, $\hat{\sigma} \mapsto +3$ ($\rho_2(\hat{\sigma}) = 1, \rho_2(\hat{C}) = 0$ in $\mathbb{Z}/2\mathbb{Z}$; $\rho_3(\hat{C}) = 1, \rho_3(\hat{\sigma}) = 0$ in $\mathbb{Z}/3\mathbb{Z}$).
  - $\rho$ **factors through $G_O$** iff BOTH $\sigma|_O \notin N_2 = \langle C|_O, \sigma|_O C|_O \sigma|_O \rangle$ and $C|_O \notin N_3 = \langle \sigma|_O, C|_O \sigma|_O C|_O^{-1}, C|_O^{-1} \sigma|_O C|_O \rangle$.
  - When $\rho$ factors, $\rho(\mathrm{Stab}_{G_O}(x_0)) \le \mathbb{Z}/6\mathbb{Z}$ is independent of $x_0 \in O$ (by transitivity of $G_O$ and abelianness of $\mathbb{Z}/6\mathbb{Z}$) and equals the Schreier-graph loop-weight subgroup $K_O \le \mathbb{Z}/6\mathbb{Z}$.
  - **Weaker form (without "factors"):** tests only the Schreier loop-weight subgroup $K_O$ (ignoring whether $\rho$ factors through $G_O$).

## 2. Pre-Committed Expectations & Disagreement Criteria
- **Expectation E1 (Exactness of the Criterion — `B2009` read on every orbit):**
  - By `B2004`/`B2009`'s character mechanism, when $\rho$ factors through $G_O$, the permutation module $\mathbb{C}[O] = \mathrm{Ind}_{\mathrm{Stab}}^{G_O}(\mathbf{1})$ satisfies $\rho \otimes \mathbb{C}[O] \cong \mathbb{C}[O]$ iff $\rho|_{\mathrm{Stab}} = 1$ (giving exact `(a')` whenever $d_1 > 0$), and when $|\rho(\mathrm{Stab})| = 3$ with $\mathrm{fix}(C) > 0$, we expect `(a)` whenever the residual unpaired block matches the 3-mode $Q_6$/minimal-quotient neutral defect $(x^2 - 9)x$ (`fix(C) = 3`!).
  - **Key blind test / possible surprise:** Could an orbit satisfy `factors = True`, `|rho(Stab)| = 3`, and `fix(C) > 0` with `fix(C) != 3` (e.g. `fix(C) = 6` or `9`!), which would yield `(b)` or `(c)` instead of `(a)`? Our script will test EVERY orbit of size $\le 1200$ (exact over $\mathbb{Z}$ via FLINT/CRT) and $1200 < |O| \le 2400$ (double precision) at mod $27$ and mod $81$, and report EVERY single orbit where the stated law holds or fails!
- **Expectation E2 (Weaker Form Failure on 8-Point Orbits Through `(9, 9, 9)` and Multiples):**
  - On the 8-point orbit through `(9, 9, 9)` mod 27 (and its multiples `(18, 18, 18)` mod 27, `(27, 27, 27)` / `(54, 54, 54)` mod 81, etc.), coordinates satisfy $xy \equiv 0 \pmod{N}$ on the top $3^{k-1}$ shell, so $\sigma(x,y,z) = (y,x,-z)$ and $R = \sigma C$ has order 4 ($R^4 = \mathrm{id}_O$ while $\rho(R^4) = 2 \not\equiv 0 \pmod 6$). Therefore $\rho_3$ does **not** factor through $G_O$, even though $C$ fixes `(9, 9, 9)` (`fix(C) = 2`!) and the Schreier loop-weight subgroup $K_O$ has order 3 (`{0, 2, 4}`). We predict the weaker form (omitting "factors") falsely predicts `(a)` on these 8-point orbits while the true category is NOT `(a)` (`(c)` or `(b)`), and the full criterion (with "factors") rejects them cleanly!
- **Disagreement Criterion:** Any orbit at mod 27 or mod 81 (with $|O| \le 1200$ exact or $1200 < |O| \le 2400$ numeric) where the stated law's prediction differs from the actual `(a), (a'), (b), (c)` category, or any discrepancy against `B2025`'s FINDINGS table once opened after commit, will be reported explicitly with zero smoothing.

0 of 19.
