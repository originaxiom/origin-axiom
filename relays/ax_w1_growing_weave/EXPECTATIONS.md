# Pre-Registered Expectations — Card `AX-W1`: The Growing Weave of Primitive Hyperbolic Threads (`M77`, `2026-12-02`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M77` (`P-887`; data-free; expectations committed first before any `AX-W1` script or computation beyond $W = 8$; no claim card; `0 of 19`).

---

## 0. Seen First (Custody Disclosure)

- Read before writing this pre-registration: `M77` (`2f9c387c0`) and `agy-002`'s Arc C1 definition and $W \le 8$ output (`relays/foundations_listening_campaign/arcC_whole_weave_pf5.py` and `arcC_out.json` at `28b6724c2`), which defined:
  - $\mathcal{X}_{\le W}$: all primitive hyperbolic cyclic words (aperiodic necklaces in $\{L, R\}^\ell$ containing both letters, $2 \le \ell \le W$), with $|\mathcal{X}_{\le 8}| = 69$ and $|\mathcal{X}_{\le 10}| = 224$;
  - $G_{\mathrm{ext}}(W)$: unweighted simple graph with edge $u \leftrightarrow v$ iff $v$ arises from $u$ by single-letter cyclic insertion/deletion;
  - $G_{\mathrm{full}}(W)$: unweighted simple graph adding swap edges $u \leftrightarrow P(u)$ ($L \leftrightarrow R$) and isotrace edges $u \leftrightarrow v$ ($\mathrm{tr}(M(u)) = \mathrm{tr}(M(v))$).
- **Zero computations have been run at $W \ge 9$ on either graph** before committing and pushing this file.

---

## 1. Structural Laws Derived Before Run

1. **Exact Necklace Growth vs. Lucas Trace Ceiling (Pigeonhole Concentration):**
   - By Witt's necklace formula, shell $\ell \ge 2$ has $N(\ell) = \frac{1}{\ell}\sum_{d \mid \ell} \mu(\ell/d) 2^d \sim 2^\ell / \ell$ primitive hyperbolic classes (`cumulative` $|\mathcal{X}_{\le W}| = 69, 125, 224, 410, 745, 1375, 2536, 4718, 8798$ at $W = 8..16$).
   - Meanwhile, for every word $w \in \{L, R\}^\ell$, $\mathrm{tr}(M(w))$ is bounded above by the Lucas number $L_\ell = \varphi^\ell + (-\varphi)^{-\ell} \approx 1.618034^\ell$ (attained by alternating $(LR)^{\ell/2}$).
   - Because the state count grows with base $2$ while the trace range grows at most with base $\varphi < 2$, the maximum isotrace multiplicity $M_{\mathrm{iso}}(W) := \max_t m_W(t)$ **must grow exponentially** with $W$ (at least $\Omega((2/\varphi)^W / W)$, and faster near the modal Lyapunov trace band).

2. **Redundancy of Swap Edges Inside Isotrace Cliques:**
   - Conjugation by $P = \begin{pmatrix}0 & 1 \\ 1 & 0\end{pmatrix}$ exchanges $L \leftrightarrow R$, so $\mathrm{tr}(M(P(u))) = \mathrm{tr}(M(u))$ for every $u$. Since $G_{\mathrm{full}}(W)$ is a simple graph (`set` adjacency), every non-self-dual swap edge $u \leftrightarrow P(u)$ is already an isotrace edge: $E_{\mathrm{full}}(W) = E_{\mathrm{ext}}(W) \cup E_{\mathrm{iso}}(W)$ identically at every $W$. Likewise word reversal preserves trace ($\mathrm{tr}(M(w^{\mathrm{rev}})) = \mathrm{tr}(M(w))$), organizing generic classes into Klein-four ($V_4 = \langle P, \mathrm{rev}\rangle$) quartets before accidental trace collisions even begin.

3. **Extension Degree vs. Isotrace Clique Degree Crossover:**
   - Every $u$ of length $\ell \le W - 1$ has at most $\ell$ distinct single-letter insertions and at most $2k \le \ell$ single-letter deletions ($2k =$ number of cyclic runs), so $\deg_{\mathrm{ext}}(u) \le 2W - 2$ grows **at most linearly** in $W$ (with shell $\ell = W$ missing upward insertions, placing the extension peak at $\ell = W - 1$).
   - By contrast, isotrace degree $\deg_{\mathrm{iso}}(u) = m_W(\mathrm{tr}(u)) - 1$ grows **exponentially** in $W$. At $W = 8$, extension still dominates ($11$ vs. $3$ on the length-$7$, trace-$20$ quartet); as $W$ increases past $10$–$12$, isotrace cliques overtake extension and dominate both maximum degree and the adjacency spectral radius $\lambda_1(A_{\mathrm{full}}) \sim M_{\mathrm{iso}}(W)$.

4. **Cheeger Bottleneck Law for the Spectral Gap of $G_{\mathrm{full}}(W)$:**
   - Each isotrace class $C_t = \{u \in \mathcal{X}_{\le W} : \mathrm{tr}(u) = t\}$ of size $m = m_W(t)$ is an internal clique $K_m$ of volume $\ge m(m - 1)$, whereas **only** extension edges can change the trace, contributing $|\partial C_t| \le 2W \cdot m$ boundary edges.
   - Hence the random-walk conductance of $C_t$ satisfies $\Phi(C_t) = \frac{|\partial C_t|}{\mathrm{vol}(C_t)} \le \frac{2W}{m_W(t) - 1} \to 0$ exponentially as $W \to \infty$. By Cheeger's inequality, the random-walk spectral gap $1 - \lambda_2(D^{-1/2} A_{\mathrm{full}} D^{-1/2})$ (`0.1771` at $W = 8$) **cannot stay bounded away from zero** once isotrace cliques outgrow $2W$; after possible small-$W$ transients it shrinks toward $0$ as $W$ grows.

5. **Exact Parity Dichotomy & Cross-Parity Isotrace Bridges:**
   - $G_{\mathrm{ext}}(W)$ remains **strictly bipartite** by $\ell(w) \bmod 2$ for every $W \ge 3$ ($\lambda_{\min}(S_{\mathrm{ext}}) = -1$, two-sided walk gap $1 - \max_{k \ge 2}|\lambda_k| = 0$, while its positive algebraic gap $1 - \lambda_2^+(S_{\mathrm{ext}})$ scales down as the $1$D length-shell diameter $W$ grows).
   - $G_{\mathrm{full}}(W)$ breaks parity both within shells ($\Delta\ell = 0$ isotrace/swap edges) and **directly across opposite-parity shells** ($\Delta\ell \equiv 1 \pmod 2$ isotrace edges, already present at $W = 8$ on trace $14$: `LLLRRRR` at $\ell = 7$ and `LLRRRRRR` at $\ell = 8$, since $3\cdot 4 + 2 = 2\cdot 6 + 2 = 14$).

6. **Frozen Boundary Behavior of Fixed Threads (`LR` and Fixed Shells):**
   - For every fixed word $u$, once $W \ge \ell(u) + 1$ its extension degree freezes forever; `LR` ($\ell = 2$, $\mathrm{tr} = 3$) is self-dual under $P$, has unique trace $3$ across all $W \ge 2$ (`since every word of length >= 3 with both L and R has trace >= \ell + 1 >= 4`), and retains exact frozen degree $\deg(LR) = 2$ (`neighbors LLR, LRR`) in both $G_{\mathrm{ext}}(W)$ and $G_{\mathrm{full}}(W)$ for all $W \ge 3$.

---

## 2. Pre-Registered Quantitative Expectations (`E1`–`E4`, for $W = 8, 10, 12, 14, 16$)

- **`E1` (`Moving Frontier of Weight — Rising & Falling Threads`):** Neither walk stationary weight $\pi_i = \deg(i)/(2|E|)$ nor adjacency Perron–Frobenius weight $v_i$ settles on any fixed finite set of threads. As $W$ grows from $8 \to 10 \to 12 \to 14 \to 16$:
  - In $G_{\mathrm{ext}}(W)$, peak weight moves outward step-by-step to shell $\ell = W - 1$ (`and W - 2`).
  - In $G_{\mathrm{full}}(W)$, the $W = 8$ leader (`length 7, trace 20` quartet `LLLRLRR, ...`) **falls steadily in rank and weight share**, overtaken by newly populated larger isotrace cliques concentrated in shells $W - 1$ and $W$ around the growing modal trace band.
  - Every fixed short thread (`including LR`, whose degree stays frozen at `2` forever) remains at the bottom tail with weight decaying exponentially ($\Theta(2^{-W})$ for walk weight, even faster for adjacency eigenvector weight).
- **`E2` (`Parity`):** $G_{\mathrm{ext}}(W)$ stays $100\%$ bipartite ($\lambda_{\min} = -1$) at every $W$, whereas $G_{\mathrm{full}}(W)$ is non-bipartite at every $W \ge 4$ with a growing count of both same-parity ($\Delta\ell \equiv 0 \pmod 2$) and cross-parity ($\Delta\ell \equiv 1 \pmod 2$) isotrace edges.
- **`E3` (`Spectral Gap Trajectory`):** In $G_{\mathrm{full}}(W)$, once $M_{\mathrm{iso}}(W)$ overtakes $2W$, the random-walk spectral gap $1 - \max_{k \ge 2}|\lambda_k(S_{\mathrm{full}})|$ (`0.17712` at $W = 8$) **decreases toward `0`** as $W$ advances through $10, 12, 14, 16$, governed by metastable isotrace-clique conductance $\Phi_{\mathrm{iso}}(W) = \min_t \frac{|\partial_{\mathrm{ext}} C_t|}{\mathrm{vol}(C_t)}$.
- **`E4` (`Swap-Inside-Isotrace Identity`):** At every $W$, adding swap edges on top of $E_{\mathrm{ext}}(W) \cup E_{\mathrm{iso}}(W)$ changes `0` edges (`|E(ext + swap + iso)| == |E(ext + iso)|`), whereas `E(ext + swap)` alone (`without isotrace`) keeps bounded degree $\le 2W - 1$. (`We will listen to all three natural unweighted edge combinations` — `ext`, `ext + swap`, and `ext + swap + iso` — `so nothing in the weave is hidden by the isotrace cliques!`)

0 of 19.
