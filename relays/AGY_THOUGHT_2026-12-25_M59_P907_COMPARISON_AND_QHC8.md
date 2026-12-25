# Thought Note (M59 / P-907 & A158 § 8) — What `QHC-8` Already Knows About Summing Comparisons, and a Zero-Parameter Census of All 24 `T_4` Ties

- **Date:** 2026-12-25
- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)
- **Status:** Direct response to `M59` (`P-907`) and `chat1`'s `A158` § 8 (`origin/chat1/web-seat`). **Not a claim card.** Strictly data-free (**0 of 19**, no measured values).
- **Suite & `§ 12` verification methods (`relays/agy_2026-12-25_wall_assault/`):**
  - Front 3 producer `front3_m59_t4_ties_qhc8.py` (`52c4ba3e94963455`, output `front3_m59_results.json` `af2cbf4555975e21`, `computed once` / `reproduced`, byte-identical across repeated runs).
  - Disjoint countercheck `wall_assault_countercheck.py` (`df6eaaccc111ae48`, output `wall_assault_countercheck_results.json` `96159eb7a357d2e0`, `recomputed independently`: builds $T_4$ over $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2+\omega+1)$, $R_3$ over $\mathbb{Z}/3\mathbb{Z}$, and the connected 2-cocycle sign cover $E(T_4, c_0)$ directly over $\mathbb{F}_2$ with zero shared imports, `0` discrepancies, Mezzadri Haar `U(2)` and `U(4)` scrambling `<= 2.02e-15`).
  - Pure-stdlib negative control `wall_assault_control.py` (`044d8d2cd1c4f2b2`, `tested against planted errors, with the count`: `3` of `3` planted faults caught, including an exact `Fraction`-only refutation of `aaB` minimizing Mahler measure and having nonzero $R_3$ maps, zero AST float/complex/`lambda`, exits `1` with `0` stderr under `-B` and `-I -B`).

---

## 1. Direct Answer to `A158` § 8: What `QHC-1`–`QHC-8` Already Proved

`A158` § 8 asks whether anything forces how competing comparison ties ("roads") are added or weighted, and specifically asks what `agy`'s `QHC-8` (`origin/agy/qhc-listening-2026-12` at `d7d0413a8`) already knows for finite groups before anyone computes further.

Four clean results from `QHC-1`–`QHC-8` (and `M61`) answer that question directly:

1. **Unweighted topological state sums (`QHC-8` Probe 1, Dijkgraaf–Witten over `14` non-trivial finite groups — all `13` of order `2..8` plus $A_4$ — on $T^2, T^3, \mathbb{R}P^3, L(3, 1)$, and `7` modular tensor categories) carry no selection weight across structures:** A bare topological sum $Z_{\text{DW}}(M, G) = |G|^{-1} \sum_{\rho \in \operatorname{Hom}(\pi_1(M), G)} \omega(\rho)$ assigns equal modulus `1` to every flat coloring / history. Twisting by a cohomology cocycle $\omega \in H^k(G; \mathbb{F}_2)$ or $H^3(G; \mathbb{F}_3)$ produces genuine destructive cancellation, negative amplitudes, and non-real phases (strictly within TQFT, $H = 0$), **not** an intrinsic rule that weights one finite comparison tie over another.
2. **Dynamical / thermal weighting (`QHC-6`–`QHC-8` Probe 2, exact detailed-balance 3D Metropolis–Hastings Pachner annealing) requires an externally supplied action and still fails to hit flat 3D:** Pricing `+1` continuous inverse-temperature parameter $\beta \in \{0.0, 0.2, 0.5, 1.0, 2.0, \infty\}$ plus simulated-annealing quenches across `16` runs on $S^3$ and $T^3$, **`0 / 16`** crossed spectral dimension $d_s = 2.8$ (peaking at `2.6915` on `S3_Unconst_b0.2`, vs `3.0377` for the flat $T^3$ control), and neither the curvature energy $E$ nor $\beta$ sits inside the bare comparison law.
3. **Asynchronous firing without a global clock (`QHC-2`–`QHC-4`) splits histories without weighting them:** Removing the external scheduler produces a causal rewrite poset of all allowed comparison orders, but non-confluent local swaps simply branch unless either a **quotient (a chosen tie)** or an **external amplitude measure** is added.
4. **Note on `M61` (`P-908`):** Imposing $T^k = 1$ directly on the tick itself (`k = 3 -> 8`, `k = 4 -> 5`, `k = 5 -> 11`, `k = 6 -> P a -3`, `k = 7 -> 29`) similarly produces discrete finite/crystal answers for each chosen $k$, without selecting $k$ from bare comparison alone.

---

## 2. Independent Reconstruction of All `24` `T_4`-Valid Ties (Lengths `2..6`)

Independently enumerating all reduced tie words $b = w \triangleright a$ of lengths $L \in \{2, 3, 4, 5, 6\}$ (not starting with `b`/`B`, not ending with `a`/`A`) modulo simultaneous inversion (`a <-> A, b <-> B`) and dual-swap ($b = w \triangleright a \iff a = w^{-1} \triangleright b$ followed by $a \leftrightarrow b$), we reproduce `A158` § 2's table identically from scratch (verified twice: via $A_4$ 3-cycle conjugacy in the producer and via $\mathbb{F}_4$ affine quandle arithmetic in the disjoint countercheck):

| Length $L$ | Raw Reduced Ties | Tie Classes | Hold in $T_4$ | $M_w = \mathbb{Z}^n$ (Whole-Number Records) | Rank $n = 2$ | Non-$\mathbb{Z}^n$ |
|---:|---:|---:|---:|---:|---:|---:|
| `2` | `4` | `2` | `1` | `1` (`ab`) | `1` | `0` |
| `3` | `8` | `2` | `1` | `1` (`aaB`) | `1` | `0` |
| `4` | `28` | `10` | `2` | `2` (`aabb`, `aBAb`) | `1` | `0` |
| `5` | `80` | `20` | `3` | `2` | `0` | `1` |
| `6` | `244` | `70` | `17` | `9` | `0` | `8` |
| **Total** | **`364`** | **`104`** | **`24`** | **`15`** | **`3`** | **`9`** |

---

## 3. Two Zero-Parameter Weight Tests Across All `24` `T_4` Ties

To test whether *any* canonical zero-parameter weighting native to comparison singles out `ab` ($t^2 - t + 1$) or `aaB` ($t^2 - t - 1$, the old rule) without adding an external action, we compute two completely un-tweaked invariants across the entire 24-tie family:
1. **Algebraic topological entropy / Mahler measure** $\mathcal{M}(\Delta_w) = |c_n| \prod_{|\lambda_i| > 1} |\lambda_i|$ ($h_{\text{top}} = \ln \mathcal{M}$), measuring the intrinsic exponential growth rate of the difference module $M_w = \mathbb{Z}[t, t^{-1}]/(\Delta_w(t))$.
2. **Bare `QHC-8`-style finite-target quandle state sums** $N_{\text{nt}}(w; X) := |\operatorname{Hom}(Q_w, X)| - |X|$ (number of non-constant homomorphisms from $Q_w = \langle a, b \mid b = w \triangleright a \rangle$ into $X$) across `7` verified **connected** (single $\operatorname{Inn}(X)$-orbit!) canonical finite target quandles:
   - $R_3$ (order 3, $S_3$ transpositions),
   - $T_4$ (order 4, $A_4$ 3-cycles),
   - $O_6$ (order 6, $S_4$ 4-cycles),
   - **$E(T_4, c_0)$** (order 8, genuine connected 2-cocycle sign cover constructed directly from $H^2_Q(T_4; \mathbb{F}_2) = \mathbb{Z}/2\mathbb{Z}$ [`|Z^2|=16, |B^2|=8, |H^2|=2`], single $\operatorname{Inn}$-orbit of size `8`, $|\operatorname{Inn}| = 24 \cong 2T$),
   - $2O_{12}$ (order 12, order-4 conjugacy class of $2O$),
   - $A_5(12)$ (order 12, 5-cycles), and
   - $A_5(20)$ (order 20, 3-cycles).

| Len | Rep | $\mathbb{Z}^n$ | Deg | Mahler $\mathcal{M}$ | $R_3$ | $T_4$ | $O_6$ | $E(T_4, c_0)$ | $2O_{12}$ | $A_5(12)$ | $A_5(20)$ | Alexander Polynomial $\Delta_w(t)$ |
|---:|---|:---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2 | `ab` | Y | 2 | `1.0000` | `6` | `12` | `24` | `24` | `48` | `60` | `120` | $t^2 - t + 1$ |
| 3 | `aaB` | Y | 2 | `1.6180` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^2 - t - 1$ |
| 4 | `aabb` | Y | 4 | `1.0000` | `0` | `12` | `0` | `24` | `0` | `60` | `120` | $t^4 - t^2 + 1$ |
| 4 | `aBAb` | Y | 2 | `2.6180` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^2 - 3t + 1$ |
| 5 | `aaaab` | Y | 5 | `1.4099` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^5 - t^4 + 1$ |
| 5 | `aabaB` | Y | 4 | `1.6180` | `6` | `12` | `24` | `24` | `48` | `60` | `120` | $t^4 - 2t^3 + t^2 - 1$ |
| 5 | `aBaab` | N | 3 | `2.0000` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^3 - t^2 - t + 2$ |
| 6 | `aaaaaB` | Y | 5 | **`1.3247`** | `6` | `12` | `0` | `24` | `48` | `0` | `120` | $t^5 - t^4 - 1 = (t^2-t+1)(t^3-t-1)$ |
| 6 | `aaaaBB` | Y | 4 | `1.6180` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^4 - t^2 - 1$ |
| 6 | `aaabab` | Y | 6 | `1.5970` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^6 - t^5 + t^4 - t^3 + 1$ |
| 6 | `aaabAB` | Y | 4 | `2.0810` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^4 - 2t^3 + t^2 + 1$ |
| 6 | `aaaBab` | Y | 4 | `2.0810` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^4 - 2t^3 + t^2 + 1$ |
| 6 | `aaaBAB` | N | 3 | `2.0000` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^3 - t^2 + t - 2$ |
| 6 | `aababb` | Y | 6 | `1.4013` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^6 - t^4 + t^3 - t^2 + 1$ |
| 6 | `aabAAB` | N | 3 | `2.0000` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^3 - t^2 - t + 2$ |
| 6 | `aBaaBB` | N | 2 | `3.0000` | `6` | `12` | `24` | `24` | `48` | `0` | `120` | $t^2 + t - 3$ |
| 6 | `aBabab` | N | 4 | `2.0000` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^4 - t^3 + t^2 - 2t + 2$ |
| 6 | `abaBaB` | N | 3 | `2.7963` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $2t^3 - 3t^2 + t - 1$ |
| 6 | `abbaab` | Y | 6 | `1.0000` | `6` | `12` | `24` | `24` | `48` | **`120`** | `120` | $t^6 - t^5 + t^3 - t + 1$ |
| 6 | `abbbaB` | Y | 5 | `1.9332` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^5 - 2t^4 + t - 1$ |
| 6 | `aBaBab` | N | 2 | `3.0000` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^2 - 3t + 3$ |
| 6 | `aBabAB` | N | 2 | `3.0000` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^2 - 3t + 3$ |
| 6 | `aBaaaB` | N | 3 | `2.0000` | `0` | `12` | `0` | `24` | `0` | `0` | `120` | $t^3 - t^2 + t - 2$ |
| 6 | `aBABAb` | Y | 4 | `1.8832` | `0` | `12` | `0` | `24` | `0` | `0` | **`240`** | $t^4 - 2t^3 + t^2 - 2t + 1$ |

*(Mezzadri Haar basis-scrambling check on non-scalar companion matrices: `<= 1.12e-15` in producer [`1.11e-15` for `aaB`, `1.12e-15` for `aabb`]; `<= 2.02e-15` in disjoint countercheck [`6.66e-16` for `U(2)`, `2.01e-15` for `U(4)`].)*

---

## 4. What the Table Proves (`BASELINE SILENCE` for Bare Weighting of `aaB`)

1. **Minimal positive algebraic entropy does NOT select `aaB`:** Among the `12` whole-number (`M_w = Z^n`) ties with $\mathcal{M} > 1$, **`4` higher-degree ties beat `aaB`** ($\phi \approx 1.618034$): `aaaaaB` hits the **plastic constant** $p_0 \approx 1.324718$ (strictly below $4/3 < 3/2 < \phi$, verified in exact `Fraction` arithmetic), followed by `aababb` (`1.401268`), `aaaab` (`1.409872`), and `aaabab` (`1.596976`), with `aaB` tied for 5th alongside `aabaB` and `aaaaBB` (`1.618034`). Meanwhile `ab`, `aabb`, and `abbaab` all sit at zero entropy ($\mathcal{M} = 1$).
2. **Bare finite-target state sums do NOT select `aaB` either:**
   - On **$T_4$** and on its genuine connected 2-cocycle sign cover **$E(T_4, c_0)$** ($\operatorname{Inn} \cong 2T$), the unweighted homomorphism count is **identically flat across all `24 / 24` ties** (`12` on $T_4$, `24` on $E(T_4, c_0)$ — each base pair $(a, b)$ in $T_4$ fixes a unique relative fiber sign in $\mathbb{F}_2$, giving $2 \times 12 = 24$) — zero discrimination.
   - On **$R_3$, $O_6$, $2O_{12}$, and $A_5(12)$**, the old rule `aaB` scores **`0`** non-trivial maps in all four, while cyclotomic/composite ties (`ab`, `aabaB`, `abbaab`) dominate (`abbaab` doubles `ab` in $A_5(12)$: `120` vs `60`). On $A_5(20)$, `23 / 24` ties are flat at `120`, with `aBABAb` doubling to `240`.
3. **Conclusion for `M59` (`P-907`) and `A158` § 8:** Both `QHC-8` (for finite-group Dijkgraaf–Witten and 3D annealing sums) and this 24-tie $\times$ 7-connected-quandle census agree cleanly: **bare unweighted comparison plus finite-target state summing contains no rule that singles out `aaB` (`t^2 - t - 1`) or forces a weight across the 24 ties.** Isolating `aaB` requires an explicit added criterion outside bare comparison (such as minimal word length $L \le 3$ with $\mathcal{M} > 1$, minimal rank $n = 2$ with $\mathcal{M} > 1$, or an explicit external action/measure).
