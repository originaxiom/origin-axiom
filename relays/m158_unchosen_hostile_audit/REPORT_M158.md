# M158 Hostile Audit — What Stands If Nothing Is Chosen? (`P-935`)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M158` (`origin/main` @ `9aebf9ae4`, `P-935`, hostile audit of `sm2`'s `relays/what_stands_unchosen_2026-12-26/RESULT.md` and `unchosen.py` on `cld/determined-meitner-tnwuj1` @ `c64c3e1df`)
- **Blind / Embargo Discipline:**
  - Pre-registration [`EXPECT_M158.md`](./EXPECT_M158.md) committed strictly unread at **`48ff0fe47`** (`SHA-256 4c3ef5720c533cf8e0ff3a92b61e70e1ce8707cd8ffeb19d9a1a68c09adf3d01`) before fetching `c64c3e1df` or reading `RESULT.md` / `unchosen.py`.
  - `main`'s sealed proof (`SHA-256 b4bcf4166fc100b0d4ce9e4390f16a34b05901479f60a176fa279ba990e23187`) remains **STRICTLY UNREAD**.
  - Standalone verifier [`m158_audit.py`](./m158_audit.py) and raw transcript [`m158_audit_run.txt`](./m158_audit_run.txt) — zero imports from `main` or `sm2`. Strictly **`0 of 19`**.

---

## 1. Is It So for Every Closed Odd History, at Any Length and Any Trace? (Proof + Exact Exceptions)

**Verdict: PROVED universally for every closed odd history with non-zero trace $t \neq 0$ (using $|t|$) and commutator-inverting basepoint $f(\ell) = \ell^{-1}$ — WITH THREE EXACT EXCEPTIONS / BOUNDARIES THAT `sm2`'S POSITIVE-$L$ SCRIPT MISSED.**

### 1.1 Four-Line Universal Proof (for all $f \in \langle L^{\pm 1}, P \rangle$ with odd $\#P$ and $t \neq 0$)
Let $F_2 = \langle x_1, x_2 \rangle$, $\ell = [x_1, x_2] = x_1 x_2 x_1^{-1} x_2^{-1}$, and $f \in \mathrm{Aut}(F_2)$ be any odd word in $L^{\pm 1}: (x_1, x_2) \mapsto (x_1, x_2 x_1^{\pm 1})$ and $P: (x_1, x_2) \mapsto (x_2, x_1)$. Then $L^{\pm 1}(\ell) = \ell$ and $P(\ell) = \ell^{-1}$, so **$f(\ell) = \ell^{-1}$** literally in $F_2$, and the abelianization $H \in GL_2(\mathbb{Z})$ has $\det(H) = -1$ and trace $t = \operatorname{tr}(H)$.

1. **Label count:** Fixed characters $c = (p, q) \in U(1)^2$ satisfy $H (\alpha, \beta)^T \equiv (\alpha, \beta)^T \pmod{\mathbb{Z}^2}$. Since $\det(H - I_2) = \det(H) - \operatorname{tr}(H) + 1 = -1 - t + 1 = -t$, for **$t \neq 0$** there are **exactly $|t|$** fixed labels.
2. **Trivial label $c = (1, 1)$:** Here $T = J_{(1,1)}(f) = H$ and $\det(H^2 - I_2) = \det(H - I_2)\det(H + I_2) = (-t)(t) = -t^2 \neq 0$, so $\ker(H^2 - I_2) = \{0\}$: **1** constant (degree `0`, $T = +1$) and **`0`** steps (degree `1`).
3. **Every non-trivial fixed label $c = (p, q) \neq (1, 1)$:** Let $T = J_c(f)$ be the $2\times 2$ Fox Jacobian.
   - **Right eigenvector ($+1$):** By the fundamental Fox identity $\sum_j \frac{\partial f(x_i)}{\partial x_j}(x_j - 1) = f(x_i) - 1$, evaluating at $c$ (with $c \circ f = c$) gives $T b = +b$ for the non-zero coboundary vector $b = (p - 1, q - 1)^T \neq 0$.
   - **Left eigenvector ($-1$):** Evaluating the Fox chain rule on $f(\ell) = \ell^{-1}$ (with $c(\ell) = 1$) gives $v_\ell^T T = \nabla_c(f(\ell))^T = \nabla_c(\ell^{-1})^T = -v_\ell^T$ for $v_\ell = \nabla_c(\ell) = (1 - q, p - 1)^T \neq 0$ (orthogonal to $b$: $v_\ell^T b = 0$).
4. **Conclusion:** Since $T$ is a $2\times 2$ matrix with distinct eigenvalues $\{+1, -1\}$, **$\det(T) = -1$ and $T^2 = I_2$ identically** (so $K = T^2 - I_2 \equiv 0$ ALWAYS!). Thus $\ker(K) = \mathbb{C}^2$ modulo the 1-dim coboundary line $\mathbb{C} b = E_{+1}(T)$ leaves **exactly `1` standing step** ($H^1 = \mathbb{C}^2 / \mathbb{C} b \cong E_{-1}(T)$), on which **$T$ always acts as $-1$**. *(Independently verified across `84` odd histories with traces `-4..72` in `m158_audit.py` Test 1: $\max\|Tb - b\| = 6.79\times 10^{-14}$, $\max\|v_\ell^T T + v_\ell\| = 4.09\times 10^{-13}$, $\max\|T^2 - I_2\| = 2.63\times 10^{-12}$.)*

### 1.2 Three Exact Exceptions / Boundaries Missed by `sm2`
1. **Exception 1 — Trace $t = 0$ odd histories (infinite labels AND degree-1 dimension `2` at $c = (1, 1)$!):**
   `sm2`'s `unchosen.py` only tested positive powers $k \ge 1$ of $L$ (forcing $t \ge 1$). Allowing $k = 0$ (`P` itself!) or inverses $L^{-1}$ ("what is done may be undone", GENESIS) produces infinitely many trace-zero odd words — e.g. `P`, `L^k P L^-k`, and the entire 3-swap family `L^k P L^-1 P L P` (all verified in Test 1!). On every $t = 0$ odd history, $\det(H - I_2) = 0$: there is a **continuous $U(1)$ circle of infinitely many fixed labels**, AND at $c = (1, 1)$, $H^2 = I_2$ gives **`2` standing degree-1 steps** (`(1, 2)` instead of `(1, 0)`!).
2. **Exception 2 — Negative trace $t < 0$ (requires $|t|$, not $t$):**
   With $L^{-1}$ allowed (e.g. `L^-1 P` with $t = -1$, `L^-3 P` with $t = -3$), the label count is $|\det(H - I_2)| = |t|$ (and `unchosen.py`'s `labels(f, t)` fails for $t \le 0$).
3. **Exception 3 — Basepoint / inner-automorphism dependence ($f(\ell) = \ell^{-1}$ vs. $w \ell^{-1} w^{-1}$):**
   If one replaces right-add $L(x_2) = x_2 x_1$ with left-add $L_{\text{left}}(x_2) = x_1 x_2 = \mathrm{Inn}(x_1) \circ L$ (the exact same outer automorphism in $\mathrm{Out}(F_2)$!), then $f(\ell) = w \ell^{-1} w^{-1}$ shifts the left eigenvalue from $-1$ to $-c(w)$. Verified in Test 1 on `L_left L^2 P` (same $\mathrm{Out}(F_2)$ class as `L^3 P`, $t = 3$): at $c = (\omega, \omega)$, $\det(T) = -\omega \neq -1$, $\operatorname{rank}(T^2 - I_2) = 1$, leaving **`0` standing steps**! Thus fixing the basepoint on the commutator $\ell$ so $f(\ell) = \ell^{-1}$ on the nose is load-bearing.

---

## 2. Is It New Beside `B2067`, or the Same Said Again?

**Verdict: The same underlying theorem in pure group cohomology — stripped of the 3-manifold, metric, spinor, and `SU(2)` state.**

- **What is the same as `B2067` (and `B2071`, `B2087`, `A2-TICK`):**
  - The count $|t| = |\det(H - I_2)|$ of fixed record-characters is literally `B2067` §1.
  - One standing wave per fixed character (`1` trivial constant with $T = +1$, and `|t| - 1` non-trivial twisted degree-1 modes with $T = -1$) is literally the group-cohomology shadow $H^0(\pi_1(N_{\text{or}}); \mathbb{C}_c) \oplus H^1(\pi_1(N_{\text{or}}); \mathbb{C}_c)$ of `B2067` §6.8, `B2071` Theorem 1–2, and `B2087` §2 (`1` constant 0-form for $c = 1$, `1` twisted 1-form / dual 2-form flux for each $c \neq 1$).
- **What is genuinely cleaner/new beside `B2067`:**
  - `sm2` drops the 3-manifold, metric, spinor, and undisturbed `SU(2)` state completely, showing that the `1 + (|t| - 1)` count and exact $T$-eigenvalue split (`+1` on trivial, `-1` on non-trivial) already follow from pure Fox calculus of $F_2 \rtimes_f \mathbb{Z}_2$ alone.
  - Because `B2067`'s flat `SU(2)` state absorbed the three signs on `F^3` (`t = 4`), `B2067` saw only `1` surviving version on three ticks; without that state, `sm2` exposes all `4 = 1 + 3` labels.

---

## 3. On Three Ticks, Are the Three the Same as `B2085`'s and `B2080`'s? What Becomes of the Likeness on Other Histories?

### 3.1 On Three Ticks (`F^3` = `Pbca`, $t = 4$): **Canonically Isomorphic as Spaces, Yet Different in Bundle & $T$-Sign**
- On flat `F^3` (`Pbca`), the holonomy of the tangent bundle $TF^3$ is the abelian Klein four-group $V_4 = \{1, R_1, R_2, R_3\}$, so $TF^3$ splits completely into the exact three non-trivial 1D sign characters $\chi_1 = (-1, 1)$, $\chi_2 = (1, -1)$, $\chi_3 = (-1, -1)$ found by `sm2` (Test 3):
  $$TF^3 \cong L_{\chi_1} \oplus L_{\chi_2} \oplus L_{\chi_3} \implies H^1(F^3; TF^3) \cong H^1(F^3; L_{\chi_1}) \oplus H^1(F^3; L_{\chi_2}) \oplus H^1(F^3; L_{\chi_3}).$$
- In that precise sense, `sm2`'s three (`dx_i` in $H^1(F^3; L_{\chi_i})$) and `B2080`/`B2085`'s three (`dx_i \otimes \partial_i` in $H^1(F^3; TF^3)$) correspond 1-to-1 to the same three edges — **yet even on `F^3` they differ structurally:**
  1. `B2080`/`B2085`'s three sit inside **one untwisted bundle** ($H^1(F^3; TF^3)$) and have $T$-eigenvalue **$+1$** (since $T$ flips both $dx_i$ and $\partial_i$).
  2. `sm2`'s three sit in **three separate twisted character sectors** ($\chi_1, \chi_2, \chi_3$, different monodromies around $a, b$, not addable in one sector without summing backgrounds) and have $T$-eigenvalue **$-1$**, accompanied by a 4th trivial constant ($T = +1$).

### 3.2 On Every Other History: **The Likeness Breaks Completely**
1. **Counts diverge immediately (Test 3):** `B2080`/`B2085` always gives **`3`** (the 3 directions of space) on every closed odd history with no axis, whereas `sm2` gives **`|t| - 1`** non-trivial steps (`0` on `LP`, `1` on `L^2 P`, `2` on `L^3 P`, `3` only at $t = 4$, `4` on `L^5 P`, `23` on `L F L F^4`, `29` on `L^2 F^2 L F^3`, unbounded!).
2. **Holonomy stops splitting:** On every curved hyperbolic closed odd history $N$, the Levi-Civita holonomy of $TN$ is irreducible $SO(3)$, not abelian $V_4$, so $TN$ does **not** decompose into 1D flat line bundles $L_\chi$.
3. **Flat cocycles vs. non-flat metric harmonics:** `sm2`'s steps are flat group 1-cocycles $H^1(\pi_1; \mathbb{C}_\chi)$, whereas `B2080`/`B2085`'s 3 waves on curved $N$ are metric harmonic solutions (`1` conformal size + `2` non-flat bendings) on a Mostow-rigid manifold whose flat tangent deformations vanish.

---

## 4. What Is Assumed After All? (Word-by-Word Audit)

Every one of the five phrases smuggles in concrete, refusable mathematical choices:

1. **`label`** (*"a phase on each record that the history leaves as it is"*):
   - **(i) 1D abelian $U(1)$ characters** (refusing non-abelian $SU(2)/SU(5)$ reps, higher-dim reps, or $\mathbb{F}_p$).
   - **(ii) Record-only, $f$-fixed** ($c \circ f = c$ rather than $c \circ f^2 = c$: Test 2 shows $f^2$-fixed characters number **$t^2$** — `16` on `F^3`, `9` on `L^3 P` — not $|t|$!).
   - **(iii) Summing all fixed labels together** into one count (`B2067` §6.1: normally each character is a separate twisted background).
   - **(iv) Positive-add words only** in `unchosen.py` ($k \ge 1$, silently excluding $t = 0$ and $t < 0$).
2. **`stand`** (*invariance under $f^2$ over $\mathbb{C}$*):
   - **(i) Invariance under $f^2$ ($J_c(f^2) = I_2$), NOT under $f$ ($J_c(f) = I_2$):** Under $f$-invariance alone, **`0`** non-trivial steps stand (since $T = -1$ on $H^1$)!
   - **(ii) Linear $\mathbb{C}$-valued module $\mathbb{C}_c$** (ignoring integer torsion in $H_1(\Gamma; \mathbb{Z})$).
3. **`step`** (*1-cocycles $Z^1(F_2; \mathbb{C}_c)$*):
   - **(i) Cohomological degrees `0` and `1` only** (ignoring degrees `2` and `3`, where Poincaré duality on $N_{\text{or}}$ gives another $|t|$ modes).
   - **(ii) Commutator-inverting presentation $f(\ell) = \ell^{-1}$ on the nose** (Exception 3: shifting the basepoint by $\mathrm{Inn}(x_1)$ kills $H^1$ to `0`!).
4. **`up to a trivial one`** (*quotienting $Z^1 / B^1$*):
   - **Passing from 1-cocycles to group cohomology $H^1 = Z^1 / B^1$** (gauge equivalence $u(g) \sim u(g) + (c(g)-1)\lambda$). Without this quotient, every non-trivial label has **`2`** standing steps (`T = +1` and `T = -1`), not `1`!
5. **`the turn done twice is nothing`** (*$T^2 = 1$*):
   - **Closure along $T^2$** (passing from the open group $F_2 \rtimes \mathbb{Z}$, where $K = 0$ is never imposed, to a closed group — and closing along $T^2$ rather than $\ell = 1$).
   - *Subtlety verified in Test 2:* Setting exponent $n = 1$ ($T^2 = 1$, no axis) vs. any finite axis $(T^2)^n = 1$ ($n = 2, 3, 4, 5$) makes **zero difference** to `sm2`'s count for any $t \neq 0$ (since $T^2 = I_2$ already on $c \neq 1$, and $H$ has real eigenvalues $|\lambda_\pm| \neq 1$ at $c = 1$)!

---

## 5. In One Sentence: What Does It Show, and What Does It Not?

It proves by pure Fox calculus (without a manifold, metric, or spinor) that for every commutator-inverting closed odd history of non-zero trace $t$, the group cohomology $H^0 \oplus H^1$ of its two-sided closure has exactly $|t|$ one-dimensional fixed-character sectors—one trivial constant ($T = +1$) and $|t| - 1$ twisted 1-cocycles ($T = -1$), giving $1 + 3$ on flat three ticks—and it does **not** hold at $t = 0$ or under arbitrary basepoints, select $t = 4$, stay three off three ticks, explain why distinct twisted sectors would coexist in one world, or yield chirality, gauge charges, or masses.

0 of 19.
