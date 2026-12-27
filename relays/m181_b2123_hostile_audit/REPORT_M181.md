# Hostile Audit Report: `M181` (`B2123`, `P-973`)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Target:** `origin/main @ 67804a79c` (`B2123`, cross-checked against `B1813`)  
**Custody:** Pre-read expectations sealed prior to opening `B2123` or `B1813` at `d40422b8c` (`relays/m181_b2123_hostile_audit/EXPECT_M181.md`). Zero code copied or run from `origin/main`; `verification/next_letter.py`, `three_shares.py`, and `verification/sealed/` untouched. Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.  
**Independent Scripts & Raw Outputs:** `audit_m181_b2123.py` (`audit_m181_run.txt`) + disjoint Gauss reduced-form cross-check `referee_m181_global_check.py` (`referee_m181_run.txt`, **`0` violations**).

---

## Executive Summary

| M181 Question | Verdict | Bottom Line |
|---|---|---|
| **1. Theorem 1** | **CONCLUSIONS HOLD; PROOF NEEDS 5 TIGHTENINGS (1 BROKEN COMMA IN EXAMPLE)** | All three statements (a) $s<1$, (b) $s>1$, (c) $s=1$ are **true**, but the written proof has five concrete gaps/slips: (i) $s>1$ example comma reads as two weights, **neither** of which works alone (only their **sum** works); (ii) *"no unit gives a power"* fails for rational orbits like $(1, 1)$ (discrete!) and needs an irrational orbit + continuity; (iii) *"All are continuous and above nothing"* is false for $m(x)$; (iv) $c$ must be explicitly the **joint** minimum of $t/e$ and $t'/e$, with separate even/odd CF density; (v) $t = t' = c e$ on $[0,1]$ only covers $p/q \in [1/2, 2]$ and needs a 2-line subtraction induction to reach all $(0, \infty)^2$. |
| **2. What is put in** | **TWO DISTINCT ASSUMPTIONS** | *"ratio of a weight that changes little where the records do"* bundles **(A) global path-potential ratio** ($P = f(\text{after})/f(\text{before})$, strictly stronger than Markovianity) and **(B) continuum continuity of $f$ on $(0, \infty)^2$**. Dropping (A) admits an infinite-dimensional family of smooth, scale-invariant, step-free Markov rules $\pi(p/q)$ (fair coin, $\pi_\beta(r) = r^\beta/(1+r^\beta)$ for all $\beta \le 1$, and **all of `B1813`**). Dropping (B) admits tree-only weights ($2^{-n(p,q)}$), orbit-dependent weights, and Hamel pathologies. |
| **3. Sentence on the clock (`B1813`)** | **FALSE FOR THE NEXT-LETTER RULE; TRUE ONLY FOR CUMULATIVE PAST WEIGHT** | **None** of `B1813`'s rules $s \in [0, 1]$ needs somebody counting steps to choose the next letter! Solving the Farey operator $\mathcal{F}_s v_s = e^{P(s)} v_s$ gives an exact, stationary, scale-invariant, **100% step-free** next-letter rule $P_s(l \mid p, q) = h_s(p+q,q)/(h_s(p+q,q)+h_s(p,p+q))$ for every $s \in [0, 1]$ (reproducing $e^{-|W|P(s)-s\ell(W)}$ to `< 4.2e-8`). The fair coin ($s=0$) exposes the slip immediately. Only reconstructing the *cumulative weight from the start* $e^{-nP(s)} h_s(p_n, q_n)$ without $n$ fails for $s < 1$. |
| **4. The three phrases** | **ALL THREE SAY MORE THAN THEOREM 1 (TO DIFFERENT DEGREES)** | **"It picks none"** hides that Theorem 1 picks a unique singular measure class (giving measure `0` to all closed histories) and leaps over the gap to Section 3's closed-history count; **"A size is how much one is told"** holds only asymptotically after many rounds of a closed word and adds Shannon surprisal (in nats); **"no length of time is marked"** is closest (exact Pareto run-length tail) but calls steps *"time"* and overlooks the unit step $k=1$ and closed-ring scales $\ell(w)$. |
| **5. Section 3 table** | **EXACT MATCH AT EVERY PRINTED DIGIT** (+1 primitivity note) | Independently enumerated all `643,030` primitive (`643,073` all) closed odd ($\det=-1$) classes up to $T \le 4,500$, cross-checked by disjoint Gauss reduced forms ($D = T^2+4$, exact `83/83` & `79/79` bijection at $T \le 30$). Matches `0.164 / 0.501 / 0.335` (`T <= 300`) and `0.1667 / 0.4998 / 0.3335` (`T <= 4,500`) to every digit. Note: the smallest 3-sign closed odd history `(1,1,1)` (*three ticks*, `tr=4`, $\ell=2.8873$) is **imprimitive** ($T^3$); `(1,1,3)` (`tr=8`, $\ell=4.1894$) is the smallest **primitive** one. |

---

## 1. Theorem 1 — Line-by-Line Hostile Check

All three conclusions of Theorem 1 — (a) no positive continuous homogeneous weight for $s < 1$, (b) weights exist for $s > 1$ and almost surely freeze on one letter, (c) unique $f(p, q) = c/(p q)$ at $s = 1$ with $P(l \mid p, q) = p/(p+q)$ and almost sure eternal switching — **HOLD**. However, the proof as written has **five concrete gaps/slips** across the four items `M181` flagged:

### 1.1 "That *no unit* gives a power" — Real Rational-Orbit Gap in the Parenthetical Proof
`B2123` asserts:
> *"For the one over the other is the same before and after every step. The pairs that are joined by steps, and by steps undone, come near to every pair, so it is the same for all; and a number that changes little with $c$ and multiplies as $c$ does is a power."*

- **Caught gap:** Starting from $(1, 1)$ or **any rational-ratio pair** $(p, q)$ ($p/q \in \mathbb{Q}$), the set of pairs joined by steps $(p,q)\mapsto(p+q,q),(p,p+q)$ and steps undone is **DISCRETE** — for $(1, 1)$ it is the coprime integer lattice $\{(a, b) \in \mathbb{Z}_{>0}^2 : \gcd(a,b)=1\}$, which stays at distance $\ge 1/\sqrt{2} \approx 0.7071$ from $(1/2, 1/2)$ and does **not** come near to every pair!
- **How to repair cleanly:** It is specifically an **irrational-ratio** pair $(p, q)$ ($p/q \notin \mathbb{Q}$) whose positive-quadrant orbit under steps and steps undone is dense in $(0, \infty)^2$:
  - Repeated Euclidean subtraction stays in $(0, \infty)^2$ and drives $(r_n, r_{n+1}) \to (0, 0)$. For any target $(P, Q) \in (0, \infty)^2$, choose coprime $a, c \ge 1$ with $a/c \approx P/Q$, Bezout $b_0, d_0 \ge 0$ with $a d_0 - b_0 c = 1$, large $n$ so $r_n, r_{n+1} \ll \epsilon$, and $t \approx Q/(c r_{n+1})$ so $(b, d) = (b_0 + t a, d_0 + t c)$ gives $M = \begin{pmatrix}a&b\\c&d\end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}_{\ge 0})$ hitting $(P, Q)$ arbitrarily closely (verified in `audit_m181_b2123.py` `[1.3]`: from $(1, \phi)$, hitting $(0.5,0.5)$, $(\pi, e)$, $(0.123, 7.89)$ to `7.7e-7 .. 3.0e-4` at $n = 28$).
  - Then **continuity** of $g_c(p, q) = f(cp, cq)/f(p, q)$ on $(0, \infty)^2$ carries constancy from that single dense irrational orbit to **all** of $(0, \infty)^2$ (including rational pairs like $(1, 1)$!).
  - Once $g_c(p, q) = \chi(c)$ is independent of $(p, q)$, $\chi(c_1 c_2) = \chi(c_1)\chi(c_2)$ plus continuity in $c$ forces $\chi(c) = c^{-2s}$ by Cauchy's functional equation. Note that continuity of $f$ on $(0, \infty)^2$ is **doubly load-bearing** here (both to bridge from an irrational orbit to rational pairs and to exclude non-measurable Hamel solutions).

### 1.2 "The ends of the stretch from $0$ to $1$"
- **Validity of $[0, 1]$:** `B2123`'s verbal gloss (*"the smaller record, $x$ beside $1$, takes in the larger"*) is slightly loose at $x = 0$, because the *before*-step pair $(0, 1)$ is outside $(0, \infty)^2$. However, the *after*-step pairs $(1 + x, 1)$ and $(1, 1 + x)$ are strictly interior to $(0, \infty)^2$ at **both** ends $x = 0$ ($(1, 1)$) and $x = 1$ ($(2, 1), (1, 2)$). Defining $t(x) := f(1+x, 1)$ and $t'(x) := f(1, 1+x)$ on the closed interval $[0, 1]$ makes $t, t', e(x) = \frac{1}{1+x}$ continuous and strictly positive on compact $[0, 1]$, and the renewal identity $t(x) = m(x) + \sum_{k=1}^\infty (x+k)^{-2s} t'(1/(x+k))$ holds identically at **both** $x = 0$ and $x = 1$.
- **Over-broad word "All":** Writing *"All are continuous and above nothing on a stretch with its ends"* is **false for $m(x)$** (at $s = 1$, $m \equiv 0$, and $m(x) = \lim_{N\to\infty} f(x+N, 1) \ge 0$ need not be assumed continuous). Restrict *"All"* explicitly to $t, t', e$.
- **Endpoint $x = 0$ in $s < 1$:** At $x = 0, k = 1$, $(x+k)^{2-2s} = 1$, which `B2123` properly handled by writing *"from $k = 2$ on"* (for $s \le 1/2$, the RHS series diverges to $+\infty$, giving an even faster contradiction).

### 1.3 "That the least value is taken by the *other* of the two at the next place"
- **Joint minimum required:** `B2123` writes *"so $t/e$ and $t'/e$ have a least value $c$ and a greatest."* The proof requires $c$ to be the **joint** minimum $c := \min\bigl(\min_{[0,1]} t/e,\; \min_{[0,1]} t'/e\bigr)$ (if $t/e$ and $t'/e$ had separate minima $c \neq c'$, substituting $t' \ge c e$ at a minimizer of $t/e$ fails whenever $c' < c$).
- **Validity of the propagation:** With the joint minimum $c$, if $t(x_*)/e(x_*) = c$ at $s = 1$, then $c e(x_*) = m(x_*) + \sum_{k=1}^\infty \frac{(t'/e)(1/(x_*+k))}{(x_*+k)(x_*+k+1)} \ge m(x_*) + c e(x_*)$ genuinely forces $m(x_*) = 0$ and $(t'/e)\bigl(\frac{1}{x_*+k}\bigr) = c$ for every $k \ge 1$ — i.e. the least value IS taken by the **other** of the two at every next place!
- **Two missing closure lines for $s = 1$:**
  1. Because propagation alternates $t \to t' \to t \to t'$, concluding $t = t' = c e$ everywhere requires noting that the **even-depth** continued fractions $[0; k_{2n}, \dots, k_1 + x_*]$ (for $t$) and the **odd-depth** continued fractions $[0; k_{2n+1}, \dots, k_1 + x_*]$ (for $t'$) are **each separately dense in $[0, 1]$** for every $x_* \in [0, 1]$, including $x_* = 0$ and $x_* = 1$ (verified in `audit_m181_b2123.py` `[1.4]` to `<= 1.07e-8`).
  2. Proving $t = t' = c e$ on $[0, 1]$ only yields $f(p, q) = c/(pq)$ on the cone $p/q \in [1/2, 2]$. Extending to all $(p, q) \in (0, \infty)^2$ requires the 2-line subtraction induction $f(k+1+x, 1) = f(k+x, 1) - f(k+x, k+1+x)$ (using $(k+1+x)/(k+x) \in (1, 2]$), and *"never stops changing"* uses the countable union of $m = m' = 0$ over all future finite prefixes.

### 1.4 The Three Cases — Concrete Broken-Comma Bug in Case (b) ($s > 1$)
- **Contraction bound:** $(T_s^2 e)(x)/e(x) \le 2^{2-2s}$ holds across all $x \in [0, 1]$ (`audit_m181_b2123.py` `[1.2]`: `0.4106 <= 0.7071` at $s=1.25$, `0.2091 <= 0.5` at $s=1.5$, `0.0712 <= 0.25` at $s=2.0$). The proof silently invokes the joint maximum $C = \max(\max t/e, \max t'/e)$ to bound $t, t' \le C e$, and implicitly assumes the starting pair is in $p/q \in [1/2, 2]$ (harmless: any $(p, q)$ enters $(1/2, 2)$ on its first change).
- **Broken comma / false-if-split example in Case (b):** `B2123` writes:
  > *"That there are such weights: half of $p^{-2s} + q^{-2s}$, and the sum of $(a p + b q)^{-2s}$ over all $a, b$ from one on without a common part."*
  - Read as **two separate examples** (invited by the plural *"such weights"* and the comma before *"and"*), **NEITHER satisfies $f(p, q) = f(p+q, q) + f(p, p+q)$** (`audit_m181_b2123.py` `[1.1]` at $s=3, (p,q)=(1.3, 0.9)$):
    - $g_1(p, q) = \frac{1}{2}(p^{-2s} + q^{-2s})$ gives $g_1(p+q, q) + g_1(p, p+q) - g_1(p, q) = +(p+q)^{-2s} = +8.8199 \times 10^{-3} \neq 0$;
    - $g_2(p, q) = \sum_{\gcd(a,b)=1,\, a,b\ge 1} (a p + b q)^{-2s}$ gives $g_2(p+q, q) + g_2(p, p+q) - g_2(p, q) = -(p+q)^{-2s} = -8.8199 \times 10^{-3} \neq 0$.
  - Only their **SUM** $g_1 + g_2$ cancels the $\pm(p+q)^{-2s}$ residuals identically (`residual = 8.4e-10` at truncation $a, b < 70$)! More generally, $c_1 p^{-2s} + c_2 q^{-2s} + (c_1 + c_2) g_2(p, q)$ gives a 2-parameter family for any $c_1, c_2 \ge 0$ not both $0$ (and $(I - T_s)^{-1}(m, m')$ an infinite-dimensional cone). **Fix:** replace `", and "` with `" plus "` (or `"together with"`).

---

## 2. What Is Put In — One Thing or Two? What Is Let In If Given Up?

`B2123`'s strongest premise — *"Every pair has a weight, a number above nothing that changes little where the records change little; and the chance of a step is the weight after it over the weight before"* — is **TWO distinct assumptions** (and the first is strictly stronger than `B2123`'s gloss *"what counts is where one has come to, and not how"*):

1. **(A) Global cumulative weight-ratio form (potential / coboundary structure):** Not merely Markovianity ($P(l \mid \text{history}) = \pi(p, q)$), which says the *next-step chance* depends only on $(p, q)$, but that the *cumulative path probability* from the start factors as a ratio $f(p, q)/f(p_0, q_0)$ of a single function $f$ of $(p, q)$. On the discrete Stern–Brocot tree from $(1, 1)$, every reachable pair has a unique path, so **every** Markov rule $\pi(p, q)$ trivially has a tree weight $f_{\text{tree}}(p, q) = \prod_{\text{path}} P(\text{step})$ — thus **(A) alone eliminates nothing on the tree**.
2. **(B) Continuum continuity of the weight $f$ itself on $(0, \infty)^2$ (*"changes little where the records do"*):** Demanding that $f$ (not merely $\pi$!) extends continuously to $(0, \infty)^2$ imposes an infinite family of rigid periodic-orbit coboundary locks: for **every** periodic word $W$ with Perron–Frobenius eigenvalue $\lambda_W$ and eigenvector $v_W$, the cycle exponent
   $$s_{\text{eff}}(W) := -\frac{\ln P(W \mid v_W)}{2 \ln \lambda_W}$$
   must equal the **exact same constant $s$** for all $W$!

### What Is Let In If Given Up?
- **Give up (A) (weight-ratio form), while keeping smooth Markov chance $\pi(p, q)$, No unit ($\pi(cp, cq) = \pi(p, q)$), No count of steps, and Going on:**
  - Lets in an **infinite-dimensional space** of smooth, scale-invariant, step-free Markov rules $P(l \mid p, q) = \pi(p/q) \in (0, 1)$ satisfying $\prod_{k=0}^\infty \pi(x+k) = 0$ and $\prod_{k=0}^\infty (1 - \pi(1/(x+k))) = 0$.
  - Concrete examples verified in `audit_m181_b2123.py` `[2.1]` (all smooth, scale-invariant, step-free, eternally switching for $\beta \le 1$, yet violating the coboundary lock for every $\beta \neq 1$):

    | Smooth scale-invariant rule $\pi_\beta(r) = \frac{r^\beta}{1 + r^\beta}$ | $s_{\text{eff}}(lr)$ | $s_{\text{eff}}(llr)$ | $s_{\text{eff}}(lllr)$ | $s_{\text{eff}}(llrr)$ | Continuous $f(p,q)$? |
    |---|---|---|---|---|---|
    | $\beta = -1$ ($q/(p+q)$, anti-preferential) | `0.500000` | `0.708551` | `1.013607` | `0.696610` | **NO** (spread `0.5136`) |
    | $\beta = 0$ (**fair coin** $\pi \equiv 1/2$) | `0.720210` | `0.789487` | `0.884794` | `0.786440` | **NO** (spread `0.1646`) |
    | $\beta = +1/2$ ($\sqrt{p}/(\sqrt{p}+\sqrt{q})$) | `0.852711` | `0.878931` | `0.913104` | `0.878075` | **NO** (spread `0.0604`) |
    | $\beta = +1$ (**`B2123` rule** $p/(p+q)$) | `1.000000` | `1.000000` | `1.000000` | `1.000000` | **YES** (`s = 1` exact) |
    | $\beta = +2$ ($p^2/(p^2+q^2)$, sticks w.p. $> 0$) | `1.336138` | `1.319876` | `1.301732` | `1.319849` | **NO** (spread `0.0344`) |

  - Also lets in biased coins $\pi \equiv \theta \in (0, 1)$, non-monotone ratio rules, **and every rule in `B1813`'s entire $s \in [0, 1]$ continuum** (Section 3 below).
- **Give up (B) (continuity of $f$), while keeping (A) + No unit + Going on:**
  - On the discrete tree from $(1, 1)$, lets in **every** eternally switching rule via its tree weight (including the fair coin $f = 2^{-n(p,q)}$).
  - On $(0, \infty)^2$, lets in discontinuous weights defined independently on each of the uncountably many $\mathrm{SL}_2(\mathbb{Z})$-orbits, as well as non-measurable Cauchy–Hamel scale homomorphisms $\chi(c_1 c_2) = \chi(c_1)\chi(c_2)$.

---

## 3. The Sentence on the Clock (`B1813`) — Is It So?

`B2123` claims:
> *"Each of those rules [B1813's $s \in [0, 1]$] but the last has a second factor, one for every letter, without which its chances do not add up to one: that is theorem 1 (a). **So it needs somebody who counts the steps.** At the one end, $s = 0$, there is nothing but that factor, a half for each letter: that is the coin. Whoever counts the steps can have any of them. Whoever has the two records and does not count has the last one."*

**Verdict: NO — NOT FOR THE INSIDE NEXT-LETTER RULE.** The sentence is **false** about choosing the next letter from inside, and **true only** about writing the *cumulative probability of the entire past path* as a function of $(p_n, q_n)$ alone without knowing $n$.

### Proof & Exact Numerical Construction (`audit_m181_b2123.py` `[3.1]`)
For every $s \in [0, 1]$, the single-step Farey transfer operator on symmetric homogeneous functions $h_s(c p, c q) = c^{-2s} h_s(p, q)$ ($v_s(x) := h_s(x, 1)$ on $[0, 1]$),
$$(\mathcal{F}_s v_s)(x) = (1 + x)^{-2s}\!\left[v_s\!\left(\frac{x}{1+x}\right) + v_s\!\left(\frac{1}{1+x}\right)\right] = \Lambda(s)\, v_s(x), \qquad P(s) = \ln\Lambda(s),$$
possesses a unique strictly positive real-analytic eigenfunction $v_s$ (smoothly solved via $u_s(x) = x v_s(x)$ on `64` Chebyshev–Lobatto nodes for all $s \in [0, 1]$). Dividing $h_s(p+q, q) + h_s(p, p+q) = e^{P(s)} h_s(p, q)$ by $e^{P(s)} h_s(p, q)$ yields an **exact, stationary, scale-invariant, 100% step-free inside next-letter rule**:
$$P_s(l \mid p, q) = e^{-P(s)} \frac{h_s(p+q, q)}{h_s(p, q)} = \frac{h_s(p+q, q)}{h_s(p+q, q) + h_s(p, p+q)}, \qquad P_s(r \mid p, q) = 1 - P_s(l \mid p, q).$$

| $s$ | $\Lambda(s) = e^{P(s)}$ | $P(s)$ | $P_s(l \mid 1,1)$ | $P_s(l \mid 2,1)$ | $P_s(l \mid 5,1)$ | Max rel. err of $P_s(W \mid v_W)$ vs. $e^{-\|W\|P(s) - s\ell(W)}$ |
|---|---|---|---|---|---|---|
| `0.00` | `2.0000000` | `0.6931472` ($\ln 2$) | `0.500000` | `0.500000` | `0.500000` | `2.89e-15` |
| `0.25` | `1.6456690` | `0.4981470` | `0.500000` | `0.531656` | `0.565771` | `8.60e-15` |
| `0.50` | `1.3651123` | `0.3112367` | `0.500000` | `0.567126` | `0.639684` | `7.72e-15` |
| `0.75` | `1.1476800` | `0.1377425` | `0.500000` | `0.608694` | `0.724075` | `3.30e-11` |
| `0.90` | `1.0472920` | `0.0462078` | `0.500000` | `0.639288` | `0.783009` | `4.13e-08` |
| `1.00` | `1.0000000` | `0.0000000` | `0.500000` | `0.666667` | `0.833333` | `4.51e-14` |

- **Why `B2123`'s sentence overreaches:** Multiplying by the fixed constant $e^{-P(s)}$ at *each* step is **not** counting steps — it is literally dividing $h_s(p+q, q)$ and $h_s(p, p+q)$ by their own sum! The fair coin ($s = 0$: $P_0(l \mid p, q) = 1/2$) already refutes the claim in the very next sentence of `B2123`: somebody inside flipping a fair coin **never counts how many steps have passed**.
- **What IS true:** After $n$ steps, the *cumulative* path probability $\mathbb{P}_s(\text{path}) = e^{-n P(s)} h_s(p_n, q_n)/h_s(p_0, q_0)$ carries the factor $e^{-n P(s)}$ explicitly whenever $P(s) > 0$ ($s < 1$). So somebody inside can **run** any $s \in [0, 1]$ without counting steps, but can **reconstruct the cumulative probability of the whole past from $(p_n, q_n)$ alone** (without knowing $n$) **only at $s = 1$** ($P(1) = 0$).

---

## 4. The Three Phrases — Which Says More Than Theorem 1?

All three phrases go beyond Theorem 1 to different degrees, ranked from largest overreach to closest fit:

1. ***"It picks none."*** *(Section 3, plus "Here it has a measure")* — **Largest overreach / subtle sleight of hand.**
   - **What Theorem 1 proves:** Every finite prefix has positive probability $1/(p_w q_w) > 0$, and every single infinite path has probability `0` (non-atomic measure).
   - **What it says beyond Theorem 1:** First, Theorem 1 **does** pick a **unique singular measure class** (Gauss/Khinchin statistics: $N/\log_2 N$ switches, infinite mean run length), assigning probability **`0`** to *every* closed/periodic history, *every* bounded-partial-quotient history (e.g. golden ratio), and *every* fair-coin-typical ($s=0$) history. Second, Section 3's transition from *"Here it has a measure"* directly to counting **closed** odd histories up to trace $T$ is **not** supplied by Theorem 1 (under Theorem 1's inside measure, all closed histories together have probability `0`, as `B2123` acknowledges in *"What stands against it"* #4).
2. ***"A size is how much one is told."*** *(Section 2.2)* — **Clear interpretive addition + asymptotic caveat.**
   - **What Theorem 1 proves:** Along repeated rounds of a closed hyperbolic word $w$, $-\ln P(w \mid M_w^k(1,1)) \to \ell(w)$ as $k \to \infty$ (`audit_m181_b2123.py` `[4.1]`: for `lr`, $\ell = 1.9248$, rounds $k = 0..5$ give `1.7918, 1.8971, 1.9206, 1.9242, 1.9248, 1.9248`; for `llr`, $\ell = 2.6339$, rounds give `2.4849 -> 2.6339`).
   - **What it says beyond Theorem 1:** It fails before the eigenray limit (on round `0` from $(1, 1)$ or from an arbitrary state $(p, q)$), does not assign a "size" to non-closed stretches, and reading $-\ln p$ (in nats, base $e$) as *"how much one is told"* adds an external Shannon-surprisal interpretation on top of the transition probability.
3. ***"no length of time is marked."*** *(Section 2.3)* — **Closest to Theorem 1, with minor semantic overreach.**
   - **What Theorem 1 proves:** Exact Pareto survival bound $P(l^k \mid x+k, 1) = \frac{x+k}{x+2k} \in \bigl(\frac{1}{2}, \frac{k+1}{2k+1}\bigr]$ for all $x \in (0, 1], k \ge 1$ (`audit_m181_b2123.py` `[4.2]`), giving infinite mean run length and no exponential decay scale (unlike $s < 1$'s characteristic run scale $1/P(s)$).
   - **What it still says beyond Theorem 1:** It labels discrete letter-step index *"time"*, and glides over two marked scales that *do* exist: the discrete unit step $k = 1$ (visible in $(k+1)/(2k+1)$ falling from $2/3$ at $k=1$ to $1/2$ as $k\to\infty$) and the definite per-round decay scale $\ell(w)$ of closed rings.

---

## 5. Section 3 Table — Independent Exhaustive Count

We independently enumerated all closed odd ($\det = -1$) conjugacy classes in $\mathrm{GL}_2(\mathbb{Z})$ with positive trace $T \le 300$ and $T \le 4,500$ as canonical odd-length necklaces $(a_1, \dots, a_{2m+1})$ ($A_a = \begin{pmatrix}0&1\\1&a\end{pmatrix}$), tracking **both** primitive-only classes and all (including odd-power) classes (`audit_m181_b2123.py`, `3.92s`), and cross-checked `T <= 30` against a completely disjoint enumeration of Gauss reduced indefinite binary quadratic forms of discriminant $D = T^2 + 4$ (`referee_m181_global_check.py`: exact `83/83` ALL and `79/79` PRIMITIVE bijection, `{0: 29, 1: 43, 3: 11}` and `{0: 27, 1: 42, 3: 10}`, **`0` discrepancies**):

| Signs kept mod 2 | Exact share | `B2123` (`T <= 300`) | Ours: Primitive (`4,354`) | Ours: All (`4,366`) | `B2123` (`T <= 4,500`) | Ours: Primitive (`643,030`) | Ours: All (`643,073`) |
|---|---|---|---|---|---|---|---|
| **All three (`M == I mod 2`)** | **1/6** (`0.1667`) | `0.164` | `713` (**`0.1638`**) | `717` (**`0.1642`**) | `0.1667` | `107,195` (**`0.1667`**) | `107,212` (**`0.1667`**) |
| **One** | **1/2** (`0.5000`) | `0.501` | `2,183` (**`0.5014`**) | `2,188` (**`0.5011`**) | `0.4998` | `321,407` (**`0.4998`**) | `321,425` (**`0.4998`**) |
| **None** | **1/3** (`0.3333`) | `0.335` | `1,458` (**`0.3349`**) | `1,461` (**`0.3346`**) | `0.3335` | `214,428` (**`0.3335`**) | `214,436` (**`0.3335`**) |

- **Verdict on the table:** **100% EXACT MATCH** at every printed digit in `B2123` Section 3 (under both primitive-only and all odd-power counts, both unweighted by trace cutoff $T$).
- **Two precision notes on the paragraph below the table:**
  1. Our enumeration confirms both smallest 3-sign closed odd histories (`tr = 4`, $\ell = 2\operatorname{arcsinh}(2) = 2.887271 \approx 2.89$, $e^{-\ell} = 0.055728$, word `(1, 1, 1)` = *three ticks*; and `tr = 8`, $\ell = 2\operatorname{arcsinh}(4) = 4.189425 \approx 4.19$, $e^{-\ell} = 0.015155$, word `(1, 1, 3)` = *two ticks, two adds, and one tick*; followed by `tr = 12`, `(1, 1, 5)`, and a tie at `tr = 16`, `(1, 1, 7)` and `(1, 3, 3)`).
  2. **Primitivity catch:** `(1, 1, 1)` (*three ticks*) is **IMPRIMITIVE** — it is the **3rd power** of the single tick `(1,)` (`tr = 1`, which itself keeps `0` signs!). If one restricts to *primitive* closed odd histories, the smallest one keeping all three signs is `(1, 1, 3)` (`tr = 8`, $e^{-4.19}$), not three ticks. `B2123` should state explicitly whether odd powers are included in *"closed odd histories"*.
