# Hostile Audit Report: `M184` (`B2124` §4 — *"No level hears which way round"*)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Target:** `origin/main @ da0d41275` (`B2124` §4, Theorem *"No level hears which way round"*)  
**Custody:** Pre-read expectations sealed prior to opening updated `B2124` §4 at `90275e021` (`relays/m184_b2124_genus_hostile_audit/EXPECT_M184.md`). Zero code copied or run from `origin/main` (`verification/no_level_hears_which_way_round.py` untouched). Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.  
**Independent Scripts & Raw Outputs:** `audit_m184_genus_remainders.py` (`audit_m184_run.txt`) + constructive verifier `verify_m184_elementary_proof.py` (`verify_elementary_run.txt`, **`0` violations**).

---

## Executive Summary

1. **Retraction Accepted in Full:** `main` is **100% right** — we retract our Track C remark in `REPORT_P974_S3_AND_CONES.md` that a non-real character at level $N \ge 5$ of $\mathrm{PGL}_2(\mathbb{Z}/N\mathbb{Z})$ would distinguish chiral histories. Once $J$ is among the moves, **no level $N$ distinguishes a history from its mirror or its reverse**.
2. **Direct Answer to `M184`'s Question (*"does the step from the genus to the remainders hold for odd histories too, whose determinant is minus one?"*):**
   - **YES — $\det M = -1$ does NOT break the genus-to-remainders step.** The equivariance identity $Q_{P^{-1} M P}(v) = (\det P)^{-1} Q_M(P v)$ depends only on $\det P$ (not on $\det M$), and $D = T^2 + 4 > 0$ is non-square for every $T \ge 1$, so Gauss's Principal Genus Theorem applies equally to odd ($\det = -1$) and even ($\det = +1$) stretching histories.
3. **Hostile Audit of `B2124` §4's Written Genus Proof — 3 Genuine Gaps Caught (1 With an Explicit $P = I$ Counterexample at $N = 4$!):**
   - **Gap 1 (Factor-of-2 trap at every EVEN level $N$ — explicit counterexample!):** Saying *"Forms of one genus are the same over the remainders by every $N$, by a change of determinant one. So the reverse is at each level one with the mirror"* **fails literally mod $N$ whenever $2 \mid N$ and $\operatorname{tr} M$ is even** (`2` cases at $N=2$, `56` at $N=4$, `96` at $N=6$, `432` at $N=8$). Because recovering $a = \frac{T - (d-a)}{2}$ and $d = \frac{T + (d-a)}{2}$ divides by `2`, equating $Q_1 \circ P \equiv Q_2 \pmod N$ allows $P^{-1} M^T P \equiv J M J + \frac{N}{2} I \not\equiv J M J \pmod N$! **Fix:** invoke genus equivalence **mod $2N$** (or over $\mathbb{Z}_p$, including $\mathbb{Z}_2$), then divide by `2`.
   - **Gap 2 (Imprimitive forms $g = \gcd(b, d - a, c) > 1$):** Gauss's class group and genus theorem apply to *primitive* forms; actual hyperbolic histories frequently have $g > 1$ (`604/2,026` even and `286/2,242` odd words in our test). **Fix (1 line):** divide both $Q_1, Q_2$ by $g$ first, apply Gauss's theorem over $\mathbb{Z}_p$ (mod $2 g N$), and multiply back by $g$.
   - **Gap 3 (Minor phrasing for odd histories):** For odd words in $\{A_a = J L^a\}$, $A_a^T = A_a$, so $M^T$ is the *reverse directly* (no mirror needed), whereas *"reverse up to the mirror"* is the even-word identity $M_w^T = J M_{\operatorname{rev}(w)} J$ (still the same matrix $M^T$ and form $(b, d-a, -c)$).
4. **Stronger & Simpler Replacement — A 5-Line Completely Elementary Proof (No Gauss Genus Theory, No Hyperbolicity, No Determinant Restriction!):**
   - In fact, the theorem holds for **EVERY $2 \times 2$ integer matrix $M \in M_2(\mathbb{Z})$** (even, odd, arbitrary determinant, stretching or not, primitive or imprimitive) by an explicit 5-line constructive proof using only Hensel's lemma and CRT (verified on `9,500 / 9,500` matrices across `19` levels $N = 2..60$, **`0` failures**).
5. **Bonus Refinement on `B2124` §4's Control:** Without $J$ (in $\mathrm{SL}_2(\mathbb{F}_p)$), **only primes $p \equiv 3 \pmod 4$** (`p = 3`: `16/24` split; `p = 7`: `96/335` split) hear the mirror; for **every prime $p \equiv 1 \pmod 4$** (`p = 5`: `0/120` split; `p = 13, 17, ...`), $\sqrt{-1} \in \mathbb{F}_p$ puts $i J \in \mathrm{SL}_2(\mathbb{F}_p)$ ($\det(i J) = +1$), fusing $M$ and $J M J$ even without $J$!

---

## 1. Hostile Audit of `B2124` §4's Genus Proof (Even & Odd Histories)

### 1.1 Why $\det M = -1$ Does NOT Break the Genus Step
Define $Q_M(v) := v^T S^T M v = c x^2 + (d - a) x y - b y^2$ where $S^T = \begin{pmatrix}0 & 1\\ -1 & 0\end{pmatrix}$. Because $P^T S^T P = (\det P) S^T$ for any $P \in \mathrm{GL}_2(R)$,
$$Q_{P^{-1} M P}(v) = (\det P)^{-1}\, Q_M(P v).$$
Notice that **$\det M$ never enters this transformation law**. For any $P$ with $\det P = +1$, $Q_{P^{-1} M P} = Q_M \circ P$ identically for both $\det M = +1$ and $\det M = -1$. Moreover:
- Both $M^T = \begin{pmatrix}a & c\\ b & d\end{pmatrix}$ and $J M J = \begin{pmatrix}d & c\\ b & a\end{pmatrix}$ have the same trace $T = a + d$ and the same determinant $\det M \in \{+1, -1\}$.
- Their associated forms $Q_1 = (b, d - a, -c)$ and $Q_2 = (b, a - d, -c)$ are opposite forms of discriminant $D = (d - a)^2 + 4 b c = T^2 - 4\det M$, which is **never a square** for any stretching history ($T \ge 3$ when $\det = +1$; $T \ge 1$ when $\det = -1$, since $T^2 < T^2 + 4 < (T+1)^2$ for $T \ge 2$ and $D = 5$ for $T = 1$).
- Therefore, once divided by their shared content $g = \gcd(b, d-a, c)$, the primitive opposite forms $\tilde{Q}_1, \tilde{Q}_2$ represent inverse classes in $\mathrm{Cl}^+(D/g^2)$, differ by a square $[\tilde{Q}_1]^2$, and by Gauss's Principal Genus Theorem are **$\mathrm{SL}_2(\mathbb{Z}_p)$-equivalent over $\mathbb{Z}_p$ for every prime $p$** — equally for $\det = +1$ and $\det = -1$.

### 1.2 Gap 1 — Explicit Counterexample to Literal Mod-$N$ Form Equivalence at Even $N$
`B2124` §4 writes *"Forms of one genus are the same over the remainders by every $N$, by a change of determinant one. So the reverse is at each level one with the mirror."*
Because $S^T M = \operatorname{Sym}(Q_M) + \frac{T}{2} S^T$, recovering $a = \frac{T - (d-a)}{2}$ and $d = \frac{T + (d-a)}{2}$ from $(Q_M, T)$ **divides by `2`**. Equating $Q_1 \circ P \equiv Q_2 \pmod N$ for even $N$ therefore only constrains $P^{-1} M^T P$ modulo $N/2$, leaving a $+\frac{N}{2} I$ shift whenever $\operatorname{tr} M$ is even:

- **Exhaustive count (`audit_m184_run.txt`):** Matrices $M \in \mathrm{GL}_{\pm 1}(\mathbb{Z}/N\mathbb{Z})$ admitting $P \in \mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$ with $Q_1 \circ P \equiv Q_2 \pmod N$ yet $P^{-1} M^T P \not\equiv J M J \pmod N$:
  - Odd $N = 3, 5, 7, 9$: **`0`** cases.
  - Even $N = 2, 4, 6, 8$: **`2, 56, 96, 432`** cases!
- **Concrete hyperbolic odd & even counterexamples at $N = 4$ (`verify_elementary_run.txt`):**
  - **Odd history $M = A_1 A_3 A_2 = \begin{pmatrix}3 & 7\\ 4 & 9\end{pmatrix}$** ($\det = -1, \operatorname{tr} = 12$; $M \equiv \begin{pmatrix}3 & 3\\ 0 & 1\end{pmatrix} \pmod 4$): here $Q_1 = (3, 2, 0) \equiv Q_2 \pmod 4$, so even **$P = I \in \mathrm{SL}_2(\mathbb{Z}/4\mathbb{Z})$** equates $Q_1 \circ I \equiv Q_2 \pmod 4$ — **yet** $I^{-1} M^T I = \begin{pmatrix}3 & 0\\ 3 & 1\end{pmatrix} \not\equiv \begin{pmatrix}1 & 0\\ 3 & 3\end{pmatrix} = J M J \pmod 4$ (difference $= 2 I \pmod 4$)!
  - **Even history $M = L^2 R L R = \begin{pmatrix}8 & 5\\ 3 & 2\end{pmatrix}$** ($\det = +1, \operatorname{tr} = 10$; $M \equiv \begin{pmatrix}0 & 1\\ 3 & 2\end{pmatrix} \pmod 4$): $P = \begin{pmatrix}0 & 1\\ 3 & 2\end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}/4\mathbb{Z})$ equates $Q_1 \circ P \equiv Q_2 = (1, 2, 1) \pmod 4$, **yet** $P^{-1} M^T P = \begin{pmatrix}0 & 3\\ 1 & 2\end{pmatrix} \not\equiv \begin{pmatrix}2 & 3\\ 1 & 0\end{pmatrix} = J M J \pmod 4$ (difference $= 2 I \pmod 4$)!
- **One-phrase repair:** Take the $\mathrm{SL}_2$-equivalence of the primitive forms over **$\mathbb{Z}_p$** (equivalently, **modulo $2 g N$** rather than modulo $N$). Multiplying by $g$ and dividing by `2` then forces $P^{-1} M^T P \equiv J M J \pmod N$ with zero $+ \frac{N}{2} I$ ambiguity!

---

## 2. A 5-Line Completely Elementary Proof (Stronger Theorem, Zero Genus Theory!)

In fact, one does not need Gauss's genus theory, hyperbolicity, primitivity, or $\det M = \pm 1$ at all:

> **Theorem (Elementary Strengthening).** *For **every** $2 \times 2$ integer matrix $M = \begin{pmatrix}a & b\\ c & d\end{pmatrix} \in M_2(\mathbb{Z})$ and **every** modulus $N \ge 1$, there exists an explicit $P \in \mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$ such that $P (J M J) \equiv M^T P \pmod N$ (equivalently $(P J) M (P J)^{-1} \equiv M^T \pmod N$ with $\det(P J) \equiv -1 \pmod N$).*

*Proof (5 lines).* By the Chinese Remainder Theorem, it suffices to work modulo a prime power $p^k$. Set $Q := P J = \begin{pmatrix}x & y\\ y & w\end{pmatrix}$ (symmetric); then $Q M \equiv M^T Q \pmod{p^k}$ reduces to the **single** linear equation $b x + (d - a) y - c w \equiv 0 \pmod{p^k}$ alongside $\det Q = x w - y^2 \equiv -1 \pmod{p^k}$ (so $\det P = -\det Q \equiv +1$). Let $g = \gcd(b, d - a, c, p^k)$. If $g = p^k$, $M$ is scalar mod $p^k$ and $P = I$ works; otherwise set $(b', e', c') = (b, d - a, c)/g$ so $p \nmid \gcd(b', e', c')$:
1. If $p \nmid b'$: take $Q = \begin{pmatrix}-e'/b' & 1\\ 1 & 0\end{pmatrix}$ ($\det Q = -1$ identically) $\implies P = \begin{pmatrix}1 & -e'/b'\\ 0 & 1\end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}/p^k\mathbb{Z})$.
2. If $p \nmid c'$: take $Q = \begin{pmatrix}0 & 1\\ 1 & e'/c'\end{pmatrix}$ ($\det Q = -1$ identically) $\implies P = \begin{pmatrix}1 & 0\\ e'/c' & 1\end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}/p^k\mathbb{Z})$.
3. If $p \mid b'$ and $p \mid c'$: then $p \nmid e'$. Set $x = 1$ and $y = (e')^{-1}(c' w - b')$; then $f(w) := w - y(w)^2 + 1 \equiv 0 \pmod{p^k}$ has $f(-1) \equiv 0 \pmod p$ and derivative $f'(w) = 1 - 2(e')^{-1} c' y(w) \equiv 1 \not\equiv 0 \pmod p$ (**even at $p = 2$!**), so Hensel's lemma lifts $w_0 = -1$ uniquely modulo $p^k$, giving $P = \begin{pmatrix}y & 1\\ w & y\end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}/p^k\mathbb{Z})$. $\square$

**Constructive verification (`verify_elementary_run.txt`):** Verified on **`9,500 / 9,500`** matrices (random, imprimitive, even, odd, non-hyperbolic) across `19` levels $N \in \{2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 16, 20, 24, 25, 27, 30, 32, 49, 60\}$ — **`0` failures**, plus exhaustive check over all `3,498` elements of $\mathrm{GL}_{\pm 1}(\mathbb{Z}/N\mathbb{Z})$ for $N = 2..9$ (`0` failures).

---

## 3. Bonus Verification of `B2124` §4's Control (`SL_2(F_p)` Without $J$)

- At $p = 3$: **`16 / 24`** distinct even hyperbolic classes split $M$ vs. $J M J$ in $\mathrm{SL}_2(\mathbb{F}_3)$.
- At $p = 7$: **`96 / 335`** distinct even hyperbolic classes split $M$ vs. $J M J$ in $\mathrm{SL}_2(\mathbb{F}_7)$.
- At $p = 5$: **`0 / 120`** split! In fact, for **every prime $p \equiv 1 \pmod 4$** (`p = 5, 13, 17, ...`), $\sqrt{-1} = i_p \in \mathbb{F}_p$ exists, so $i_p J = \begin{pmatrix}0 & i_p\\ i_p & 0\end{pmatrix}$ has $\det(i_p J) = -i_p^2 = +1 \in \mathrm{SL}_2(\mathbb{F}_p)$ and conjugates $M$ to $J M J$ **even when $J$ is excluded**. Only primes $p \equiv 3 \pmod 4$ (and prime powers with $-1$ a non-square) hear the mirror when the odd histories are left out.
