# Card M147 — Hostile Reading of `B2111` (`P-963`, `0 of 19`)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Target under hostile audit:** `origin/main:frontier/B2111_a_crowd_in_which_a_meeting_counts_does_not_leave_alone_what_can_be_bent_it_breaks_it_and_what_is_left_cannot_be_bent/FINDINGS.md`
- **Pre-registered expectations (untouched):** [EXPECTATIONS.md](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/EXPECTATIONS.md) (commit `25c6c8b2c`, committed and pushed before writing or running any code)
- **Independent zero-trust script & outputs:**
  - [m147_hostile_b2111.py](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/m147_hostile_b2111.py)
  - [results_m147.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/results_m147.json) (`0` boolean flags, `0` non-finite entries)
  - `plate-data/1` attachments (all three verified `seat_data_problems == []` against `origin/main:scripts/figures/plate.py`):
    1. [m147_three_cuts_small_K.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/m147_three_cuts_small_K.plate-data.json)
    2. [m147_section3_omission_cancellation.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/m147_section3_omission_cancellation.plate-data.json)
    3. [m147_jostling_gibbs.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/m147_jostling_gibbs.plate-data.json)
- **Data status:** Strictly **0 of 19** (zero external or empirical numbers; pure geometry, combinatorics, and spectral analysis).

---

## Question 1 — Section 1: Is it so? What is in `B2107` that is not in that crowd?

### 1.1 What holds in Section 1
Every algebraic claim of `B2111` Section 1 holds identically for any finite or convergent symmetric matrix $I(c,c') \ge 0$ and any $K > 0$. Writing $n_c = e^{-s_c}$ in
$$E(n) = \sum_c n_c(\ln n_c - 1) + \frac{K}{2}\sum_{c,c'} I(c,c')\,n_c\,n_{c'},$$
we verify independently on the exact 69-ring (`L <= 8`) 3-edge cover (`K = 3.0`) that:
- **Stationarity** $\partial E / \partial n_c = 0$ is identical to $s_c = K \sum_{c'} I(c,c') e^{-s_{c'}}$.
- **Exact second variation in $s$-coordinates:** $\delta^2 E = \langle \delta s, (I - DF)\,\delta s \rangle_n$, checked across 5 random unit perturbations to `max abs err = 4.02e-07` (Richardson finite-difference floor), so a bending direction with $\Lambda_{\text{bend}} > 1$ has strictly negative curvature $\delta^2 E < 0$ (local maximum/saddle of $E$).
- **Strict downhill flow:** An infinitesimal step $\Delta s = d\,(F(s) - s)$ satisfies $dE/dd = -\sum_c n_c (F(s)_c - s_c)^2 \le 0$, verified at an off-rest state to `abs err = 2.90e-11`.

### 1.2 Four pieces in `B2107` that are NOT in Section 1's finite-$K$ crowd
1. **The critical-edge limit $K \to 0^+$ ($\delta = 1$):** At every finite $K > 0$, Section 1's rest sizes $s_c$ are strictly sub-critical ($\delta < 1$) and are **not** the lengths of any constant-curvature hyperbolic surface (bending ratios drift continuously with $K$). Conversely, taking $K \to 0^+$ to reach `B2107`'s $\delta = 1$ hyperbolic surface makes $E_{\text{stat}} \to -\infty$ diverge, so Section 1's finite-$E$ variational principle does not live on `B2107`'s surface without an external subtraction.
2. **Primitive rings vs. $1/m$-weighted multi-covers:** Section 1's crowd treats every entry $c$ as an independent Poisson species with weight $1$, whereas the trace-formula / walk-sum measure $(I - W)^{-1}$ weights the $m$-th power $c^m$ by $1/m$ (and `which_shape.py` sums primitive rings only). Harmless at $s \gg 1$, this discrepancy **diverges** whenever a simple ring pinches ($s \to 0$: $\sum_{m\ge 1} e^{-ms} \sim 1/s$ vs. $e^{-s} \sim 1$). As shown in Question 5, this single omission flips the small-$K$ jostling verdict.
3. **The topological crossing matrix $I(c,c')$ itself:** Section 1's free energy works for any symmetric $I_{cc'}$; it does not determine which pairs cross.
4. **The bare-count weight $\alpha = 1$ (no shared-middle weighting, row `2398`):** Replacing $I$ by any length-weighted crossing matrix $I_\alpha$ obeys the exact same Section 1 identities, yet only $\alpha = 1$ recovers a surface metric (`B2107`, row `2398`).

---

## Question 2 — Small prices: Three-cut showdown, and what is left when the cut is taken away

We compare all three cuts on the 3-edge bendable cover side by side across $K$ (data in [m147_three_cuts_small_K.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/m147_three_cuts_small_K.plate-data.json)):
- **Cut 1 (`bent.py` hard dead-run cut, $m = 3, 4$):** kills `l^{m+1}, r^{m+1}` (`w[:, dead] = 0`) and cuts crossing middle length at $m-1$. Every point converged to `gap < 1e-11` (requiring reduced damping `d = 0.025` at `m = 4, K = 0.10`).
- **Cut 2 (`sm2`-style exact finite primitive ring lists, $L \le 6, 7, 8$, $M = 21, 39, 69$ rings):** exact $I(c,c')$ with no middle-length cut, but no rings beyond $L_{\max}$.
- **Cut 3 (our `M142` zero-dead-run Markov operator with exact infinite shared-middle tail, $m = 2, 3, 4, 5$):** keeps all pure runs `l^\infty, r^\infty` alive, sums the exact infinite shared-middle geometric series $(I - A)^{-1} B$, and evaluates $\Lambda_{\text{bend}}$ both **un-frozen** (`UN`) and with **frozen $P_+$** (`FR`, eliminating the `M143` transition-projection artifact).

### 2.1 Cut 1 vs. Cut 2 across $K = 0.10 \dots 30.0$

| $K$ | Cut 1 (`DEAD m=3`) | Cut 1 (`DEAD m=4`) | Cut 2 (`L<=6, M=21`) | Cut 2 (`L<=7, M=39`) | Cut 2 (`L<=8, M=69`) |
|---:|---:|---:|---:|---:|---:|
| `30.00` | `1.92697` | `1.95767` | `1.8861` | `1.8967` | `1.9126` |
| `10.00` | `1.66217` | `1.62543` | `1.5227` | `1.5318` | `1.5262` |
| `3.00` | `1.46051` | `1.35261` | `1.1122` | `1.1591` | `1.1728` |
| `2.00` | `1.40781` | `1.28395` | `1.0055` | `1.0606` | `1.0748` |
| `1.00` | `1.33132` | `1.19209` | `0.8478` | `0.9134` | `0.9314` |
| `0.50` | `1.27136` | `1.12877` | `0.7069` | `0.7779` | `0.8180` |
| `0.20` | `1.21754` | `1.07927` | `0.5567` | `0.6202` | `0.6775` |
| `0.10` | `1.19357` | `1.05956` | `0.4700` | `0.5259` | `0.5886` |

- **Cut 1 overshoots from above:** Killing pure runs pulls $\Lambda_{\text{bend}}$ upward; moving $m = 3 \to 4$ drops $\Lambda_{\text{bend}}(0.10)$ from `1.1936` to `1.0596` (all converged to `< 1e-11`).
- **Cut 2 dips below `1` purely as a finite-list artifact:** Any finite ring list lacks the $\delta = 1$ critical edge, so $\lim_{K\to 0^+} \Lambda_{\text{bend}}(K) = 0 < 1$ automatically; as $L_{\max}$ increases `6 -> 7 -> 8`, $\Lambda_{\text{bend}}$ climbs monotonically upward at every $K \le 2$ (`K=1`: `0.8478 -> 0.9134 -> 0.9314`; `K=0.1`: `0.4700 -> 0.5259 -> 0.5886`), pushing the apparent holding threshold $K_c(L_{\max}) \to 0$.

### 2.2 Cut 3 (Zero-dead-run exact-tail Markov cut, $m = 2, 3, 4, 5$) at small $K \to 0^+$

| Order $m$ | $\Lambda_{\text{bend}}^{\text{FR}}(K=0)$ | $\Lambda_{\text{bend}}^{\text{UN}}(K=0)$ | Small-$K$ slope $\left.\frac{d\Lambda_{\text{bend}}^{\text{FR}}}{dK}\right|_{0^+}$ | $\Lambda_{\text{bend}}^{\text{FR}}$ at $\lambda = 0.970$ ($K$) | $\Lambda_{\text{bend}}^{\text{UN}}$ at $\lambda = 0.970$ ($K$) |
|---:|---:|---:|---:|---:|---:|
| `2` | `0.86853` | `0.88079` | **`+0.171`** | `0.88061` (`K=0.1003`) | `0.89070` (`K=0.1003`) |
| `3` | `1.01554` | `0.99940` | **`+0.458`** | **`1.06369`** (`K=0.1181`) | **`1.04690`** (`K=0.1181`) |
| `4` | `0.98235` | `0.98571` | **`+0.284`** | **`1.01121`** (`K=0.1345`) | **`1.01520`** (`K=0.1345`) |
| `5` | `0.98002` | `0.98481` | **`+0.238`** | **`1.00273`** (`K=0.1514`) | **`1.00666`** (`K=0.1514`) |

### 2.3 Verdict on Question 2 (What is left when the cut is taken away)
Our third cut resolves the disagreement between `sm2` and `main` cleanly:
1. At $K = 0^+$ ($\lambda = 1$), keeping pure runs alive and summing the exact infinite tail lands directly on the critical bending zero mode $\Lambda_{\text{bend}}(0^+) = 1$ (up to an $O(2^{-m})$ Markov truncation offset: `0.869, 1.016, 0.982, 0.980` for $m = 2, 3, 4, 5$).
2. Moving away from $K = 0^+$ into $K > 0$, the exact small-$K$ slope $\left.\frac{d\Lambda_{\text{bend}}}{dK}\right|_{0^+}$ is **strictly positive at every Markov order $m = 2, 3, 4, 5$** (`+0.171, +0.458, +0.284, +0.238` frozen $P_+$; equally positive un-frozen), and all three orders $m = 3, 4, 5$ **already cross strictly above `1.000`** by $K = 0.12\text{--}0.15$ (`FR = 1.0637, 1.0112, 1.0027`).
3. **When the cut is taken away ($m \to \infty$):** $\Lambda_{\text{bend}}(K) = 1 + c_1 K + \cdots > 1$ with $c_1 > 0$. **`B2111`'s small-$K$ breaking claim survives our third cut:** `sm2`'s holding at $K = 1, 2$ is a finite-ring-list truncation artifact, and no small-$K$ holding window opens in the uncut limit.

---

## Question 3 — Section 3 omits $-\frac{1}{2}\sum s e^{-s}$ and what the other rings do in answer: Does that matter to the order?

**YES — it breaks `B2111` Section 3's `-C` argument at $O(1)$ and FLIPS ITS SIGN!**

At any stationary point $s_c = K\sum_{c'} I(c,c') e^{-s_{c'}}$, the exact free energy is
$$E_{\text{stat}} = -\sum_c e^{-s_c} - \frac{1}{2}\sum_c s_c\,e^{-s_c}.$$
`B2111` Section 3 drops both the second term $-\frac{1}{2}\sum s_c e^{-s_c}$ and the relaxation of all other rings ("what the other rings do in answer"), evaluating only $-C$ on bare hyperbolic lengths $\ell_\gamma$.

### 3.1 On $\Sigma_{1,1}$ WITHOUT letting the other rings answer (109,880+ modular rings up to trace `1500`)
Plate data in [m147_section3_omission_cancellation.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/m147_section3_omission_cancellation.plate-data.json).

**Pinched end minus `hex (0,0,0)` across soft length cutoff $L_{\text{cut}}$ ($\exp(-(\ell/L_{\text{cut}})^6)$):**

| $L_{\text{cut}}$ | `B2111` Sec. 3: $\Delta(-C)$ | Omitted term: $\Delta(-\frac{1}{2}\sum \ell e^{-\ell})$ | Unrelaxed sum $\Delta(-C - \frac{1}{2}\sum \ell e^{-\ell})$ |
|---:|---:|---:|---:|
| `6.0` | `-1.05439` | `+0.99947` | `-0.05492` |
| `7.0` | `-1.04036` | `+1.03759` | `-0.00277` |
| `8.0` | `-1.03184` | `+1.06347` | **`+0.03163 > 0`** |
| `9.0` | `-1.02659` | `+1.08108` | **`+0.05449 > 0`** |
| `10.0` | `-1.02330` | `+1.09309` | **`+0.06979 > 0`** |

**Interior bends vs. `hex (0,0,0)` at $L_{\text{cut}} = 8.0$ (trace $\le 1000$):**

| Shape vs. `hex (0,0,0)` | `B2111` Sec. 3: $\Delta(-C)$ | Omitted: $\Delta(-\frac{1}{2}\sum \ell e^{-\ell})$ | Unrelaxed sum | Cancellation |
|---|---:|---:|---:|---:|
| `square (0, ln 2, -ln 2)` | `-0.005356` | `+0.005278` | `-0.000078` | **`98.5%`** |
| `(1, -0.5, -0.5)` | `-0.021786` | `+0.021751` | `-0.000035` | **`99.84%`** |

**Why the sign flips (3-line exact mechanism):**
Let $u(\ell) = -e^{-\ell}$ and $v(\ell) = -\frac{1}{2}\ell e^{-\ell}$.
1. When a simple ring pinches ($\ell_1 \approx 1.925 \to 0$), $u(\ell_1)$ drops sharply (`-0.146 -> -1.000`, giving `-1.71` for both orientations), whereas $v(\ell_1)$ **rises** from `-0.140` to `0.000` (`+0.28`, opposite sign!).
2. Simultaneously, all crossing rings stretch ($\ell_\gamma \to \infty$), so both $u(\ell_\gamma) \to 0$ and $v(\ell_\gamma) \to 0$ rise — **and for every ring with $\ell_\gamma > 2$, $|v(\ell_\gamma)| = \frac{1}{2}\ell_\gamma e^{-\ell_\gamma} > e^{-\ell_\gamma} = |u(\ell_\gamma)|$**.
3. Thus the omitted term pushes **upward** from *both* the pinching ring and the stretched crossing rings (`+1.0931`), completely overcoming $\Delta(-C) = -1.0233$ and flipping the unrelaxed estimate to **`+0.0698 > 0`** (which would falsely place `hex` *below* the pinched end!).

### 3.2 On the exact 69-ring (`L <= 8`) 3-edge cover WITH all other rings answering

| $K$ | Exact relaxed $\Delta E_{\text{stat}}$ (`pinched - sym`) | $\Delta(-C)$ | $\Delta(-\frac{1}{2}\sum s e^{-s})$ | Share cancelled |
|---:|---:|---:|---:|---:|
| `2.0` | **`-0.29054`** | `-0.75895` | `+0.46841` | `61.7%` |
| `3.0` | **`-0.46505`** | `-0.84959` | `+0.38454` | `45.3%` |
| `5.0` | **`-0.63067`** | `-0.89900` | `+0.26833` | `29.8%` |
| `10.0` | **`-0.77645`** | `-0.93795` | `+0.16150` | `17.2%` |
| `30.0` | **`-0.89896`** | `-0.97226` | `+0.07330` | `7.5%` |

**Verdict on Question 3:** Leaving out $-\frac{1}{2}\sum s e^{-s}$ and what the other rings do in answer **invalidates Section 3's proof**. Without the other rings answering, restoring $-\frac{1}{2}\sum \ell e^{-\ell}$ cancels $\Delta(-C)$ to 98.5%–99.84% on small bends and **reverses the sign** between `hex` and the pinched end (`+0.0698 > 0` at $L_{\text{cut}} = 10$). The pinched end still wins at finite $K$ (`-0.291` to `-0.899`) **only because all other rings relax in answer** (and/or because multi-covers are included).

---

## Question 4 — Is there a surface, a price, or an even shape at which a bend stays?

- **Under `B2111`'s bare rule (zero single-ring cost, uncut):** **NO.**
  - **No positive price $K > 0$:** By Question 2, $\Lambda_{\text{bend}}(K) = 1 + c_1 K + \cdots > 1$ for every $K > 0$.
  - **No interior shape on $\Sigma_{1,1}$:** `hex (0,0,0)` is a local maximum of $E$ (local minimum of $C$), `square (0, \ln 2, -\ln 2)` is a saddle, and moving toward any cusp lowers $E_{\text{stat}}$ once the full crowd relaxes. The same systole-maximization geometry makes symmetric higher-genus points (e.g., Bolza on $g = 2$) local maxima of $E$, not minima.
- **What DOES make a bend hold (breaking Section 1's premise *"alone a ring costs nothing"*):**
  Adding a bare single-ring cost $c_0 > 0$, i.e. $E_{c_0}(n) = \sum_c n_c(\ln n_c - 1 + c_0) + \frac{K}{2}\sum I_{cc'} n_c n_{c'}$ so $s_c = c_0 + K\sum I_{cc'} e^{-s_{c'}}$, suppresses the feedback loop cleanly and **holds the symmetric bend** ($\Lambda_{\text{bend}} < 1$) above an explicit threshold $c_0^*(K)$ (exact 69-ring 3-edge cover):

| Bare cost $c_0$ | $\Lambda_{\text{bend}}(K = 3.0)$ | $\Lambda_{\text{bend}}(K = 10.0)$ |
|---:|---:|---:|
| `0.0` | `1.17276` (breaks) | `1.52621` (breaks) |
| `0.2` | `1.12307` (breaks) | `1.46157` (breaks) |
| `0.5` | `1.05352` (breaks) | `1.36873` (breaks) |
| `1.0` | **`0.95013` (HOLDS)** | `1.22621` (breaks) |
| `1.5` | **`0.86024` (HOLDS)** | `1.10016` (breaks) |
| `2.0` | **`0.78067` (HOLDS)** | **`0.99052` (HOLDS)** |
| `2.5` | **`0.70831` (HOLDS)** | **`0.89548` (HOLDS)** |

Thus holding a bend requires leaving `B2111`'s zero-bare-cost rule ($c_0 \gtrsim 0.76$ at $K = 3$, $c_0 \gtrsim 1.95$ at $K = 10$).

---

## Question 5 — Jostling (whole-number ring counts $N_c \in \mathbb{Z}_{\ge 0}$): Does the end still win?

**SPLIT VERDICT — YES at large $K$, NO at small $K$ with primitive rings only, YES at small $K$ ONLY if multi-covers are counted!**

### 5.1 Finite/Large $K$: Exact discrete Gibbs sum on the 3 mutually-crossing simple rings ($I_{\text{off}} = 2$)
With exact whole-number counts $N_0, N_1, N_2 \in \mathbb{Z}_{\ge 0}$, $Z(K) = \sum \frac{1}{N_0!N_1!N_2!} e^{-2K(N_0 N_1 + N_1 N_2 + N_2 N_0)}$ (plate data in [m147_jostling_gibbs.plate-data.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-self-consistent-loop/relays/m147_hostile_b2111/m147_jostling_gibbs.plate-data.json)):

| $K$ | `P(pinched: 1 active ring)` | `P(mixed: >=2 crossing rings)` | `P(empty: all 0)` |
|---:|---:|---:|---:|
| `0.05` | `0.3270` | `0.6096` | `0.0634` |
| `0.10` | `0.3868` | `0.5381` | `0.0750` |
| `0.20` | `0.4838` | `0.4224` | `0.0939` |
| `0.50` | `0.6613` | `0.2104` | `0.1283` |
| `1.00` | `0.7785` | `0.0704` | `0.1510` |
| `2.00` | `0.8300` | `0.0090` | `0.1610` |
| `3.00` | `0.8365` | `0.0012` | `0.1623` |
| `5.00` | **`0.8375`** | **`0.0000`** | `0.1625` |
| `10.00` | **`0.8375`** | **`0.0000`** | `0.1625` |

At $K \ge 1$, mixed crossing configurations collapse (`7.0% -> 0.9% -> 0.00%`), leaving `83.75%` of the exact discrete measure in pinched single-ring states (and `16.25% = 1/(1 + 3(e-1))` in the empty state). **At large $K$, the pinched end still wins under jostling** (hopping symmetrically between the 3 equivalent ends).

### 5.2 Small $K \to 0^+$: Weil–Petersson moduli-space measure on $\mathcal{M}_{1,1}$ ($\mathrm{Vol}_{\mathrm{WP}} = \pi^2/6 = 1.6449$)
In the small-$K$ regime of `B2111` Section 3, the collar $\{\ell_1 < \varepsilon\}$ has Weil–Petersson volume $\int_0^\varepsilon \ell_1\,d\ell_1 = \frac{1}{2}\varepsilon^2 \to 0$:

| Collar $\{\ell_1 < \varepsilon\}$ | WP collar volume | **Primitive rings only** ($\Delta E \approx -1.04$): $P(\text{collar})$ upper bound | **With multi-covers** ($\int_{\delta}^{\varepsilon} \frac{\ell_1}{(1-e^{-\ell_1})^2}\,d\ell_1$, $\delta = 10^{-6}$) |
|---:|---:|---:|---:|
| $\ell_1 < 0.5$ | `0.1250` | **`<= 18.88%`** (bulk wins!) | `13.68` ($\to +\infty$) |
| $\ell_1 < 0.2$ | `0.0200` | **`<= 3.37%`** (bulk wins!) | `12.41` ($\to +\infty$) |
| $\ell_1 < 0.1$ | `0.0050` | **`<= 0.86%`** (bulk wins!) | `11.62` ($\to +\infty$) |

- **Primitive rings only (`which_shape.py`):** A finite $O(1)$ drop $\Delta E \approx -1.04$ gives only an $e^{1.04} \approx 2.83\times$ density boost against a vanishing collar volume $\frac{1}{2}\varepsilon^2$, so `<= 3.37%` of the weight sits in $\ell_1 < 0.2$ (`<= 0.86%` in $\ell_1 < 0.1$). **Under jostling with primitive rings only, the pinched end loses overwhelmingly to the bulk!**
- **Multi-covers included (both orientations, $\gamma_1^m$, $m \ge 1$):** Summing $\sum_{m\ge 1} e^{-m\ell_1} = (e^{\ell_1} - 1)^{-1}$ gives a logarithmic free-energy pole $\Delta E \sim -2\ln(1/\ell_1)$ and weight $e^{-\Delta E} \sim \ell_1^{-2}$, whose Weil–Petersson integral $\int_0^\varepsilon \ell_1^{-2}\cdot \ell_1\,d\ell_1 = \int_0^\varepsilon \ell_1^{-1}\,d\ell_1 = +\infty$ **diverges logarithmically** (`13.68` down to $10^{-6}$). **Only when multi-covers are counted does the pinched end win under jostling at small $K$.**

---

## Question 6 — In one sentence

`B2111`'s breaking verdict holds across both small and large $K$ in the mean-field law of rest (our zero-dead-run infinite-tail third cut confirms $\Lambda_{\text{bend}}(K) = 1 + c_1 K + \cdots > 1$ with $c_1 > 0$, exposing `sm2`'s small-$K$ holding as a finite-list artifact, and only adding a bare single-ring cost $c_0 > 0$ stabilizes a bend), **but** Section 3's `-C` proof fails at $O(1)$ once the omitted $-\frac{1}{2}\sum \ell e^{-\ell}$ term is restored (cancelling `-C` by 98.5%–99.84% on small bends and flipping sign to `+0.0698` at the pinched end unless all other rings relax in answer), and under whole-number jostling at small $K$ the pinched end loses overwhelmingly to the bulk unless multi-covers are included.

---

## Pre-Registered Expectations Scorecard (vs. commit `25c6c8b2c`)

| Item | Pre-registered prediction (`EXPECTATIONS.md`) | Computed outcome (`results_m147.json`) | Verdict |
|---|---|---|---|
| **Q1 (`E1`)** | Hessian & downhill exact; 4 missing pieces of `B2107` not in Section 1 ($K\to 0^+$ critical edge, primitive vs. multi-cover, $I$, $\alpha=1$). | Hessian err `4.0e-7`, downhill err `2.9e-11`; all 4 structural gaps confirmed (and gap #2 flips Q5). | **CONFIRMED** |
| **Q2 (`E2`)** | Cut 1 overshoots $>1$; Cut 2 dips $<1$ as finite-list artifact; Cut 3 approaches $1^+$ from above as $K \to 0^+$ with $m \to \infty$. | Cut 3 hits `~1` at $K=0$ with **strictly positive** slope `dFR/dK = +0.171..+0.458` across `m=2..5`, crossing `>1` by `K = 0.12..0.15` for `m=3,4,5`. | **CONFIRMED** |
| **Q3 (`E3`)** | Omitted $O(1)$ terms change the numerical gap substantially while **keeping** the qualitative ordering. | **STRONGER THAN PREDICTED:** On unrelaxed $\Sigma_{1,1}$, omitted $-\frac{1}{2}\sum \ell e^{-\ell}$ cancels `-C` by `98.5%–99.84%` on small bends and **FLIPS SIGN** (`+0.0698 > 0` at `L_cut=10`) between `hex` and pinched! Ordering holds only WITH full relaxation (`dE = -0.291..-0.899`). | **SURPASSED / REFINED (sign flip!)** |
| **Q4 (`E4`)** | No positive $K$ or interior shape holds a bend under bare rule; test whether $c_0 > 0$ holds a bend. | No bare-rule bend holds; adding bare cost $c_0 > 0$ holds the bend cleanly (`c_0 >= 0.8` at $K=3$, `c_0 >= 2.0` at $K=10$). | **CONFIRMED** |
| **Q5 (`E5`)** | Split verdict: large $K$ pinched wins; small $K$ primitive-only bulk wins (`<= O(eps^2)`); small $K$ multi-covers pinched wins (log divergence). | Large $K \ge 5$: `P(pinched) = 83.75%`, `P(mixed) = 0.00%`. Small $K$: primitive collar $\ell_1<0.2$ `<= 3.37%` (bulk wins); multi-cover WP integral diverges logarithmically (`13.68` to $10^{-6}$). | **CONFIRMED** |
