# REPORT_M146 — Hostile Referee Audit of `B2079` (`P-916`, `P-917`, Three Fixed Lengths)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Target:** `B2079` (`origin/main` @ `0dd8b96b0`)
- **Pre-registration:** [`EXPECT_M146.md`](./EXPECT_M146.md) committed **strictly unread** at `b14e5cbb2` (SHA-256 `3407db600f3bb8db8345922f6194dda2e5c8b67b5ad9589e06746bd9987cf87c`) prior to fetching `0dd8b96b0` or opening `B2079`.
- **Standalone verification:** [`m146_audit.py`](./m146_audit.py) / [`m146_audit_run.txt`](./m146_audit_run.txt) (zero imports from `main`, exit code `0`).
- **Data discipline:** Strictly **`0 of 19`** (zero empirical data).

---

## Executive Verdict

- **Theorem 1 (parts a and b) STANDS as a theorem on the two-sided closed space $N$, AND its letter-count argument is 100% sound — BUT `B2079` §1's written proof of part b has a real $\mathrm{Aut}(F_2)$ / closing-slope gap** that we close explicitly below (showing *why* odd swap count is load-bearing to cancel the braid half-turn's boundary Dehn twist $H^2 = \mathrm{Inn}(\ell^{-1})$, and clarifying that the reversal is a symmetry of the **two-sided** closed space $N$ ONLY, not of the one-sided open group or one-sided closed orbifold $N/\langle T \rangle$).
- **`"Where neither holds nothing makes two of them equal"` is PROVED ONLY FOR FIBER-PRESERVING SYMMETRIES** (which `B2079` did not actually prove — we supply the Dirichlet-unit + continued-fraction proof across all 152 runs up to 13 adds). For the **closed** space $N = M_{W^2}(0, 1)$, **`B2079` does NOT rule out non-fibered isometries of $N$** (we show the filled core geodesic $\ell = [a,b]$ has length `2.95–3.41`, which is `3.5x–6.4x` **longer** than the three parity geodesics, so Thurston's shortest-core rigidity shortcut fails!) **nor non-isometric equal lengths**.
- **Question 3 (shortest vs. shortest met): CERTIFIED GLOBALLY SHORTEST** on three histories (`L F L F F F F`, `L L F L L F L L F`, and the three-unequal-length history `L L L F L F F F F`) via **60-digit Krawczyk interval arithmetic (`mpmath.iv`, contraction $\le 2.10 \times 10^{-14}$)** on all-positive triangulations + **Voronoi-connected Dirichlet completeness balls** $B(O, L_{\text{cut}} + 2 R_{\text{out}})$ + independent $\mathbb{R}^{1,3}$ tiling `length_spectrum_alt` (`5.55e-16` match).
- **Question 4 (Section 3: 47 vs. 13 with matter = forms):** The `tr % 8 == 4` (cube-unturned) restriction genuinely drops for `B2071` forms, including the twisted-form weak doublet (`b_1(N_\chi) = 1` and exact Fox-derivative eigenvalue $T^*|_{H^1(N; L_\chi)} = -1$, net index $+1$, verified on all 3 parities of all 47 runs). **Three catches in Section 3:** (i) only **36 of 47** (and **22 of 26** neither-power-nor-reverse) are actually **curved** (`B2079`'s own premise); (ii) §3's parenthetical list of non-curved `tr % 8 == 0` runs up to 9 adds **omits a 5th run: `L L L L L L F F F`** (`9` adds, `tr = 16`, non-hyperbolic); (iii) once *"the cube says nothing"*, nothing in `B2071` forces keeping all three parities ($W \equiv I \pmod 2$) either — §3 keeps the mod-2 half of the old cube condition by hand.

---

## 1. Part (b): Reversal on the Two-Sided Closed Space $N$ and the Letter Count

### 1a. Does the reversal actually take the two-sided closed space $N$ to itself (and not only the group of the open one)?
**Result: YES for the two-sided closed space $N$ — and NO for the one-sided open group $\Gamma_{\text{open}}(W)$ or one-sided closed orbifold $N/\langle T \rangle$ — BUT `B2079` §1's proof skips the non-trivial $\mathrm{Aut}(F_2)$ / boundary-twist cancellation needed to prove it.**

1. **Exact presentation of $N$:** With $L(a) = a,\; L(b) = b a$ and $P(a) = b,\; P(b) = a$ on $F_2 = \langle a, b \rangle$, the commutator $\ell = [a, b] = a b a^{-1} b^{-1}$ satisfies $L(\ell) = \ell$ and $P(\ell) = \ell^{-1}$ **literally** in $F_2$. Every odd history $W$ (odd `#P`) satisfies $W(\ell) = \ell^{-1}$ and $W^2(\ell) = \ell$, so the two-sided closed space $N = M_{W^2}(0, 1)$ (closing $T^2 = 1$ with no axis) has fundamental group:
   $$\pi_1(N) = \langle a, b \mid W^2(a) = a,\; W^2(b) = b \rangle.$$
2. **Where `B2079` §1's written proof has a gap:** Line 27 argues only at the $GL(2, \mathbb{Z}) = \mathrm{Out}(F_2)$ level (*"The inverse of $L$ is $L$ with the sign of the second record changed before and after, and that of $P$ is $P$ so changed and turned by a half; so $U$, with that change of sign, takes the history to its inverse up to the half-turn, and that is a symmetry of $N$"*). In $\mathrm{Aut}(F_2)$:
   - The bare sign change $\sigma_0(a) = a,\; \sigma_0(b) = b^{-1}$ does **NOT** invert $L$: $\sigma_0 L \sigma_0 = \mathrm{Inn}(a^{-1}) \circ L^{-1} \neq L^{-1}$ (and $\sigma_0(\ell) = b^{-1}\ell^{-1} b \neq \ell^{-1}$).
   - Even after fixing the lift to $\sigma_1 = \mathrm{Inn}(b) \circ \sigma_0$ ($\sigma_1(a) = b a b^{-1},\; \sigma_1(b) = b^{-1}$, which satisfies $\sigma_1^2 = \mathrm{id}$, $\sigma_1(\ell) = \ell^{-1}$, and $\sigma_1 L \sigma_1 = L^{-1}$ **literally**), we get:
     $$\sigma_1 P \sigma_1 = H \circ P \quad\text{EXACTLY in }\mathrm{Aut}(F_2),$$
     where $H = S^2 = (L R^{-1} L)^2$ ($H(a) = b a^{-1} b^{-1},\; H(b) = b a b^{-1} a^{-1} b^{-1}$) is the canonical braid half-turn fixing $\ell$ literally.
   - **Crucially, $H^2 \neq \mathrm{id}$ in $\mathrm{Aut}(F_2)$:** instead, **$H^2 = \mathrm{Inn}(\ell^{-1})$** (a full boundary Dehn twist around $\ell = [a,b]$!). If $W$ were an *even*-swap run ($W(\ell) = +\ell$, commuting with $H$), then squaring $H W^{-1}$ would give $(H W^{-1})^2 = \mathrm{Inn}(\ell^{-1}) \circ W^{-2}$, which shifts the closing slope $S \mapsto S^{-1}\ell^{-1}$ and **FAILS** to preserve the closed space! (Explicitly verified on `W_even = LPLP` in `m146_audit.py`.)
3. **Why it DOES work on $N$ (closing the gap):** In $\mathrm{Aut}(F_2)$, $L H L^{-1} = H$, whereas **$P H P^{-1} = H^{-1}$** ($P$ **inverts** $H$!). Consequently:
   - Along any palindromic $U, U'$ with $W = U U'$ having **odd** `#P`, the $H$-factors from pairs of $P$'s cancel in alternating pairs $H \cdot H^{-1}$, leaving $\phi \circ W \circ \phi^{-1} = H^{\pm 1} \circ W^{-1}$ **literally** in $\mathrm{Aut}(F_2)$ (with $\phi = U \circ \sigma_1$).
   - Squaring and using $W^{-1} H W = H^{-1}$ (because `#P(W)` is **odd**!) gives:
     $$\phi \circ W^2 \circ \phi^{-1} = (H^{\pm 1} W^{-1})(H^{\pm 1} W^{-1}) = H^{\pm 1} (W^{-1} H^{\pm 1} W) W^{-2} = H^{\pm 1} H^{\mp 1} W^{-2} = W^{-2} \quad\textbf{EXACTLY in }\mathrm{Aut}(F_2)!$$
   - Zero inner automorphism and zero boundary twist $\ell^k$! Hence $\phi$ maps the relators $W^2(a)a^{-1}, W^2(b)b^{-1}$ into their own normal closure and is an exact automorphism of $\pi_1(N)$, preserving the $(0, 1)$ closing curve $T^2 = 1$ and giving an isometry of the closed hyperbolic 3-manifold $N$ by Mostow rigidity. Verified literally in $\mathrm{Aut}(F_2)$ on **all 21/21** palindromic runs up to 11 adds (`m146_audit.py`).
4. **One-sided space contrast:** Note that $\phi$ is **NOT** a symmetry of the one-sided open group $\Gamma_{\text{open}}(W) = \langle a, b, T \mid T x T^{-1} = W(x)\rangle$ (reversing $T \mapsto g T^{-1}$ requires $\phi W \phi^{-1} = +W^{-1}$ in $GL(2,\mathbb{Z})$, impossible since $\det W = -1 \implies \operatorname{tr}(W^{-1}) = -\operatorname{tr}(W) \neq \operatorname{tr}(W)$), nor does it descend to the one-sided closed orbifold $N/\langle T \rangle$: on $N$, $\phi T \phi^{-1} = H T \neq T$ in $\mathrm{Out}(\pi_1(N))$ (since $H$ acts as $-I$ on $H_1(N) = (\mathbb{Z}/t\mathbb{Z})^2$ with $t \ge 4$), extending $\langle T, H \rangle \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ to $D_4 = \langle T, H, \phi \rangle$ on $N$ and swapping $N/\langle T \rangle$ with $N/\langle H T \rangle$.

### 1b. Is the count of letters right?
**Result: YES — 100% sound.**
- Both $L \equiv \begin{pmatrix}1&0\\1&1\end{pmatrix}$ and $P \equiv \begin{pmatrix}0&1\\1&0\end{pmatrix}$ are transpositions (sign $-1$) in $GL(2, \mathbb{F}_2) \cong S_3$.
- Keeping all three parities ($W \equiv I \pmod 2$, sign $+1$) forces $|W| = \#L + \#P$ to be **even**; odd history forces `#P` **odd** (hence `#L` **odd** too).
- Every cyclic palindrome $W$ in $\{L, P\}$ with odd `#P` must have its reflection axis pass through two opposite vertices (otherwise every letter appears in identical pairs, making `#P` even). Hence every cyclic palindrome factorization $W = U U'$ ($U, U'$ palindromes) has **both** $|U|$ and $|U'|$ **odd** (one centered on $P$, the other on $L$; empty palindromes are impossible).
- Since $L^2 \equiv P^2 \equiv I \pmod 2$, any odd-length palindrome $x_1 \dots x_r c x_r \dots x_1 \equiv (x_1 \dots x_r) c (x_1 \dots x_r)^{-1} \pmod 2$ is a single transposition in $S_3$; since $\sigma_1 \equiv I \pmod 2$ and $W = U U' \equiv I \pmod 2$, both $U \sigma_1$ and $U' \sigma_1$ induce the **same** transposition (exchanging two parities and keeping one).
- Verified exhaustively across **all 42 palindromic runs up to 13 adds** and all **906 distinct $(U, U')$ palindrome splits** (`m146_audit.py`).

---

## 2. `"Where neither holds nothing makes two of them equal"` — Is There a Third Symmetry?

**Result: NO third _fiber-preserving_ symmetry exists (proved below, though `B2079` did not prove it) — YES, two unclosed loopholes remain for the _closed_ space $N$: non-fibered isometries of $N$ and non-isometric equal lengths.**

1. **Exhaustiveness for fiber-preserving symmetries ($\mathrm{Isom}(M_{W^2})$, proved here):**
   Any isometry of $N = M_{W^2}(0, 1)$ that preserves the fibration (equivalently, fixes the filled core geodesic $\gamma_{\text{core}} = [\ell]$ setwise) acts on $H_1(\Sigma_{1,1}; \mathbb{Z}) = \mathbb{Z}^2$ by $g \in GL(2, \mathbb{Z})$ with $g W^2 g^{-1} = W^{\pm 2}$:
   - **Case $g W^2 g^{-1} = +W^2$:** The integer centralizer $\mathcal{O}_W = \{A \in M_2(\mathbb{Z}) : AW = WA\}$ is a real quadratic order; by Dirichlet's unit theorem, $C_{GL(2,\mathbb{Z})}(W^2) = \mathcal{O}_W^\times = \{\pm I\} \times \langle u \rangle$. Since $W \in \mathcal{O}_W^\times$ has $\det W = -1$, the fundamental unit $u$ must have $\det u = -1$ and $W = \pm u^k$ with $k$ **odd**. Because $W \equiv I \pmod 2$ and $k$ is odd, $u \pmod 2 \in S_3$ cannot have order $2$; so either $u \equiv I \pmod 2$ (acts trivially on the 3 parities) or $u \pmod 2$ has order $3$ (a third turn of the cube, forcing $3 \mid k$: **Theorem 1a**).
   - **Case $g W^2 g^{-1} = W^{-2}$:** Since $W$ and $W^2$ share the same irrational eigenlines and $\det W = -1$, swapping eigenlines forces $g W g^{-1} = -W^{-1} = S W^T S^{-1}$, i.e., $W$ is conjugate in $GL(2,\mathbb{Z})$ to $W^T$. By uniqueness of reduced periodic continued fractions, this holds **if and only if** $W$ is cyclically its own reverse in $\{L, P\}$ (**Theorem 1b**).
   - Verified across **all 152 runs up to 13 adds** (`m146_audit.py`): `0/152` mismatches between $W \sim_{GL(2,\mathbb{Z})} W^T$ (exact periodic continued fraction) and cyclic $\{L, P\}$-palindrome; `0` proper powers with root $\equiv I \pmod 2$; every proper power has order-3 mod-2 root.
2. **Two real third-reason loopholes for the CLOSED space $N$ (unaddressed by `B2079`):**
   - **(i) Non-fibered isometries of $N = M_{W^2}(0, 1)$:** On the open bundle $M_{W^2}$, $b_1 = 1$ makes the fibration unique, so every isometry is fiber-preserving. On the **closed** Dehn filling $N = M_{W^2}(0, 1)$, $b_1(N) = 0$: $\mathrm{Isom}(N) \cong \mathrm{Out}(\pi_1(N))$ can in principle contain an isometry that **does not fix the filled core geodesic $\gamma_{\text{core}} = [\ell]$** (an accidental filling symmetry or hidden symmetry / second drilling) and yet permutes two of the three parities in $H_1(N; \mathbb{Z}/2\mathbb{Z})$.
   - Crucially, Thurston's standard Dehn-surgery shortcut ("$\gamma_{\text{core}}$ is the unique shortest geodesic of $N$, so every isometry must fix it") **FAILS** here: our exact calculation shows the filled core geodesic $\ell = [a,b]$ has length **`2.95196`** on `LFLFFFF`, **`3.41136`** on `LLFLLFLLF`, and **`3.26429`** on `LLLFLFFFF` — **`3.5x` to `6.4x` LONGER** than all three parity geodesics!
   - **(ii) Non-isometric / accidental equal lengths:** Even if $\mathrm{Isom}(N) = \langle T, H \rangle \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ (acting trivially on the three parities), Mostow rigidity does not forbid two non-isometric closed geodesics in distinct parities from having equal real length (arithmetic/isospectral trace coincidence in $PSL(2, \mathbb{C})$).
3. **Empirical check up to 11 adds:** No counterexample appears up to 11 adds — all 12 tabled runs of `B2079` match to `< 1e-6`, and across the `10/11` non-power, non-palindromic curved reverse pairs where SnapPy's length spectrum ran cleanly (`20/22` runs), the shortest geodesics occur strictly in conjugate pairs of multiplicity `1 + 1` (all distinct real lengths). Still, the *general* claim `"nothing makes two of them equal"` is **unproved** for closed $N$.

---

## 3. Floating-Point Lengths: Globally Shortest, Not Merely Shortest Met

We rigorously certify **three** histories — one from Section 3 (`L F L F F F F`), one from Section 2 (`L L F L L F L L F`), and one with **three distinct lengths** (`L L L F L F F F F`) — using a three-stage independent proof (`m146_audit.py`):

1. **Exact hyperbolic structure (`mpmath.iv` Krawczyk certification at 60 digits):** On an all-positive filled triangulation, we solve the $n$ logarithmic gluing + Dehn-filling equations to `< 1e-50` and apply the Krawczyk interval operator on a box of radius $r = 10^{-45}$ in `mpmath.iv`. Contraction $\|K(X) - z_0\|_\infty / r < 1$ proves a **unique exact hyperbolic solution** with every tetrahedron strictly positively oriented (`min Im(z_i) > 0`).
2. **Global completeness bound (Voronoi-connected Dirichlet ball):** Let $D$ be the Dirichlet domain around $O \in \mathbb{H}^3$ with outradius $R_{\text{out}}$.
   - *Axis-intersection lemma:* Every closed geodesic $\gamma$ of length $\ell(\gamma) \le L_{\text{cut}}$ has a conjugate $\gamma'$ whose axis meets $D$ at some $p \in D$, so $d(O, \gamma' O) \le d(O,p) + d(p, \gamma' p) + d(\gamma' p, \gamma' O) \le L_{\text{cut}} + 2 R_{\text{out}}$.
   - *Voronoi connectivity lemma:* For any point $p$ on the geodesic segment $[O, g O]$ with $t = d(O, p) \in [0, R]$ ($R = d(O, g O)$), if $p$ lies in the closed Dirichlet cell $h(\overline{D})$, then by the Voronoi property $d(p, h O) \le \min(d(p, O), d(p, g O)) = \min(t, R - t)$, whence $d(O, h O) \le t + \min(t, R - t) \le R$. Thus $\{g \in \pi_1(N) : d(O, g O) \le R_{\text{ball}}\}$ is **connected** in the Cayley graph of the Dirichlet face pairings with zero geometric buffer needed!
   - Enumerating 100% of this ball (using `D = Mf_hp.dirichlet_domain(include_words=True)` and mapping every word into $H_1(N; \mathbb{Z}/2\mathbb{Z})$ directly from the unsimplified relator matrix) guarantees hitting a conjugate of **every** closed geodesic of length $\le L_{\text{cut}}$ in every parity.
3. **Independent cross-check (`length_spectrum_alt`):** On `L L F L L F L L F`, SnapPy's independent $\mathbb{R}^{1,3}$ positive-tetrahedra spine tiling `length_spectrum_alt(max_len=0.56)` reproduces the exact same geodesics to **`5.55e-16`**.

| History | Pos. tets (`min Im`) | Krawczyk ratio ($r=10^{-45}$) | Certified Volume (20 digits) | Ball $R_{\text{ball}}$ (`nodes`) | Certified Shortest Parity Lengths (20 digits) | Even `(0,0)` $< L_{\text{cut}}$ | Core $\ell = [a,b]$ |
|---|---|---|---|---|---|---|---|
| `L F L F F F F` | 11 (`0.2518`) | `2.103e-14` | `8.2609022661262268842` | `3.8703` (`423`) | `0.65128418522519361228` (×2), `0.83346862889475345960` | none ($< 0.85$) | `2.951960` |
| `L L F L L F L L F` | 13 (`0.2850`) | `1.726e-14` | `9.1036081690162483233` | `3.7684` (`327`) | `0.53373645822137408644` (×3) | none ($< 0.56$) | `3.411362` |
| `L L L F L F F F F` | 14 (`0.0640`) | `8.232e-15` | `9.4648549317108119182` | `4.4561` (`1275`) | `0.22493264212056415456`, `0.77374193441355013241`, `0.81203953918582260565` | `0.449865...` ($= 2 \times$ min) | `3.264289` |

**Verdict on Q3:** **YES — on all three certified histories, the three reported numbers are genuinely the globally shortest closed geodesics in their respective parities (not merely the shortest met),** agreeing with `B2079` to all 6 published decimals. (On `L F L F F F F` and `L L F L L F L L F`, they are even the globally shortest geodesics in the entire manifold $N$, shorter than every even-parity curve as well.)

---

## 4. Section 3: With Matter = Forms, Do 47 Histories Count and Not 13?

### 4a. Exact combinatorics & what genuinely drops vs. what survives
- **Exact counts up to 11 adds** (odd `#F`, $W \equiv I \pmod 2$):
  - Total: **`47`** = **`13`** with $\operatorname{tr}(W) \equiv 4 \pmod 8$ (*cube unturned*, $C(W) = (+1,+1,+1)$) + **`34`** with $\operatorname{tr}(W) \equiv 0 \pmod 8$ (*cube half-turned*, $C(W)$ a $180^\circ$ coordinate rotation). Exact equivalence $C(W) = I \iff \operatorname{tr}(W) \equiv 4 \pmod 8$ verified on all `152/152` runs up to 13 adds.
  - Neither power nor palindrome: **`26`** (`2` old + `24` new = 13 reverse pairs).
- **Does `tr % 8 == 4` genuinely drop for `B2071` forms?** **YES — including for the twisted two-form of the split on the fibre (`B2071` §5)!**
  - Untwisted forms (`B2071` Thm 1): orbifold Euler index $= (0 + 2)/2 = +1$ on all 47.
  - Twisted forms by any of the three parity sign characters $\chi \in H^1(N; \mathbb{Z}/2\mathbb{Z}) \setminus \{0\}$ (`B2071` §5): we independently computed `M.covers(2)` on **all 47 runs** and found $b_1(N_\chi) = 1$ (so $\dim H^1(N; L_\chi) = \dim H^2(N; L_\chi) = 1$) on **all 3 parities of all 47 runs**; furthermore, exact Fox-derivative evaluation of $T^* = W^*$ on $Z^1(F_2; L_\chi)$ gives $\operatorname{tr}(M_W) = 0,\; \det(M_W) = -1$ (`< 1e-12`) on all 3 parities of all 47 runs, proving $T^*|_{H^1(N; L_\chi)} = -1$ and $T^*|_{H^2(N; L_\chi)} = +1$ (net index $+1$, same hand as the constant 0-form, on all 47!).
  - `B2073` stillness of flat fields on the five and of the split (`H^1 = 0`), and `B2074`'s half-turn $H$, likewise hold on all 47. What genuinely fails on the 34 new runs is ONLY the discarded `B2064` undisturbed state (and `B2073`'s 3 vs. 1 free space-directions for the state).

### 4b. Three catches in Section 3 (something IS wrong or still unpriced)
1. **Only `36` of the `47` (and `22` of the `26`) are actually curved:** Among the 47 runs up to 11 adds, **11 are NOT hyperbolic**:
   - `4` of the `13` (`tr % 8 == 4`): `FFF`, `FFFLLLL`, `FFFLLLLLLLL`, `FFLLLLFLLLL` (listed in §2).
   - `7` of the `34` (`tr % 8 == 0`): `FFFLL` (`5` adds, `tr = 8`), `FFLLFLL` (`7`, `16`), **`FFFLLLLLL` (`9`, `16`)**, `FFLLFLLLL` & `FFLLLLFLL` (`9`, `24`), `FFLLFLLLLLL` & `FFLLLLLLFLL` (`11`, `32`). Four of these (`FFLLFLLLL`, `FFLLLLFLL`, `FFLLFLLLLLL`, `FFLLLLLLFLL`) belong to the `26` with neither power nor reversal. So under `B2079`'s own premise ("curved"), the counts are **36** (not 47) and **22** (not 26), compared to **9** (not 13).
2. **Concrete factual omission on line 59:** §3 writes:
   > *(On `L L F F F`, `L L F L L F F`, `L L L L F L L F F` and its reverse the program meets no curved space.)*
   That lists only 4 of the **5** non-curved `tr % 8 == 0` runs of up to 9 adds — it **omits `L L L L L L F F F`** (`FFFLLLLLL`, 9 adds, `tr = 16`, `tr % 8 == 0`, palindrome, slope `(0,1)` length `3.5342`, degenerate filled volume `0.000000`, $H_1(N) = \mathbb{Z}/16 \oplus \mathbb{Z}/16$).
3. **Half of the old condition is STILL being put in by hand:** Before `B2071`, requiring *"no axis"* forced *"leaves the cube unturned"* ($C(W) = I$), which simultaneously enforced **(a)** $W \equiv I \pmod 2$ (keeps all three parities) and **(b)** $\operatorname{tr}(W) \equiv 4 \pmod 8$. With matter = forms (`B2071`), *"every closed odd history has its wave, and the cube says nothing"* — which drops **both** (a) and (b)! Nothing in `B2071` forces a history to keep all three parities either (even `B2071` §5's split on the fibre only requires keeping *one* parity, i.e., order 1 or 2 mod 2, not all three). Thus §3 keeps half of the old condition ($W \equiv I \pmod 2$) purely as an external premise of `B2079` while dropping the other half ($\operatorname{tr}(W) \equiv 4 \pmod 8$).

---

## 5. What the Page Says That It Should Not

1. **Title (line 1) & §1 (line 29): `"and nothing makes two equal on the others"` / `"Where neither holds nothing makes two of them equal."`**
   - Overclaims beyond what is proved (and is stronger than `arc_verdict.json`'s careful `"where it knows of no reason the three differ"`). As shown in §2 above, no *fiber-preserving* symmetry makes two equal (not proved in `B2079`, proved here), but neither *non-fibered isometries* of closed $N = M_{W^2}(0, 1)$ (where $\ell = [a,b]$ is `3.5x–6.4x` longer than the parity geodesics) nor *non-isometric equal lengths* are ruled out. Amend to: *"no symmetry of the run makes two equal, and on the computed runs up to eleven adds all three differ."*
2. **§1 proof of part b (line 27): `"takes the history to its inverse up to the half-turn, and that is a symmetry of N"`**
   - Unstated $\mathrm{Aut}(F_2)$ gap: skips that bare $\sigma_0$ fails $\sigma_0 L \sigma_0 = L^{-1}$ in $\mathrm{Aut}(F_2)$, that $H^2 = \mathrm{Inn}(\ell^{-1}) \neq \mathrm{id}$, and that the exact cancellation $(H^{\pm 1} W^{-1})^2 = W^{-2}$ with zero boundary twist depends essentially on $P H P^{-1} = H^{-1}$ and odd `#P`; should also note that this symmetry lives on the two-sided space $N$ only, not on the one-sided open/closed space $N/\langle T \rangle$.
3. **§3 (line 51 & line 59): `"there are 47 and not 13. On 26 of them neither of the two reasons holds"` and the incomplete non-curved list.**
   - Conflates total runs (47 / 13 / 26) with curved runs (36 / 9 / 22), omits `L L L L L L F F F` from line 59's list of non-curved runs up to 9 adds, and leaves implicit that *"keeps the three parities"* ($W \equiv I \pmod 2$) is still an extra premise not forced by `B2071`.
4. **§4 bullet 2 (line 64): `"what tells the three apart is that the run is no power, and what tells the run from its reverse needs a run that is not its own reverse."`**
   - Minor precision slip: on a non-power palindrome, two lengths are still equal (2 + 1), so telling *all three* lengths apart requires **neither** power **nor** self-reverse (not merely "no power").
5. **§5 #1–#2 (lines 69–70):** Honest as written for `main`'s computation; our §3 above now supplies Krawczyk interval enclosures + Voronoi-ball global minimality proofs for `L F L F F F F`, `L L F L L F L L F`, and `L L L F L F F F F`.
