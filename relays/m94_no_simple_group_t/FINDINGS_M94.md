# Card M94 — Second Computation of B2059, an All-Ranks Proof, and Disconnected Components (P-897, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations:** [EXPECTATIONS.md](EXPECTATIONS.md) (committed and pushed at `28fbc0b02` after reading **only** section `"The statement"` of `B2059/FINDINGS.md` and no other section or script; unchanged since).
- **Computation & outputs:** [m94_no_simple_group_t.py](m94_no_simple_group_t.py), [m94_no_simple_group_t_run.json](m94_no_simple_group_t_run.json), and `plate-data/1` figures [m94_all_29_groups_no_solutions.plate-data.json](m94_all_29_groups_no_solutions.plate-data.json) and [m94_universal_negative_certificate.plate-data.json](m94_universal_negative_certificate.plate-data.json) (both validated with `plate.seat_data_problems(d) == []`).
- **Scope:** Strictly data-free (**0 of 19**).

---

## 1. Three-Line Proof for Every Compact Connected Lie Group of Any Rank (Replacing the Finite List)

**Theorem.** Let $G$ be **any** compact connected Lie group (simple, semisimple, or product, of **any** rank) with root system $\Phi$ and Cartan subalgebra $\mathfrak{t}$. For any $t \in \mathfrak{t}$, let $S(t) = \{\beta \in \Phi : 0 < \beta(t) < 1/2 \pmod 1\}$. Whenever $S(t) \neq \emptyset$, the two anomaly sums $A_1(t) = \sum_{\beta \in S(t)} \beta$ and $A_3(t) = \sum_{\beta \in S(t)} \beta^{\otimes 3}$ **cannot both vanish**.

*Proof.*
1. Acting by the affine Weyl group $W \ltimes Q^\vee$ leaves $S(t)$ unchanged (elements of the coroot lattice $Q^\vee$ shift every $\alpha(t)$ by an integer) and brings $t$ into the closed fundamental alcove $\mathcal{A}$, where $0 \le \alpha(t) \le 1$ for every positive root $\alpha \in \Phi^+$.
2. For this representative $t \in \mathcal{A}$, every $\beta \in S(t)$ is either $+\alpha$ with $\alpha(t) \in (0, 1/2)$ (so $\beta(t) \in (0, 1/2)$) or $-\alpha$ with $\alpha(t) \in (1/2, 1)$ (so $\beta(t) \in (-1, -1/2)$).
3. Evaluating $A_3(t)(t, t, t) - \frac{1}{4} A_1(t)(t)$ gives
   $$A_3(t)(t, t, t) - \frac{1}{4} A_1(t)(t) = \sum_{\beta \in S(t)} \beta(t)\left(\beta(t)^2 - \frac{1}{4}\right) < 0,$$
   because **every single term** in the sum is strictly negative: for $\beta(t) \in (0, 1/2)$, $(+)(-) < 0$; for $\beta(t) \in (-1, -1/2)$, $(-)(+) < 0$. Hence $A_1(t)$ and $A_3(t)$ cannot both vanish whenever $S(t) \neq \emptyset$. $\blacksquare$

*(Note: Even the single $\mathrm{U}(1)_t$ anomalies $A_1(t)(t)$ and $A_3(t)(t, t, t)$ along $t$ itself already contradict each other — no finite alcove-face enumeration is needed.)*

---

## 2. Independent Second Computation Across All Simple Groups to Rank 8

In [m94_no_simple_group_t.py](m94_no_simple_group_t.py):
- **Sanity controls confirmed:** The exact anomaly check passes the $\mathbf{16}$ of $\mathrm{Spin}(10)$ and $\mathbf{10} + \mathbf{\bar 5}$ of $\mathrm{SU}(5)$, and refuses $\mathbf{10} + \mathbf{5}$ and $\mathbf{10}$ alone.
- **All `31` distinct simple Lie groups to rank `8`** ($A_1..A_8$, $B_2..B_8$, $C_3..C_8$, $D_4..D_8$, $G_2$, $F_4$, $E_6$, $E_7$, $E_8$ — covering all `29` of `B2059` plus $A_1, B_2$) were constructed independently and checked across every face barycenter of $\mathcal{A}$ (`3` to `511` faces per group) plus `1,000` random interior points per group:
  - **Total solutions found:** **`0` across all `31` groups**.
  - **Worst (closest-to-zero) value of $A_3(t)(t, t, t) - \frac{1}{4} A_1(t)(t)$ over all non-empty $S(t)$:** `-4.57e-05 < 0` (on $A_1$; `-0.0336` on $G_2$, `-0.671` on $E_6$, `-1.185` on $E_7$, `-2.625` on $E_8$).

---

## 3. Outside the Identity Component: $T = \tau \exp(2\pi i t)$ With $\tau \in \operatorname{Out}(G)$

**Still NO — in every disconnected outer-automorphism component of every simple Lie group of any rank (including order-`3` triality on $D_4$).**

Only $A_n$ ($n \ge 2$), $D_n$ ($n \ge 4$), $E_6$ (order `2`), and $D_4$ (order `3` triality) admit non-trivial outer automorphisms $\tau \in \operatorname{Out}(G)$. Writing $T = \tau \exp(2\pi i t)$ with $t \in \mathfrak{t}^\tau$ (the gauged $\tau$-fixed subtorus):

| Outer Component | Order of $\tau$ | Fixed Subalgebra $\mathfrak{g}^\tau$ | Orbit Cancellation & $\tau$-Fixed Roots | Anomaly Result & Proof |
|:---|---:|:---|:---|:---|
| **$A_n = \mathrm{SU}(n+1)$** ($n \ge 2$) | `2` | $\mathfrak{so}(n+1)$ or $\mathfrak{sp}$ | Order-`2` orbits have $T$-eigenvalues $\pm e^{2\pi i \bar\alpha(t)} \implies$ cancel (`0`). Fixed roots are $\lfloor (n+1)/2 \rfloor$ **mutually orthogonal** roots $\pm 2 e_i$. | **NO (`0` solutions):** orthogonal fixed roots $\implies A_1(t) = 0 \iff S(t) = \emptyset$. |
| **$D_n = \mathrm{Spin}(2n)$** ($n \ge 4$, $\mathrm{O}(2n)$) | `2` | $\mathfrak{so}(2n-1) = B_{n-1}$ | Order-`2` orbits cancel (`0`). Fixed roots form $D_{n-1}$ with all pinning signs $\eta_\alpha = +1$. | **NO (`0` solutions):** 3-line proof applies verbatim to $D_{n-1}$. |
| **$E_6$** (diagram flip) | `2` | $\mathfrak{f}_4$ (dim `52`) | Order-`2` orbits cancel (`0`). All `24` fixed roots lie in $\mathfrak{f}_4$ (long roots $= D_4$) with all $\eta_\alpha = +1$. | **NO (`0` solutions):** 3-line proof applies verbatim to $D_4$. |
| **$D_4 = \mathrm{Spin}(8)$** (triality) | `3` | $\mathfrak{g}_2$ (rank `2`) | `3` positive long fixed roots ($\eta = +1$) + `3` positive short order-`3` orbits (each contributing $\sum_{k=0}^2 \varepsilon(\bar\alpha(t) + k/3) = \varepsilon(3\bar\alpha(t)) \in \{-1, 0, +1\}$). | **NO (`0` solutions):** `0 / 728` nonzero sign patterns in $\{-1, 0, +1\}^6$ satisfy $A_1 = A_3 = 0$ even algebraically (long and short $G_2$ root triples are orthogonal cubic harmonics $\cos(3\theta)$ vs $\sin(3\theta)$!). |

---

## 4. Verdict Against Pre-Registered Expectations (`28fbc0b02`)

- **E1 (Identity component & all-ranks proof):** **PASS** — 3-line proof holds for every compact connected Lie group of any rank; verified numerically across all `31` simple groups to rank `8` (`0` solutions).
- **E2 (Outside the identity component):** **PASS** — all order-`2` components ($A_2..A_8, D_4..D_8, E_6$) give `0` solutions, and $D_4$ order-`3` triality ALSO gives `0` solutions (`0 / 728` even algebraically, proved by $\cos(3\theta) \perp \sin(3\theta)$ cubic-harmonic orthogonality).
- **E3:** **UPHELD** — strictly data-free (`0 of 19`), statement-only isolation maintained.
