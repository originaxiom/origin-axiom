# Findings — Card `AX-W1`: The Whole Weave of Primitive Hyperbolic Threads From $W = 6$ to $W = 18$ (`M77`, `2026-12-02`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M77` (`P-887`; expectations committed first at `41b4899c1` in `relays/ax_w1_growing_weave/EXPECTATIONS.md`, `7,938` bytes, SHA-256 `b1c5f2ad3100b68465a55acf8af17b864de438fa1ec16cd44bc22bcedf00c428`; no claim card; `0 of 19`).

---

## 1. Summary in the Weave's Own Terms

We let the unweighted weave $\mathcal{X}_{\le W}$ of primitive hyperbolic cyclic words in $\{L, R\}$ grow step-by-step across every integer cutoff from $W = 6$ (`21` threads) through $W = 8$ (`69` threads, matching Arc C1 to full precision), $W = 10$ (`224`), $W = 12$ (`745`), $W = 14$ (`2,536`), $W = 16$ (`8,798`), and **$W = 18$ (`31,040` threads, `546,236` unweighted edges)**, listening simultaneously to all three canonical zero-parameter couplings:
- $G_{\mathrm{ext}}(W)$ (`single-letter cyclic extension/deletion alone`),
- $G_{\mathrm{ext+swap}}(W)$ (`extension + L <-> R swap`),
- $G_{\mathrm{full}}(W)$ (`extension + swap + isotrace`, $\mathrm{tr}(M(u)) = \mathrm{tr}(M(v))$).

All four pre-registered structural expectations (`E1`–`E4` in `EXPECTATIONS.md`) **HELD**, and the weave reached **asymptotic silence** by $W = 12..18$, governed by one clear competition — **linearly growing local extension degree ($\le 2W - 2$) vs. exponentially growing global isotrace cliques ($K_{m_W(t)}$)**:

1. **Where the weight goes (`E1` HELD — an outward-moving wave, never settling on any fixed finite thread):**
   - At every cutoff $W \in \{6, 8, 10, 12, 14, 16, 18\}$, both the random-walk stationary distribution $\pi_i = \deg(i)/(2|E|)$ and the adjacency Perron–Frobenius eigenvector $v_i$ peak on **shell $\ell = W - 1$**, with the outer two shells $\{W - 1, W\}$ carrying a steady **`65.1%`–`69.4%`** of all walk weight (`65.1%` at $W = 18$) and **`58.4%`–`69.1%`** of all adjacency eigenvector weight (`63.3%` at $W = 18$).
   - **Every fixed champion falls behind as the frontier passes it:**
     - `LLRLRR` ($\ell = 6, \mathrm{tr} = 15$), `#1` in adjacency weight at $W = 7$ (`1 / 39`, share `5.38%`), falls to `119 / 224` ($W = 10$), `680 / 745` ($W = 12$), `2,513 / 2,536` ($W = 14$), `8,773 / 8,798` ($W = 16$), and **`31,006 / 31,040`** (`share 4.71e-9`) at $W = 18$.
     - `LLLRLRR` ($\ell = 7, \mathrm{tr} = 20$), Arc C1's `#1` leader at $W = 8$ (`1 / 69`, share `3.45%`), slips to `#2` at $W = 9$, falls out of the top `20` at $W = 10$ (`21 / 224`), and sinks to `328 / 745` ($W = 12$), `2,342 / 2,536` ($W = 14$), `8,752 / 8,798` ($W = 16$), and **`31,005 / 31,040`** (`bottom 0.11%`, share `5.80e-9`) at $W = 18$.
     - Later champions follow the exact same rise-and-fall arc: `LLLRRLRR` ($\ell = 8, \mathrm{tr} = 30$, `#1` at $W = 10$) sinks to `30,942 / 31,040` at $W = 18$; `LLLRLRRLR` ($\ell = 9, \mathrm{tr} = 50$, `#1` at $W = 11, 12$) sinks to `30,680 / 31,040` at $W = 18$.
   - **Which threads rise at large $W$ (`Isotrace Clique Takeover`):** Because Witt's necklace count grows as $2^W / W$ while traces are bounded by the Lucas number $L_W \approx \varphi^W \approx 1.618^W$, maximum isotrace multiplicity $M_{\mathrm{iso}}(W)$ grows exponentially from `4` ($W = 6..8$) $\to$ `8` ($W = 9, 10$) $\to$ `12` ($W = 11, 12$) $\to$ `18` ($W = 13$) $\to$ `24` ($W = 14$) $\to$ `30` ($W = 15$) $\to$ `36` ($W = 16$) $\to$ `56` ($W = 17$) $\to$ **`78` ($W = 18$, at $\mathrm{tr} = 610$)**. Between $W = 17$ and $W = 18$, total isotrace edges (`285,792`) overtake total extension edges (`260,444`) across the entire weave! At each large $W$, the rising adjacency leaders are the multi-run interior members ($\ell \approx W - 3$ to $W - 2$) of the largest modal isotrace clique (`e.g. LLLRLRLLRRRLLRR` at $W = 18$: $\ell = 15$, $\mathrm{tr} = 610$, `iso_mult = 78`, `deg = 100`), because they combine full $(M_{\mathrm{iso}} - 1)$ clique degree with both upward and downward extension bridges.
   - **`LR`'s place (`one fact among the rest`):** Self-dual under $P$ and possessing unique trace `3` across all $W \ge 2$, `LR` keeps frozen degree `2` (`neighbors LLR, LRR`) forever and sits **last (`N / N` in adjacency weight at every cutoff $W = 6..18$: `69/69 -> 224/224 -> 745/745 -> 2536/2536 -> 8798/8798 -> 31040/31040`, weight `6.74e-15` at $W = 18$; and tied last at `deg = 2` in walk weight from $W = 9$ onward)** — simply as the $\ell = 2$ origin left behind by the outward-moving shell wave.

2. **What happens to the parity (`E2` & `E4` HELD):**
   - **Under extension alone ($G_{\mathrm{ext}}(W)$):** Strictly bipartite by $\ell(w) \bmod 2$ at **every** $W = 6..18$ ($\lambda_{\min}(S_{\mathrm{ext}}) = -1.0$ identically, two-sided walk gap $= 0$).
   - **Swap-inside-isotrace identity (`E4`):** At every $W = 6..18$, `extra_swap_edges_over_iso = 0` (`E_full(W) = E_ext(W) U E_iso(W)` identically, since $\mathrm{tr}(M(P(u))) = \mathrm{tr}(M(u))$).
   - **Under full coupling ($G_{\mathrm{full}}(W)$):** Cross-parity isotrace edges ($\Delta\ell \equiv 1 \pmod 2$) grow rapidly (`6` at $W = 6$, `16` at $W = 8$, `88` at $W = 10$, `502` at $W = 12$, `2,310` at $W = 14$, `14,178` at $W = 16$, **`74,012` at $W = 18$** — `25.9%` of all isotrace edges!). Consequently, the negative parity-oscillation eigenvalue $\lambda_{\min}(S_{\mathrm{full}})$ **recedes steadily away from $-1$**: `-0.8227` ($W = 7$) $\to$ `-0.8033` ($W = 8$) $\to$ `-0.7482` ($W = 9$) $\to$ `-0.7164` ($W = 12$) $\to$ `-0.6895` ($W = 14$) $\to$ `-0.6527` ($W = 16$) $\to$ **`-0.6231` ($W = 18$)**. Parity oscillation is progressively washed out in $G_{\mathrm{full}}(W)$ (whereas in $G_{\mathrm{ext+swap}}(W)$ without isotrace, $\lambda_{\min}$ drifts *back toward* $-1$ as $-1 + O(1/W)$: `-0.9157 -> -0.9517 -> -0.9661 -> -0.9703`, because `<= 1` swap edge competes against $\Theta(W)$ extension edges).

3. **What happens to the spectral gap (`E3` HELD — Two-Branch Crossing at $W = 8$, Then Monotonic Decay Toward `0`):**
   - Inspecting the signed normalized-walk spectrum $\mathrm{Spec}(D^{-1/2} A_{\mathrm{full}} D^{-1/2})$ reveals **why $0.1771$ appeared at $W = 8$ and where it goes afterward**:
     - For $W \le 7$, the spectral gap $1 - \max(\lambda_2^+, |\lambda_{\min}|)$ is still limited by the **negative** parity-oscillation mode $|\lambda_{\min}|$ (`0.7815` at $W = 6$, `0.8227` at $W = 7$).
     - **Right at $W = 8$**, the **positive** bottleneck mode $\lambda_2^+$ (`+0.822879`) crosses above $|\lambda_{\min}|$ (`0.803318`), setting Arc C1's gap $1 - 0.822879 = \mathbf{0.177121}$.
     - **For all $W \ge 8$, $\lambda_2^+$ climbs monotonically toward `1` and the spectral gap shrinks monotonically at every single step:**
       `0.177121` ($W=8$) $\to$ `0.146249` ($W=9$) $\to$ `0.139364` ($W=10$) $\to$ `0.131893` ($W=11$) $\to$ `0.122288` ($W=12$) $\to$ `0.119363` ($W=13$) $\to$ `0.113756` ($W=14$) $\to$ `0.109769` ($W=15$) $\to$ `0.103752` ($W=16$) $\to$ `0.097359` ($W=17$) $\to$ **`0.089552` ($W=18$, already halved from $W = 8$!)**.
     - As derived in `EXPECTATIONS.md` §1.4, this decay is driven by metastable isotrace cliques $C_t \cong K_{m_W(t)}$, whose random-walk conductance $\Phi(C_t) = |\partial_{\mathrm{ext}} C_t| / \mathrm{vol}(C_t)$ drops from `0.5714` ($W = 7$) $\to$ `0.4615` ($W = 12$) $\to$ `0.3358` ($W = 14$) $\to$ `0.2854` ($W = 16$) $\to$ **`0.1979` ($W = 18$, on the 78-node clique at $\mathrm{tr} = 610$)**. Likewise, the adjacency spectral radius $\lambda_1(A_{\mathrm{full}})$ transitions from extension-controlled (`9.009` at $W = 8$) to isotrace-clique-controlled (`77.313` at $W = 18$, tracking $M_{\mathrm{iso}}(18) - 1 = 77$), with $\lambda_2(A_{\mathrm{full}}) = 73.304$ tracking the runner-up `74`-node clique at $\mathrm{tr} = 862$.

---

## 2. Master Growth Table ($W = 6..18$)

| $W$ | $|\mathcal{X}_{\le W}|$ | $|E_{\mathrm{ext}}|$ | $|E_{\mathrm{iso}}|$ (`cross-par`) | $|E_{\mathrm{full}}|$ | $M_{\mathrm{iso}}(W)$ (`tr`) | $\lambda_2^+(S_{\mathrm{full}})$ | $\lambda_{\min}(S_{\mathrm{full}})$ | Walk Gap (`full`) | Walk Gap (`ext+sw`) | $\Phi_{\min}(C_t)$ | $\lambda_1(A_{\mathrm{full}})$ | Peak Shell (`walk / adj`) | Outer-2 Share (`walk / adj`) | Top Adjacency Thread (`L, tr, deg`) |
| ---: | ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- | :--- |
| `6` | `21` | `38` | `15 (6)` | `53` | `4 (10)` | `0.709847` | `-0.781492` | `0.218508` | `0.127050` | `0.5000` | `5.9660` | `5 / 5` | `0.7358 / 0.7693` | `LLRLR (5, 10, 8)` |
| `7` | `39` | `86` | `32 (6)` | `118` | `4 (20)` | `0.777725` | `-0.822672` | `0.177328` | `0.097957` | `0.5714` | `7.4939` | `6 / 7` | `0.6780 / 0.6857` | `LLRLRR (6, 15, 11)` |
| `8` | `69` | `194` | `64 (16)` | `258` | `4 (20)` | `0.822879` | `-0.803318` | `0.177121` | `0.084339` | `0.5000` | `9.0091` | `7 / 7` | `0.6938 / 0.6875` | `LLLRLRR (7, 20, 14)` |
| `9` | `125` | `418` | `188 (48)` | `606` | `8 (22)` | `0.853751` | `-0.748246` | `0.146249` | `0.071314` | `0.4615` | `11.3872` | `8 / 9` | `0.6815 / 0.6911` | `LLRRRLR (7, 20, 16)` |
| `10` | `224` | `888` | `362 (88)` | `1,250` | `8 (30)` | `0.860636` | `-0.754879` | `0.139364` | `0.061900` | `0.4444` | `13.3862` | `9 / 9` | `0.6696 / 0.6555` | `LLLRRLRR (8, 30, 19)` |
| `11` | `410` | `1,830` | `923 (240)` | `2,753` | `12 (50)` | `0.868107` | `-0.733229` | `0.131893` | `0.054160` | `0.4615` | `16.3688` | `10 / 10` | `0.6636 / 0.6382` | `LLLRLRRLR (9, 50, 26)` |
| `12` | `745` | `3,828` | `1,856 (502)` | `5,684` | `12 (50)` | `0.877712` | `-0.716365` | `0.122288` | `0.048323` | `0.4615` | `18.2164` | `11 / 11` | `0.6577 / 0.6197` | `LLLRLRRLR (9, 50, 26)` |
| `13` | `1,375` | `7,764` | `4,845 (1,210)` | `12,609` | `18 (70)` | `0.880637` | `-0.692979` | `0.119363` | `0.043631` | `0.3883` | `22.3905` | `12 / 12` | `0.6584 / 0.6163` | `LLLLLRLLRLR (11, 70, 34)` |
| `14` | `2,536` | `15,870` | `9,555 (2,310)` | `25,425` | `24 (110)` | `0.886244` | `-0.689470` | `0.113756` | `0.039758` | `0.3358` | `25.3168` | `13 / 13` | `0.6546 / 0.5838` | `LLRLLRRRLRR (11, 110, 40)` |
| `15` | `4,718` | `31,962` | `25,034 (6,536)` | `56,996` | `30 (202)` | `0.890231` | `-0.664180` | `0.109769` | `0.036589` | `0.3137` | `31.9304` | `14 / 14` | `0.6562 / 0.6067` | `LLLRRLLRLRLR (12, 202, 48)` |
| `16` | `8,798` | `64,596` | `53,639 (14,178)` | `118,235` | `36 (178)` | `0.896248` | `-0.652662` | `0.103752` | `0.033927` | `0.2854` | `37.0252` | `15 / 15` | `0.6532 / 0.5942` | `LRLRRLRRRLRR (12, 178, 53)` |
| `17` | `16,508` | `129,562` | `136,620 (36,612)` | `266,182` | `56 (470)` | `0.902641` | `-0.631102` | `0.097359` | `0.031667` | `0.2289` | `56.0825` | `16 / 16` | `0.6539 / 0.6290` | `LLLRLLRLLRLRLR (14, 470, 76)` |
| `18` | `31,040` | `260,444` | `285,792 (74,012)` | `546,236` | `78 (610)` | `0.910448` | `-0.623055` | `0.089552` | `0.029709` | `0.1979` | `77.3130` | `17 / 17` | `0.6509 / 0.6329` | `LLLRLRLLRRRLLRR (15, 610, 100)` |

---

## 3. Rise-and-Fall Trajectories of Benchmark Threads in $G_{\mathrm{full}}(W)$

| Thread (`\ell, tr`) | $W = 7$ (`N=39`) | $W = 8$ (`N=69`) | $W = 10$ (`N=224`) | $W = 12$ (`N=745`) | $W = 14$ (`N=2,536`) | $W = 16$ (`N=8,798`) | $W = 18$ (`N=31,040`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `LR` (`2, 3`) | `rk 39 (2.19e-3)` | `rk 69 (4.93e-4)` | `rk 224 (1.31e-5)` | `rk 745 (4.28e-7)` | `rk 2536 (8.56e-9)` | `rk 8798 (7.57e-11)` | `rk 31040 (6.74e-15)` |
| `LLR` (`3, 4`) | `rk 35 (8.19e-3)` | `rk 66 (2.22e-3)` | `rk 222 (8.78e-5)` | `rk 743 (3.90e-6)` | `rk 2535 (1.08e-7)` | `rk 8796 (1.40e-9)` | `rk 31038 (2.61e-13)` |
| `LLRLRR` (`6, 15`) | **`rk 1 (5.38e-2)`** | `rk 5 (2.95e-2)` | `rk 119 (4.05e-3)` | `rk 680 (4.55e-4)` | `rk 2513 (3.31e-5)` | `rk 8773 (1.88e-6)` | `rk 31006 (4.71e-9)` |
| `LLLRLRR` (`7, 20`) | `rk 10 (3.80e-2)` | **`rk 1 (3.45e-2)`** | `rk 21 (8.32e-3)` | `rk 328 (1.31e-3)` | `rk 2342 (1.27e-4)` | `rk 8752 (5.22e-6)` | `rk 31005 (5.80e-9)` |
| `LLLRRLRR` (`8, 30`) | `—` | `rk 15 (2.06e-2)` | **`rk 1 (1.07e-2)`** | `rk 61 (2.49e-3)` | `rk 1411 (2.83e-4)` | `rk 8605 (1.48e-5)` | `rk 30942 (3.74e-8)` |
| `LLLRLRRLR` (`9, 50`) | `—` | `—` | `rk 5 (9.50e-3)` | **`rk 1 (4.02e-3)`** | `rk 117 (9.35e-4)` | `rk 3938 (7.95e-5)` | `rk 30680 (2.57e-7)` |

*(Cells report `adjacency PF rank (normalized L1 eigenvector share)`; full walk ranks, exact rational degree fractions, and shell histograms are recorded in `relays/ax_w1_growing_weave/ax_w1_results.json` and `ax_w1_run.txt`.)*

0 of 19.
