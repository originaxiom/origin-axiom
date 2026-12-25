# Card M117 — Hostile Audit of the SM Seat's Rank-2 Commutator Lemma (`WHAT_HAS_TO_STAND.md`, P-904, P-922, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M117` (hostile mathematical audit of `origin/sm/banking:relays/sm_thoughts_2026-12-24/WHAT_HAS_TO_STAND.md`; strictly data-free, `0 of 19`)
- **Pre-registered expectations commit:** `641dd0a1d` ([`EXPECTATIONS.md`](EXPECTATIONS.md), unmodified)
- **Verification script & outputs:** [`m117_rank2_commutator_hostile_audit.py`](m117_rank2_commutator_hostile_audit.py), [`m117_rank2_commutator_hostile_audit_run.json`](m117_rank2_commutator_hostile_audit_run.json), [`m117_sharp_bound_with_and_without_axis.plate-data.json`](m117_sharp_bound_with_and_without_axis.plate-data.json), [`m117_char_p_stall_vs_counterexamples.plate-data.json`](m117_char_p_stall_vs_counterexamples.plate-data.json) (both `plate-data/1` JSONs validated cleanly against `origin/main:scripts/figures/plate.py` with `problems=[]`).

---

## Executive Summary (Direct Answers to Questions 1–4)

1. **Question 1 (Is the proof whole? The "$c = 0$" step, other characteristics, and $T$-words):**
   - **Over characteristic `0` ($\mathbb{Q}, \mathbb{R}, \mathbb{C}$):** **YES — the Lemma proof IS mathematically whole**, with two minor gaps to tighten cleanly:
     1. *The "$c = 0$" step:* If $v$ has $r$ copies of $a$ and $s$ copies of $b$, then $w$ has **$r + 1$** copies of $a$ and **$s + 1$** copies of $b$. Moving one $b$ across all $a$'s from $w_0 = a^{r+1} b^{s+1}$ to $w_1 = b a^{r+1} b^s$ takes **$r + 1 \ge 1$** swaps (the number of $a$'s in **$w$**, NOT in $v$, which would be $0$ when $v = b^s$!). Since every $ab \to ba$ swap changes $\operatorname{tr}(w) - \operatorname{tr}(w\text{ back})$ by $\operatorname{tr}(D(qp)) = 2 c_{r, s}$, we get **$2(r + 1) c_{r, s} = 0$** (and symmetrically **$2(s + 1) c_{r, s} = 0$**), forcing $c_{r, s} = 0$ in characteristic `0`! *(Note: in the SM seat's wording, "as many changes as there are $a$'s" is right if read as the $a$'s in $w$ — worth stating explicitly as $r + 1 \ge 1$ so the $r = 0$ case $v = b^s$ is visibly covered.)*
     2. *$T$-words gap in the Theorem:* The SM seat's Theorem checks only traces of words in $(a, b)$ ($\pi_1(\widetilde{X}_1)$), omitting words containing $T$ ($\pi_1(X_1)$). Using the exact hyperelliptic involution $h(A) = A^{-1}, h(B) = B^{-1}, h(T) = u_H^{-1} T$, we verified directly at $n = 2$ ($H = 0$) and $n = 3$ ($H = 1$) with $\operatorname{rank}(ab - ba) = 2$ that $\bar\rho \circ h$ ALSO matches $\rho$ on all $T$-words ($\max |\operatorname{tr}(Tw) - \operatorname{tr}(T_{\text{mir}} w_{\text{mir}})| < 10^{-6}$, and forced identically by Schur's lemma whenever $\operatorname{tr}(T) \neq 0$).
   - **Over positive characteristic $p > 0$ — THE PROOF *BREAKS* AT THE "$c = 0$" STEP (AND AT $D = D'$ IN CHAR `2`):**
     - **Characteristic `2`:** $D = D' \iff 2D = \operatorname{tr}(D) I_2$ reduces to $\operatorname{tr}(D) = 0$ (any traceless $2 \times 2$ matrix satisfies $D = D'$, NOT just scalar $c I_2$!), AND $2(r + 1) c = 0$ is identically $0 = 0$. The proof fails immediately at length `1`.
     - **Odd prime characteristic $p \ge 3$:** $2(r + 1) c_{r, s} = 0$ becomes vacuous whenever $p \mid (r + 1)$. Even pairing it with the symmetric $b$-shift $2(s + 1) c_{r, s} = 0$ fails whenever **$p \mid (r + 1)$ AND $p \mid (s + 1)$** — first at **$p = 3, r = s = 2$** ($v = a^2 b^2$, length `4`, $w = a^3 b^3$, length `6`), stalling the induction dead at length $2p - 2$!
   - **Yet the Lemma itself shows ZERO counterexamples in char $p > 0$** (verified across general & Jordan-block rank-2 pairs over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$ in sizes $n = 3, 4, 5$, `0` failures to EITHER $m(v\text{ back}) = -m(v)'$ OR $\operatorname{tr}(w) = \operatorname{tr}(w\text{ back})$!). Moreover, we give a **3-line characteristic-free proof** on the generic distinct-eigenvalue locus over ANY field $\bar F$ (including char `2` and `3`): writing $a = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, $\operatorname{diag}(X Y^T) = 0$ forces $Y^T_{:, i} = c_i J X_{i, :}^T$, so $b_{ij} = c_j \frac{\det(X_i, X_j)}{\lambda_i - \lambda_j}$ and **$S = \operatorname{diag}(c_1, \dots, c_n)$** satisfies **$S a = a^T S$ and $S b = b^T S$** with ZERO divisions by `2` or `p`!

2. **Question 2 (Is the lemma known in the literature?):**
   - **Close published relatives (exact citations), while the clean trace-reversal statement for general-$n$ rank-$\le 2$ commutators appears NOT to be a named standalone theorem in the standard literature:**
     - **Rank $\le 1$ (all $n$):** T. J. Laffey, *"Simultaneous triangularization of matrices — low rank cases and the nonderogatory case"*, *Linear and Multilinear Algebra* **6** (1978), 269–305; and R. M. Guralnick, *"A note on pairs of matrices with rank one commutator"*, *Linear and Multilinear Algebra* **8** (1979), 97–99 — proves $\operatorname{rank}(ab - ba) \le 1 \implies (a, b)$ simultaneously triangularizable (hence every word trace is invariant under *all* permutations of letters, not just reversal).
     - **Rank $2$ (all $n$, triangularization):** T. J. Laffey, *"Simultaneous triangularization of a pair of matrices whose commutator has rank two"*, *Linear Algebra Appl.* **29** (1980), 195–203 — shows $\operatorname{rank}(ab - ba) = 2$ does **not** force simultaneous triangularization in general, and characterizes when it does via nilpotency of $a^i b^j [a, b]^k$.
     - **Size $n = 3$ ($\operatorname{rank} \le 2 \iff \det[a, b] = 0$):** K. S. Sibirskii (1968), C. Procesi (*Adv. Math.* **19**, 1976), Y. Teranishi (*Nagoya Math. J.* **104**, 1986), H. Aslaksen, V. Drensky & L. Sadikova (*J. Algebra* **298**, 2006, `arXiv:math/0405389`), and V. Drensky (`arXiv:math/0601132`) — proves that for $3 \times 3$ matrices, $\operatorname{tr}(a^2 b a b^2) - \operatorname{tr}(b^2 a b a^2) = -\det(ab - ba)$ generates the sole anti-symmetric (word-reversal-sensitive) trace invariant.
     - **Equivalent structural theorem (all $n$, generic/irreducible):** By Procesi (1976), $\operatorname{tr}(w(a, b)) = \operatorname{tr}(w^{\text{rev}}(a, b))$ for all words $w$ on a semisimple pair is equivalent to **$(a, b)$ being simultaneously similar to $(a^T, b^T)$** (generalizing Taussky–Zassenhaus 1959 from one matrix to a pair). Our 3-line diagonal-$S$ proof shows every generic rank-2 commutator pair is in fact **simultaneously similar to a pair of complex symmetric matrices** ($S a = a^T S, S b = b^T S$ with symmetric $S$)! We found **no** prior published paper stating the SM seat's exact general-$n$ rank-$\le 2$ trace-reversal lemma or its slick $2 \times 2$ adjugate induction proof as a standalone result.

3. **Question 3 (Sharpness of $n \ge |H| + 4$ for every $|H|$, and what is lost with an axis $m \ge 2$):**
   - **Sharpness without an axis ($m = 1$, $T^2 = 1$):** **YES — sharp for EVERY $|H| \ge 0$!**
     - Verified explicitly on `L P L^2 P L^3 P`: we found **irreducible** telling unitary representations at **$(n, |H|) = (4, 0)$** (`diff = 1.6741`), **$(5, 1)$** (`diff = 0.1880`), and **$(6, 2)$** (`diff = 0.1044`), plus a sharp $(7, 3)$ realization (`diff = 0.1049`, `comm_dim = 2`).
     - Moreover, for **EVERY $|H| \ge 1$**, the direct sum $\rho_5 \oplus \mathbf{1}^{\oplus(|H|-1)}$ has dimension $n = |H| + 4$, net hand $|H|$, tells $w$ from $w\text{ back}$ (`diff = 0.1880`), AND satisfies the SM seat's own condition *"each piece of $W$ has a hand"* (every summand has the exact same nonzero hand `+1`!).
   - **With an axis of order $m \ge 2$ ($T^{2m} = 1$, $U = T^2 \neq 1$) — NOTHING IS LOST FOR FORMS (`B2071`)!**
     - **Exact 6-line proof:** Because $T l T^{-1} = l^{-1}$, we have **$U l U^{-1} = T^2 l T^{-2} = (l^{-1})^{-1} = l$**, so **$U = T^2$ ALWAYS commutes with $l = [a, b]$**! Hence $W = W_{U=1} \oplus W_{U \neq 1}$ is invariant under BOTH $T$ and $l$. By Mayer–Vietoris on $X_m(H) = M_H \cup_{K_{\text{bdry}}} V_m$, the forms index receives contributions **only** from $W_{U=1}$:
       $$H(W) = \operatorname{tr}(P_g) + \operatorname{tr}(P_{g'}) - \operatorname{tr}(P_U) = d_U - p - p',$$
       where $T|_{W_{U=1}}$ and $(Tl)|_{W_{U=1}}$ are STILL involutions! Therefore $\dim \ker(l - 1) \ge \dim \ker((l - 1)|_{W_{U=1}}) \ge |H(W)| \implies \operatorname{rank}(l - 1) \le n - |H(W)|$. Finally, because $T l T^{-1} = l^{-1}$ and $\det(l) = 1$ STILL hold with an axis, the eigenvalues of $l$ away from $+1$ come in $\{\mu, \mu^{-1}\}$ pairs plus an **even** number of $(-1)$'s, so **$\operatorname{rank}(l - 1)$ is STILL ALWAYS EVEN**! Beating $\operatorname{rank}(l - 1) \le 2$ therefore STILL requires $\operatorname{rank}(l - 1) \ge 4$, proving:
       $$\mathbf{n \;\ge\; |H(W)| + 4 \qquad \text{holds UNCHANGED for every axis order } m \ge 1!!}$$
     - *What DOES change with an axis $m \ge 2$:* (i) odd values $n - |H| = 1, 3, 5, \dots$ become allowed as flat bundles (unlike $m = 1$, where $n - |H|$ must be even — though $n - |H| = 1, 3$ still have $\operatorname{rank}(l - 1) \le 2$ by evenness!); (ii) sharp telling states with nontrivial $U = T^2 \neq I$ exist at $n = |H| + 4$ (verified at $m = 2, n = 5, H = \pm 1$ with `diff = 0.6894, 0.4699`); and (iii) **only** if one leaves forms for **spinors** (`M111`/`B2076`, where non-real $T$-eigenvalues contribute $\pm 1/4$ per special point) can an axis beat $|H| + 4$!

4. **Question 4 (Is there a least-size telling state that stands without an anomaly on this line, or is that shut?):**
   The answer depends sharply on **which** role the least-size state $W$ plays — and in **two of the three** roles it is **COMPLETELY SHUT**, while in the third it is **OPEN in $D = 4$** and **pushed from `5` to `7` in $D = 6$ (`B2078`)**:
   - **Role A ($W$ IS the `5`-place $\mathrm{SU}(5)$ space of this line, matter = $\Lambda^{\text{even}}(W)$, unbroken group $G_{\text{unb}} = Z_{\mathrm{SU}(5)}(a, b, T)$ in $D = 4$, `B2071`/`B2075`): SHUT!**
     - Any block decomposition of `5` with max block $\le 3$ (`3+2`, `3+1+1`, `2+2+1`, ...) **cannot tell** (every block has size $\le 3$, and $n \le 3$ never tells).
     - Irreducible `5` ($\rho_5$) breaks ALL of $\mathrm{SU}(5)$ to discrete $\mathbb{Z}_5$ (`0` continuous gauge forces left!).
     - Split `4 + 1` ($W = \rho_4 \oplus \mathbf{1}$) leaves $G_{\text{unb}} = \mathrm{U}(1)$ (charges $+1$ on $\rho_4$, $-4$ on $\mathbf{1}$), and for **every** telling $(p, p')$ on $\rho_4$, $\Lambda^{\text{even}}(W)$ has a **nonzero 4D cubic $\mathrm{U}(1)^3$ anomaly**: `Tr(Q^3) = +48` at $(2, 2)$, `-64` (plus `Tr(Q) = -4`) at $(1, 3)$ (while $(0, 4)$ has $l = -I_4 \implies ab = -ba$, which cannot tell!).
   - **Role B ($W$ ITSELF is the 4D chiral gauge representation of a continuous compact Lie group $G \subset \mathrm{U}(n)$): COMPLETELY SHUT at $n = 5$ (and for EVERY $n \le 14$)!**
     - Every self-conjugate unitary representation ($W \cong \bar W$) satisfies $\operatorname{tr}_W(w) = \operatorname{tr}_W(w\text{ back})$ identically (cannot tell!).
     - Every continuous compact Lie group without an $\mathrm{SU}(k)$ ($k \ge 3$), $\mathrm{Spin}(4m+2)$ ($m \ge 2$, min dim `16`), or $E_6$ (min dim `27`) factor has only 1D or real/pseudoreal irreps, so $\operatorname{tr}(w) = \operatorname{tr}(w\text{ back})$ holds identically on every irrep.
     - The **exact universal minimum dimension** of any non-self-conjugate 4D anomaly-free representation of ANY compact Lie group is **`15`** (achieved by $\mathrm{SU}(5)$ $\mathbf{10} \oplus \mathbf{\bar 5}$, one SM generation, and $\mathrm{SU}(3) \times \mathrm{U}(1)$ $\mathbf{3}_{-6} \oplus \mathbf{3}_{-6} \oplus \mathbf{\bar 3}_3 \oplus \mathbf{\bar 3}_9 \oplus \mathbf{1}_3 \oplus \mathbf{1}_9 \oplus \mathbf{1}_{-12}$; for $\mathrm{SU}(3) \times \mathrm{U}(1)$ with $\le 2$ singlets, $a+b+c+d=0$ and $a^3+b^3+c^3+d^3=0$ force pairwise self-conjugacy!).
   - **Role C ($W$ is a *gauge-neutral flavor flat bundle* of least size $n = |H| + 4$ tensored onto the anomaly-free $\mathrm{SU}(5)$ matter $\Lambda^{\text{even}}(\mathbb{C}^5)$):**
     - **In $D = 4$ (`B2075`): OPEN!** Every copy of $\Lambda^{\text{even}}(\mathbb{C}^5)$ is already anomaly-free under $\mathrm{SU}(5)$ and $G_{S_h}$ (with `4` weak doublets = even $\implies$ no Witten $\mathrm{SU}(2)$ anomaly), and $W$ is not gauged — so $n = 5$ ($|H| = 1$ copy) and $n = 7$ ($|H| = 3$ copies) both stand without anomaly! *(Wait: as the SM seat noted, this adds an extra ungauged `5`- or `7`-place flavor bundle alongside $\mathrm{SU}(5)$ rather than getting it from the `5` of $\mathrm{SU}(5)$!)*
     - **In $D = 6$ with one field of forms (`B2078`): SHUT at $n = 5$ ($|H| = 1$) and $n = 6$ ($|H| = 2$)!** By `B2078` Theorem 2, the copy count $|H|$ must be a **multiple of `3`**, so the least anomaly-free size in $D = 6$ is **$|H| = 3$, $n = 7$ places**!

---

## 1. Question 1 — Detailed Hostile Audit of the Proof & Positive Characteristics

### A. Line-by-Line Audit Over Characteristic `0`

Let $a, b \in M_n(F)$ satisfy $\operatorname{rank}(ab - ba) \le 2$, factored as $ab - ba = X Y^T$ with $X, Y \in M_{n \times 2}(F)$. Set $m(v) := Y^T v X \in M_2(F)$ and $M' := \operatorname{tr}(M) I_2 - M = J M^T J^{-1}$ ($J = \binom{0\;1}{-1\;0}$).
1. **Swap identity:** $m(p\,ab\,q) - m(p\,ba\,q) = Y^T p X Y^T q X = m(p) m(q)$, and $(MN)' = N' M'$ holds over every commutative ring.
2. **Base case ($v = 1$):** $m(1) = -m(1)' \iff \operatorname{tr}(m(1)) I_2 = 0$, true since $\operatorname{tr}(m(1)) = \operatorname{tr}(X Y^T) = \operatorname{tr}(ab - ba) = 0$.
3. **Induction step on $D(v) := m(v\text{ back}) + m(v)'$:** If $m(u\text{ back}) = -m(u)'$ holds for all strictly shorter words $u$, then for $v = p\,ab\,q$ and $v' = p\,ba\,q$ (both $p, q$ have length $\le \operatorname{len}(v) - 2$):
   $$D(v) - D(v') = -m(q\text{ back}) m(p\text{ back}) + (m(p) m(q))' = -(-m(q)')(-m(p)') + m(q)' m(p)' = 0.$$
   Hence $D(v) = D_{r, s}$ depends only on the counts $(r, s)$ of $(a, b)$ in $v$, so $D(v) = D(v\text{ back}) = D(v)' \iff 2 D_{r, s} = \operatorname{tr}(D_{r, s}) I_2$. Over $\operatorname{char}(F) \neq 2$, this forces $D_{r, s} = c_{r, s} I_2$.
4. **The "$c = 0$" step:** Take a word $w$ with **$r + 1$** copies of $a$ and **$s + 1$** copies of $b$. Changing $p\,ab\,q \to p\,ba\,q$ in $w$ changes $\operatorname{tr}(w) - \operatorname{tr}(w\text{ back})$ by:
   $$\operatorname{tr}(m(qp)) + \operatorname{tr}(m((qp)\text{ back})) = \operatorname{tr}(m(qp)' + m((qp)\text{ back})) = \operatorname{tr}(D_{r, s}) = 2 c_{r, s}.$$
   Both $w_0 = a^{r+1} b^{s+1}$ and its cyclic shift $w_1 = b a^{r+1} b^s$ satisfy $\operatorname{tr}(w_i) - \operatorname{tr}(w_i\text{ back}) = 0$, and $w_0 \to w_1$ requires **$r + 1 \ge 1$** swaps (the number of $a$'s in **$w$**, NOT in $v$!). Therefore:
   $$2(r + 1) c_{r, s} = 0 \qquad \text{(and symmetrically, shifting an } a \text{ gives } 2(s + 1) c_{r, s} = 0\text{)}.$$
   Over $\operatorname{char}(F) = 0$, $2(r + 1) \ge 2 \neq 0$, so $c_{r, s} = 0$ cleanly for EVERY $(r, s) \ge (0, 0)$ (including $r = 0$, where $r + 1 = 1$).
5. **Hidden $T$-word check in the Theorem:** On $\pi_1(X_1(H)) = \langle A, B, T \mid T A T^{-1} = H(A), T B T^{-1} = H(B), T^2 = 1 \rangle$, the mirror $\bar\rho \circ h$ acts by $\rho_{\text{mir}}(A) = A^T$, $\rho_{\text{mir}}(B) = B^T$, $\rho_{\text{mir}}(T) = \overline{\rho(u_H^{-1}) T}$ where $H(h(X)) = u_H h(H(X)) u_H^{-1}$ in $F_2$. Direct numerical check on `L P L^2 P L^3 P` (`len(u_H) = 20`) confirms $\max |\operatorname{tr}(Tw) - \operatorname{tr}(T_{\text{mir}} w_{\text{mir}})| = 8.19 \times 10^{-8}$ at $n = 2$ ($H = 0$) and $4.03 \times 10^{-7}$ at $n = 3$ ($H = 1$) (at optimizer floor), closing this potential gap.

### B. Where the Proof Breaks in Positive Characteristic $p > 0$ — and Our 3-Line Characteristic-Free Generic Proof

| Characteristic | What breaks in the SM seat's proof | First stall length $\operatorname{len}(v)$ | Finite-field counterexamples found (`F_2, F_3, F_5`, $n=3,4,5$) |
|---|---|---|---|
| **$\operatorname{char} = 0$** | Nothing (whole!) | None | `0` |
| **$\operatorname{char} = 2$** | (i) $D = D'$ ONLY forces $\operatorname{tr}(D) = 0$, NOT $D = c I_2$; (ii) $2(r+1) c = 0$ is identically $0 = 0$. | **`1`** ($v = a$ or $b$) | **`0`** (`44` centralizer-solved + `3,827` random rank-2 pairs) |
| **Odd prime $p \ge 3$** | $2(r+1) c_{r,s} = 0$ fails when $p \mid (r+1)$; even with the $b$-shift $2(s+1) c_{r,s} = 0$, BOTH fail when $p \mid (r+1)$ and $p \mid (s+1)$. | **`2p - 2`** ($r = s = p - 1$; first `len = 4` at $p = 3$, $v = a^2 b^2$) | **`0`** (`66` centralizer-solved + `8,694` random rank-2 pairs) |

**3-Line Characteristic-Free Proof on the Generic Locus (ANY Field $\bar F$, Including $\operatorname{char} 2$ and $\operatorname{char} p$):**
Suppose $a = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ has distinct eigenvalues over $\bar F$ and $ab - ba = X Y^T$ ($X, Y \in M_{n \times 2}(\bar F)$). Since $\operatorname{diag}(ab - ba) = 0$, for every $i = 1, \dots, n$ we have $X_{i, 1} Y^T_{1, i} + X_{i, 2} Y^T_{2, i} = 0$, hence $Y^T_{:, i} = c_i (X_{i, 2}, -X_{i, 1})^T$ for scalars $c_i \in \bar F$ (generically nonzero). Then for all $i \neq j$:
$$b_{ij} = \frac{(X Y^T)_{ij}}{\lambda_i - \lambda_j} = c_j \frac{X_{i, 1} X_{j, 2} - X_{i, 2} X_{j, 1}}{\lambda_i - \lambda_j}.$$
Because BOTH the numerator $X_{i, 1} X_{j, 2} - X_{i, 2} X_{j, 1}$ and the denominator $\lambda_i - \lambda_j$ are **skew-symmetric** in $(i, j)$, their ratio is **symmetric** in $(i, j)$! Therefore the diagonal matrix $S := \operatorname{diag}(c_1, \dots, c_n)$ satisfies **$S a = a^T S$ and $S b = b^T S$** identically — with **no division by `2` or `p`** — immediately implying $m(v\text{ back}) = -m(v)'$ and $\operatorname{tr}(w(a, b)) = \operatorname{tr}(w(a, b)\text{ back})$ over every characteristic on the Zariski closure of the distinct-eigenvalue locus! *(Verified `40 / 40` across $n = 3, 4, 5, 6$ in code.)*

---

## 2. Question 2 — Literature Status

Targeted searches across matrix theory and invariant theory show that the **closest published theorems** are:
1. **Rank $\le 1$ (all $n$):** T. J. Laffey, *"Simultaneous triangularization of matrices — low rank cases and the nonderogatory case"*, *Linear and Multilinear Algebra* **6** (1978), 269–305; R. M. Guralnick, *"A note on pairs of matrices with rank one commutator"*, *Linear and Multilinear Algebra* **8** (1979), 97–99 ($\operatorname{rank}(ab - ba) \le 1 \implies$ simultaneous triangularizability over $\bar F$, stronger than trace-reversal).
2. **Rank $2$ (all $n$, simultaneous triangularization):** T. J. Laffey, *"Simultaneous triangularization of a pair of matrices whose commutator has rank two"*, *Linear Algebra Appl.* **29** (1980), 195–203 (shows rank-2 commutators need not be triangularizable and gives exact nilpotency criteria).
3. **Size $n = 3$ ($\operatorname{rank} \le 2 \iff \det(ab - ba) = 0$):** K. S. Sibirskii, *"Algebraic invariants of a system of matrices"*, *Siberian Math. J.* **9** (1968), 115–124; C. Procesi, *"The invariant theory of $n \times n$ matrices"*, *Adv. Math.* **19** (1976), 306–381; Y. Teranishi, *"The ring of invariants of matrices"*, *Nagoya Math. J.* **104** (1986), 149–161; H. Aslaksen, V. Drensky & L. Sadikova, *"Defining relations of invariants of two $3 \times 3$ matrices"*, *J. Algebra* **298** (2006), 41–57 (`arXiv:math/0405389`); V. Drensky, `arXiv:math/0601132` (establishes $\operatorname{tr}(a^2 b a b^2) - \operatorname{tr}(b^2 a b a^2) = -\det(ab - ba)$ as the unique skew-symmetric trace generator for $3 \times 3$ pairs).
4. **Simultaneous transpose similarity (context):** O. Taussky & H. Zassenhaus (*Pacific J. Math.* **9**, 1959, 893–896) proved every single matrix is similar to its transpose via a symmetric matrix; by Procesi (1976), trace-reversal invariance $\operatorname{tr}(w(a, b)) = \operatorname{tr}(w^{\text{rev}}(a, b))$ for all $w$ on a semisimple pair is equivalent to $(a, b) \sim (a^T, b^T)$ simultaneously.

**Verdict for Question 2:** The rank-`1` and $3 \times 3$ special cases are classical (Laffey 1978, Guralnick 1979, Sibirskii 1968, Procesi 1976, Aslaksen–Drensky–Sadikova 2006), and the general-$n$ rank-`2` triangularization problem is Laffey (1980). However, **the SM seat's exact general-$n$ rank-$\le 2$ trace-reversal lemma (and its $2 \times 2$ adjugate induction proof) did NOT surface as a named standalone theorem in the literature**, and appears to be genuinely new in this crisp form (equivalent on the generic locus to our 3-line simultaneous-symmetrization theorem!).

---

## 3. Question 3 — Sharpness for Every $|H|$, and Exact Analysis With an Axis ($m \ge 2$)

### A. Sharpness Without an Axis ($m = 1$, $T^2 = 1$)

**Sharp for EVERY $|H| \ge 0$:**
- Direct unitary realizations verified on `L P L^2 P L^3 P` (loss $< 10^{-11}$, $\operatorname{rank}(ab - ba) = 4$):

| Target $(n, |H|)$ | Verified $H$ | $\operatorname{rank}(ab - ba)$ | $\max |\operatorname{tr}(w) - \operatorname{tr}(w\text{ back})|$ | Commutant dim | Irreducible? |
|---:|---:|---:|---:|---:|---|
| `(4, 0)` | `0` | `4` | `1.6741` | `1` | **Yes** |
| `(5, 1)` | `+1` | `4` | `0.1880` | `1` | **Yes** |
| `(6, 2)` | `+2` | `4` | `0.1044` | `1` | **Yes** |
| `(7, 3)` | `+3` | `4` | `0.1049` | `2` | No (`2` blocks) |

- **All-$|H|$ sharpness proof (with every piece handed!):** For any $|H| \ge 1$, take $\rho_{|H|+4} := \rho_5 \oplus \mathbf{1}^{\oplus(|H|-1)}$ where $\rho_5$ is the verified irreducible 5D rep with $H(\rho_5) = +1$ and $\mathbf{1}$ is the trivial 1D rep with $H(\mathbf{1}) = +1$. Then $\dim = |H| + 4$, net hand $= |H|$, every single irreducible piece has the **same nonzero hand `+1`**, and $\operatorname{tr}(w) - \operatorname{tr}(w\text{ back}) = 0.1880 \neq 0$!

### B. With an Axis of Order $m \ge 2$ ($T^{2m} = 1$, $U = T^2 \neq 1$): NOTHING Is Lost for Forms!

**Theorem (Axis Preservation for Forms).** *On ANY closed odd history $X_m(H)$ with axis order $m \ge 1$ ($T^{2m} = 1$), any flat unitary bundle $W$ of dimension $n$ for forms (`B2071`) that distinguishes a word from its reverse STILL satisfies $n \ge |H(W)| + 4$.*

**Proof (6 lines):**
1. Since $T l T^{-1} = l^{-1}$ (where $l = [a, b]$), applying $T$ twice gives **$U l U^{-1} = T^2 l T^{-2} = (l^{-1})^{-1} = l$**, so **$U = T^2$ commutes with both $T$ and $l$**!
2. Therefore $W = W_{U=1} \oplus W_{U \neq 1}$ is an orthogonal decomposition preserved by both $T$ and $l$. Let $d_U = \dim W_{U=1}$.
3. By Mayer–Vietoris on $X_m(H) = M_H \cup_{K_{\text{bdry}}} V_m$ (since $\chi(M_H; W) = \chi(K_{\text{bdry}}; W) = 0$, and $V_m$ retracts onto the orbifold interval $[p_0, p_1]$ with vertex stabilizers $\langle g \rangle = \langle T \rangle$, $\langle g' \rangle = \langle Tl \rangle$ and edge stabilizer $\langle U \rangle$):
   $$H(W) = \operatorname{tr}(P_g) + \operatorname{tr}(P_{g'}) - \operatorname{tr}(P_U) = d_+ + d'_+ - d_U.$$
   Because $\ker(g - 1), \ker(g' - 1) \subset W_{U=1}$, on $W_{U=1}$ both $g = T|_{W_{U=1}}$ and $g' = (Tl)|_{W_{U=1}}$ are **still involutions** ($g^2 = (g')^2 = 1$), with $p = d_U - d_+$ and $p' = d_U - d'_+$ minus ones, giving $H(W) = d_U - p - p'$.
4. Hence $\dim\ker(l - 1) \ge \dim\ker((l - 1)|_{W_{U=1}}) \ge |d_U - p - p'| = |H(W)|$, so **$\operatorname{rank}(l - 1) \le n - |H(W)|$**!
5. Because $T l T^{-1} = l^{-1}$ and $\det(l) = 1$ still hold on $W$, the eigenvalues of $l$ away from $+1$ consist of $\{\mu, \mu^{-1}\}$ pairs plus an **even** number of $(-1)$'s. Thus **$\operatorname{rank}(l - 1)$ is still ALWAYS EVEN**!
6. By the Lemma, telling a word from its reverse requires $\operatorname{rank}(l - 1) > 2$, hence $\operatorname{rank}(l - 1) \ge 4$, so **$n - |H(W)| \ge 4 \iff n \ge |H(W)| + 4$**. **QED.**

**What DOES change with an axis $m \ge 2$:**
- Parity of $n - |H|$ is freed: odd gaps $n - |H| = 1, 3, 5, \dots$ are now allowed (whereas $m = 1$ requires $n - |H|$ even), though $n - |H| = 1, 3$ still force $\operatorname{rank}(l - 1) \le 2$ by evenness.
- Sharp $n = |H| + 4$ realizations with nontrivial $U = T^2 \neq I$ exist: verified directly at $m = 2$ on `L P L^2 P L^3 P` at `(n = 5, H = +1, d_U = 1)` (`diff = 0.6894`, `||[U, l]|| = 4.8e-6`) and `(n = 5, H = -1, d_U = 3)` (`diff = 0.4699`).
- **Only** if one replaces forms by **spinors** (`M111`/`B2076`, where non-real $T$-eigenvalues contribute $\pm 1/4$ per special point) can an axis beat $|H| + 4$ (down to $n \ge \max(4, 2|H_{\text{spin}}|)$).

---

## 4. Question 4 — Anomaly Audit of Least-Size Telling States on This Line

| Role of the least-size state $W$ | Least telling size ($|H| \ge 1$) | Anomaly verdict on this line | Exact mathematical reason |
|---|---:|---|---|
| **Role A:** $W$ IS the `5`-place $\mathrm{SU}(5)$ space, matter $= \Lambda^{\text{even}}(W)$, unbroken group $Z_{\mathrm{SU}(5)}(a, b, T)$ in $D = 4$ (`B2071`, `B2075`) | `n = 5` (`|H| = 1`) | **SHUT** | Partitions with max block $\le 3$ cannot tell; irreducible `5` breaks $\mathrm{SU}(5) \to \mathbb{Z}_5$ (`0` continuous forces left); `4 + 1` leaves $\mathrm{U}(1)$ with $\operatorname{Tr}(Q^3) = +48$ at $(2,2)$ and $-64$ ($\operatorname{Tr}(Q) = -4$) at $(1,3)$ — all anomalous in $D = 4$ without a field of forms (`(0,4)` has $l = -I_4 \implies ab = -ba$, cannot tell)! |
| **Role B:** $W$ ITSELF is the 4D chiral matter representation of a continuous compact Lie group $G \subset \mathrm{U}(n)$ | `n = 5` (`|H| = 1`) — in fact all $n \le 14$ | **SHUT** (`min dim = 15`) | Every self-conjugate unitary rep ($W \cong \bar W$) has $\operatorname{tr}_W(w) = \operatorname{tr}_W(w\text{ back})$ identically; every group without $\mathrm{SU}(k \ge 3)$, $\mathrm{Spin}(4m+2 \ge 10)$, or $E_6$ has only 1D/real/pseudoreal irreps; exact minimum dim of any non-self-conjugate 4D anomaly-free rep of any compact Lie group is **`15`** ($\mathrm{SU}(5)$ $\mathbf{10} \oplus \mathbf{\bar 5}$, SM, and $\mathrm{SU}(3) \times \mathrm{U}(1)$ $\mathbf{3}_{-6}^2 \oplus \mathbf{\bar 3}_3 \oplus \mathbf{\bar 3}_9 \oplus \mathbf{1}_{3, 9, -12}$). |
| **Role C1:** $W$ is a *gauge-neutral flavor flat bundle* tensored onto $\Lambda^{\text{even}}(\mathbb{C}^5)$ in **$D = 4$** (`B2075`) | `n = 5` (`|H| = 1`), `n = 7` (`|H| = 3`) | **OPEN** *(at the cost of an extra ungauged `5`- or `7`-place bundle)* | $\Lambda^{\text{even}}(\mathbb{C}^5)$ is already anomaly-free for $\mathrm{SU}(5)$ and $G_{S_h}$ (`4` weak doublets = even $\implies$ zero Witten anomaly for every $|H|$), and $W$ itself is ungauged. |
| **Role C2:** $W$ is a *gauge-neutral flavor flat bundle* tensored onto $\Lambda^{\text{even}}(\mathbb{C}^5)$ in **$D = 6$** with one field of forms (`B2078`) | `n = 5, 6` **SHUT**; least is **`n = 7` (`|H| = 3`)** | **SHUT at `n = 5, 6`; OPEN at `n = 7`** | `B2078` Theorem 2 forces `3 | |H|` (whole charges for the Green–Schwarz 2-form), eliminating $|H| = 1$ ($n = 5$) and $|H| = 2$ ($n = 6$) and leaving $|H| = 3, n = 7$ as the least anomaly-free size! |

---

## 5. Pre-Registered Expectations Scorecard (Committed Before Code at `641dd0a1d`)

| ID | Pre-registered prediction (`641dd0a1d`) | Actual computed result | Verdict |
|---|---|---|---|
| **E1** | Proof sound in char `0` (minor $r+1$ wording check); proof breaks in char `2` ($D=D'$ fails, $2(r+1)c=0$ vacuous) and odd char $p$ ($p \mid (r+1), (s+1)$, first $p=3, r=s=2$); test char-$p$ counterexamples & $T$-words | All proof-breakdown points confirmed; `0` counterexamples found over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$, explained by our new **3-line characteristic-free diagonal-$S$ symmetrization proof**; exact $T$-word check ($h(T) = u_H^{-1} T$) passes to $10^{-7}$ at $n = 2, 3$. | **PASS** |
| **E2** | Locate exact literature relatives (Laffey, Guralnick, Sibirskii, Procesi, Aslaksen–Drensky–Sadikova) | Verified exact citations (Laffey 1978, 1980; Guralnick 1979; Sibirskii 1968; Procesi 1976; Teranishi 1986; Aslaksen–Drensky–Sadikova 2006; Taussky–Zassenhaus 1959) and confirmed no standalone general-$n$ rank-$\le 2$ trace-reversal theorem surfaced. | **PASS** |
| **E3** | Sharpness of $n = |H| + 4$ without axis; **predicted** axis $m \ge 2$ would drop bound to $\max(4, |H| + 2)$ | **No-axis sharpness CONFIRMED** for all $|H| \ge 0$ (irreducible at `(4,0), (5,1), (6,2)`, all-handed $\rho_5 \oplus \mathbf{1}^{|H|-1}$ for all $|H| \ge 1$). **Axis prediction OVERTURNED by code + algebra:** searching `(4, 1)` returned `None`, leading us to discover **$U = T^2$ commutes with $l = [a, b]$**, which proves **$n \ge |H| + 4$ STILL HOLDS FOR FORMS AT EVERY AXIS ORDER $m \ge 1$** (nothing lost for forms; only parity of $n - |H|$ is freed, and only spinors can beat $|H| + 4$)! | **PARTIAL PASS** (honest self-correction caught by zero-trust test!) |
| **E4** | Continuous gauge group on $W$ itself SHUT at $n = 5$; check $\Lambda^{\text{even}}(W)$ and `B2075`/`B2078` | Proved Role A (`W = SU(5)` five) SHUT in $D = 4$; Role B (`W` gauged itself) SHUT for all $n \le 14$ (exact min `15`); Role C (ungauged flavor bundle) OPEN in $D = 4$ at $n = 5$, and SHUT at $n = 5, 6$ in $D = 6$ (`B2078`) with least size $n = 7$ ($|H| = 3$). | **PASS** |
| **E5** | Pure mathematics, strictly `0 of 19` | Strictly observed. | **PASS** |
