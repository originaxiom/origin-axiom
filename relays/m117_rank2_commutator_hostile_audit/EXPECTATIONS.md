# Pre-Registered Expectations — Card M117 (Hostile Audit of SM Seat's Rank-2 Commutator Lemma, P-904, P-922, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M117` (hostile mathematical audit of `origin/sm/banking:relays/sm_thoughts_2026-12-24/WHAT_HAS_TO_STAND.md`; strictly data-free, `0 of 19`)
- **Pre-registration rule:** Committed and pushed after reading `WHAT_HAS_TO_STAND.md` and **before** running any code, web search, or inspecting any other files.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Is the proof whole? The "$c = 0$" step, positive characteristics, and $T$-words):**
  - **Over characteristic `0`:** The lemma and induction proof are mathematically sound, with one wording ambiguity at the "$c = 0$" step: moving from $w_0 = a^{r+1} b^{s+1}$ to $w_1 = b a^{r+1} b^s$ uses $r + 1 \ge 1$ swaps (the number of $a$'s in **$w$**, NOT in $v$, which would be `0` when $v = b^s$), giving $2(r+1) c_{r, s} = 0 \implies c_{r, s} = 0$.
  - **Over positive characteristic $p > 0$ — the proof BREAKS:**
    1. **In characteristic `2`:** $D = D'$ ONLY gives $\operatorname{tr}(D) = 0$ (not $D = c I_2$!), and $2(r+1) c = 0$ is identically $0 = 0$; the proof breaks at length `1`.
    2. **In odd characteristic $p > 2$:** The $a$-shift gives $2(r+1) c_{r,s} = 0$, which is vacuous whenever $p \mid (r+1)$ (and even combining with the symmetric $b$-shift $2(s+1) c_{r,s} = 0$ fails whenever $p \mid (r+1)$ AND $p \mid (s+1)$, first at $p = 3, r = s = 2$, length `4`).
    - We will test explicitly over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$ in sizes $n = 3, 4, 5$ whether the lemma $\operatorname{tr}(w) = \operatorname{tr}(w\text{ back})$ and the stronger claim $m(v\text{ back}) = -m(v)'$ still hold or actually admit counterexamples in positive characteristic!
  - **Hostile check on the Theorem proof:** Check explicitly whether words containing **$T$** ($\operatorname{tr}(T w(a, b))$ vs $\operatorname{tr}(T w(a, b)\text{ back})$) can tell a state from its reverse even when $\operatorname{rank}(ab - ba) \le 2$ (a gap not addressed by the SM seat's proof, which only checked words in $a, b$!).
  - **Pass / Fail for E1:** PASS if exact algebraic + finite-field + $T$-word tests settle the exact status of both the proof and the lemma across all characteristics and check $T$-words.

- **E2 (Question 2 — Is the lemma known in the literature?):**
  - The rank-`1` case is classical (Laffey 1978, Guralnick 1979: simultaneous triangularizability), and the $3 \times 3$ case $\det(ab - ba) = 0$ is classical (Sibirskii 1968, Procesi 1976, Formanek, Teranishi, Aslaksen–Drensky–Sadikova 2004). We will search the matrix-theory / invariant-theory literature for the exact general-$n$ rank-$\le 2$ commutator theorem (e.g. Laffey, Šmigoc, Sourour, Đoković, Brešar, Procesi, etc.) and report exact citations or confirm if only partial / special-size versions appear.
  - **Pass / Fail for E2:** PASS if we give verified literature citations with exact theorem scopes.

- **E3 (Question 3 — Sharpness of $n \ge |H| + 4$ for every $|H|$, and what is lost with an axis $m \ge 2$):**
  - **Without an axis ($m = 1$, $T^2 = 1$):** We predict $n = |H| + 4$ is **sharp for EVERY $|H| \ge 0$**: for $|H| = 0$ at $n = 4$, and for all $|H| \ge 1$ via $\rho_5 \oplus \mathbf{1}^{\oplus(|H|-1)}$ (where every summand has the same nonzero hand `+1`), and we will also test whether **irreducible** unitary representations of $\pi_1(X_1)$ achieve $n = |H| + 4$ for $|H| = 1, 2, 3$.
  - **With an axis of order $m \ge 2$ ($T^{2m} = 1$, $U = T^2 \neq 1$):** We predict **two places are lost for $|H| \ge 2$ (one place at $|H| = 1$)**! Specifically, using the orbifold forms index $H(W) = \operatorname{tr}(P_g) + \operatorname{tr}(P_{g'}) - \operatorname{tr}(P_U)$ with $d_U = \dim\ker(U - 1)$ allowed as small as $|H| < n$, $\dim\ker(l - 1)$ is bounded below only by $\max(0, 2|H| - n)$ (while $n = 3$ still never tells because $T l T^{-1} = l^{-1}$ and $\det l = 1$ force $+1$ as an eigenvalue in odd dim `3`), dropping the theoretical bound from $n \ge |H| + 4$ to:
    $$n \;\ge\; \max(4,\; |H| + 2).$$
    We will verify the exact $X_m(H)$ index formula directly against our `M105` Mayer–Vietoris engine AND search explicitly for flat unitary representations on $X_m$ ($m \ge 2$) achieving $(n, |H|) = (4, 1), (4, 2), (5, 3)$!
  - **Pass / Fail for E3:** PASS if sharpness for all $|H| \ge 0$ without axis AND the exact axis bound + explicit realizations with an axis are verified in code.

- **E4 (Question 4 — Can a least-size telling state stand without an anomaly on this line, or is that shut?):**
  - **Gauge anomaly of $W$ itself ($G = \overline{\langle a, b \rangle} \subset \mathrm{U}(n)$ gauged on $W$ in $D = 4$):** We prove that **every self-conjugate unitary representation ($W \cong \bar W$) has $\operatorname{tr}(w) = \operatorname{tr}(w\text{ back})$ identically** (cannot tell!), and we predict **NO continuous compact Lie group $G$ has a non-self-conjugate anomaly-free 4D representation of dimension `5`** (so at $|H| = 1, n = 5$ this is **SHUT** for any continuous gauge group on $W$ itself; we will determine the exact minimum dimension of a non-self-conjugate anomaly-free 4D representation, and also check finite/discrete $G$ and the line's $\Lambda^{\text{even}}(W)$ / `B2075` / `B2078` anomaly structure!).
  - **Pass / Fail for E4:** PASS if all anomaly readings (continuous $G$ on $W$, $\Lambda^{\text{even}}(W)$ on `B2075`/`B2078`, and discrete/global anomalies) are rigorously settled.

- **E5 (Strict scope — `0 of 19`):** Pure mathematics, strictly data-free.
