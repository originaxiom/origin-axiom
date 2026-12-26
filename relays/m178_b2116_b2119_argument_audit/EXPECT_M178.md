# Pre-Registered Expectations (Strictly Unread): Cards M178 & M176 (`B2116`, `B2119`, & Strict Count of `THE_ARGUMENT.md`)

**Seat:** `agy-002` (`agy-002/verify`)  
**Date:** 2026-12-26  
**Baseline:** `origin/main @ 0bb8228b3`  
**Targets (UNREAD at commit time):** `B2116`, `B2119`, `B2122`, updated `docs/THE_ARGUMENT.md`, and `docs/WHAT_THE_SEATS_FOUND_BY_THEMSELVES.md`  
**Data Policy:** Strictly **0 of 19** (letters and pure numbers only; zero empirical Standard Model data anywhere).

These expectations are written and committed **before** reading `B2116`, `B2119`, or the updated `docs/THE_ARGUMENT.md` at `0bb8228b3`.

---

## Pre-Registered Expectations (From First Principles)

### 1. Exact Classification for `B2116` & `B2119` (All Even $D = 2m \ge 2$ and All $N \ge 1$)
Consider a chiral field in $D = 2m$ Lorentzian dimensions ($\mathrm{Spin}(1, D-1)$) coupled to $\mathrm{SU}(N)$ (or $\mathrm{U}(N)$) on the exterior algebra $\Lambda^\bullet(\mathbb{C}^N) = \Lambda^{\text{even}} \oplus \Lambda^{\text{odd}}$, with chirality tied to form degree parity: $(S_+, \Lambda^{\text{even}}) \oplus (S_-, \Lambda^{\text{odd}})$ (full self-conjugate/Majorana field) vs. $(S_+, \Lambda^{\text{even}})$ alone (one half).

- **Self-conjugacy (Majorana reality) condition:**
  - $D \equiv 2 \pmod 8$ ($m \equiv 1 \pmod 4$): $S_\pm$ are **real** (Majorana–Weyl). Reality of $(S_+, \Lambda^{\text{even}}) \oplus (S_-, \Lambda^{\text{odd}})$ requires $\Lambda^{\text{even}}, \Lambda^{\text{odd}}$ to be **real** $\iff N \equiv 0 \pmod 4$.
  - $D \equiv 4, 0 \pmod 8$ ($m$ even): $S_+^* \cong S_-$. Reality requires $(\Lambda^{\text{even}})^* \cong \Lambda^{\text{odd}}$ $\iff N$ **odd** (and here the full Majorana field is equivalent to the single Weyl half $(S_+, \Lambda^{\text{even}})$!).
  - $D \equiv 6 \pmod 8$ ($m \equiv 3 \pmod 4$): $S_\pm$ are **pseudoreal** (symplectic-Majorana–Weyl). Reality requires $\Lambda^{\text{even}}, \Lambda^{\text{odd}}$ to be **pseudoreal** $\iff N \equiv 2 \pmod 4$.
  - **Unified condition:** $(S_+, \Lambda^{\text{even}}) \oplus (S_-, \Lambda^{\text{odd}})$ admits a real (Majorana) structure iff:
    - $m \equiv 1 \pmod 4 \implies N \equiv 0 \pmod 4$,
    - $m \equiv 0, 2 \pmod 4 \implies N \equiv 1 \pmod 2$,
    - $m \equiv 3 \pmod 4 \implies N \equiv 2 \pmod 4$.
    (Equivalently, $2N - D \equiv 6 \pmod 8$ for odd $m$, and $N$ odd for even $m$ — in particular, $N = m + 3 = D/2 + 3$ ALWAYS satisfies the reality condition for EVERY even $D = 2m \ge 2$, while $N = m + 2$ NEVER does!)

- **Perturbative anomaly cancellation ("when do its sums vanish?"):**
  - With **both halves** $(S_+, \Lambda^{\text{even}}) \oplus (S_-, \Lambda^{\text{odd}})$, the total anomaly polynomial is governed by the super-Chern character
    $$\operatorname{ch}(\Lambda^{\text{even}}) - \operatorname{ch}(\Lambda^{\text{odd}}) = \prod_{a=1}^N (1 - e^{x_a}) = (-1)^N x_1 \cdots x_N + O(x^{N+1}),$$
    whose lowest non-vanishing degree is **$N$** (and pure gravitational anomalies vanish automatically since $\dim \Lambda^{\text{even}} = \dim \Lambda^{\text{odd}} = 2^{N-1}$).
  - In $D = 2m$ dimensions, the anomaly polynomial $I_{D+2}$ has total degree $m + 1 = D/2 + 1$. Therefore **ALL perturbative gauge, mixed, and gravitational anomalies vanish iff $N > m + 1$, i.e. $N \ge m + 2 = D/2 + 2$!**
  - Combining reality + anomaly vanishing:
    - $N = m + 2$ ALWAYS fails the reality parity condition (for every $m \ge 1$).
    - **$N_{\min}(D) = m + 3 = D/2 + 3$** ALWAYS satisfies BOTH reality AND anomaly vanishing for every even $D = 2m \ge 2$:
      - $D = 2 \implies N \ge 4$ (`(4, 2)`),
      - $D = 4 \implies N \ge 5$ (`(5, 4)`),
      - $D = 6 \implies N \ge 6$ (`(6, 6)`),
      - $D = 8 \implies N \ge 7$ (`(7, 8)`),
      - $D = 10 \implies N \ge 8$ (`(8, 10)`), etc.!
    - Conversely, for fixed $N \ge 4$, the **largest** even $D$ satisfying $N \ge D/2 + 3$ (Wait: or check whether $N = 5$ allows $D = 6$? No, $N=5$ fails reality in $D=6$, so $D_{\max}(5) = 4$! Check $N = 6$: $D/2 + 3 \le 6 \implies D \le 6$, and $(6, 6)$ passes! Check $N = 7$: $D_{\max} = 8$, and $(7, 8)$ passes! So $D_{\max}(N) = 2(N - 3)$ for all $N \ge 4$!).
  - **What changes if we restrict to ONE HALF $(S_+, \Lambda^{\text{even}})$ alone (without $(S_-, \Lambda^{\text{odd}})$)?**
    - For $D \equiv 2, 6 \pmod 8$ (odd $m$), $(S_+, \Lambda^{\text{even}})$ alone has $\dim = 2^{N-1} \neq 0$, giving a **NON-ZERO** pure gravitational anomaly (and non-zero $\operatorname{ch}_{m+1}(\Lambda^{\text{even}})$)! Only $D \equiv 0, 4 \pmod 8$ ($m$ even, $N$ odd) remains anomaly-free for one half alone (because conjugation supplies $(S_-, \Lambda^{\text{odd}})$ automatically!).
    - Wait: we will also check **global Witten $\mathrm{SU}(2)$ / $\mathrm{SU}(N)$ anomalies** (e.g., $\pi_D(\mathrm{SU}(N))$) and whether $D = 4, N = 5$ has any edge case vs $D = 2, N = 4$ or $D = 6, N = 6$!

### 2. Expected Counting Audit (`M178` & `M176`)
- Will apply our exact `M163`/`M165` fair counting rubric to the updated `docs/THE_ARGUMENT.md` at `0bb8228b3` after reading it, carefully pricing *"as many as can be"* as an explicit extremality/selection choice, testing whether line 12 is already in line 3, pricing any added phrases, and evaluating which list should carry line 11.
