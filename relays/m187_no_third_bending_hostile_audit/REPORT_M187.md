# Hostile Audit Report: `M187` / `M188` — `NO_THIRD_BENDING.md` (`sm/banking`, Harvest Row `2472`)

**Seat:** `agy-002` (`origin/agy-002/verify`)  
**Date:** 2026-12-29  
**Target:** `origin/sm/banking:relays/sm_thoughts_2026-12-24/NO_THIRD_BENDING.md` (harvest row `2472`; `M187` & `M188`, `origin/main` @ `aa82bfd0c`)  
**Pre-Read Custody:** [`EXPECT_M187.md`](./EXPECT_M187.md) sealed and committed at `3d48f34f6` **before** fetching `origin/sm/banking` or opening `NO_THIRD_BENDING.md`. Zero scripts inside the SM seat's `no_third_bending/` directory were opened or executed.  
**Policy:** Strictly **`0 of 19`** (zero measured numbers; `verification/sealed/` untouched), **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict

1. **Step (d) — the primary fault line named by `M187` — STANDS, and its hand-drawn block argument is replaced below by a 5-line zero-drawing proof.**
   - Directly from the $\mathrm{SL}_2(\mathbb{C}) \to \mathrm{O}^+(3,1)$ matrices of the fundamental group (zero blocks, zero triangulations), we independently reproduce **every number in `NO_THIRD_BENDING.md` §1** across all `6` non-orientable runs (`F`, `LF`, `LLF`, `LLLF`, `FFF`, `LFLFF`) plus `4` orientable runs (`LR`, `LLR`, `LLRR`, `LLRLRR`) to `< 1e-12`, with $\|h + I_2\| < 5 \times 10^{-15}$ on all `10` runs (`audit_m187_matrix_tau.py` $\to$ `audit_m187_run.txt`).
   - From our block-free dominant eigen-cocycle $u \in H^1_{\text{par}}(F_2; \mathbb{R}^{3,1})$, we construct the exact 4D Minkowski tetrahedron vectors $V_T \in \mathbb{R}^{3,1}$ and enumerate **all 23 cyclic edge-stars** across `8` runs (`F`, `LF`, `LLF`, `LLLF`, `FFF`, `LFLFF`, `LR`, `LLR`) with zero assumed signs (`verify_step_d_and_closed.py` $\to$ `verify_step_d_run.txt`). **All `23/23` edge-orbits** (lifetimes `2` through `6`, crossing `L -> F`, `F -> L`, and `L -> R` switches) satisfy exact 4D vector closure $\sum_{F \ni e} b_F n_F = 0$, exact $h$-reflection collapse to the sine sum (`err < 4.3e-10`), and Step (d)'s exact sign law $b_{\text{last}} \sin f_{\text{last}} = \sum_{i < \text{last}} b_i \sin f_i$ with every term strictly positive (`err < 3.4e-10`).
   - The SM seat's exact cotangent recurrence $K_{r+1}/s_{r+1} = K_{r-1}/s_r + K_r \sum (1 + \cot(w_{i-1}/2)\cot(w_i/2))$ matches our block-free matrix eigenvalue $\lambda$ to **`< 2.3e-13`** on all `6/6` `{L, F}` runs.
2. **Section 2 (`Closed`) — five-ticks (`1631.0`) independently verified WITHOUT blocks, AND two unstated geometric mechanisms exposed.**
   - Directly from the Fibonacci presentation $M_5 = F(2, 10) = \langle x_0, \dots, x_9 \mid x_i x_{i+1} = x_{i+2}\rangle$ on the exact orientation-reversing conjugate trace circle $t = 1 + e^{i\phi}$, we solve to `5.24e-14` with zero blocks: $\operatorname{tr}([A, B]) = -(2 + \sqrt{5})$ (`diff = 2.66e-15`), $\dim H^1(M_5; \mathbb{R}^{3,1}) = 2$ (`dim Z^1 = 6, dim B^1 = 4`), and on 4D $H^1(F_2; \mathbb{R}^{3,1})$ the half-turn $h$ splits $(+1,+1,-1,-1)$ while $T = F^5$ has eigenvalues **`(1, 1)`** on $h = +1$ and **`(40.385441, -0.024761)`** on $h = -1$, giving $\operatorname{tr}(T^2|_{h=-1}) = \mathbf{1630.984472}$ (matching §2's `40.39, -0.0248 -> 1631.0`).
   - **Critical unstated mechanism in §2:** Because an odd turn $T$ satisfies $T([A, B]) = [A, B]^{-1}$, **$T$ swaps the two ends $\ell_p^+ \leftrightarrow \ell_p^-$ of the ring's axis** (whereas $h([A, B]) = (BA)^{-1}[A, B](BA)$ preserves each end individually!). Hence the single-end blocks of §2 do **not** close in one odd turn $T$ — on $M_5$, their crossing angles alternate between $w_0 = 29.010157^\circ$ and $w_1 = 173.010157^\circ$ — and close only under **$T^2$** (`tr(M(w_0, w_1) M(w_1, w_0))^5 = 1630.984472`). That is the true geometric reason §2 must pass to the turn done twice and why blocks on longer odd runs cross $180^\circ$ and invert.
3. **Six real sharpenings / unstated steps in §1–§2** are documented in §4 below so the proof can be written down cleanly without hidden gaps (none breaks the theorem of §1 or the 637-case verification of §2).

---

## 1. Block-Free Matrix-Group Recomputation of $\tau$ (Zero Blocks, 10 Open Runs)

From `audit_m187_matrix_tau.py` (`audit_m187_run.txt`): for each word $w \in \{L, R, F\}^n$, we solve the exact parabolic Markoff trace fixed point ($x^2 + y^2 + z^2 - xyz = 0$, with complex conjugation on every `F`), construct explicit Jørgensen matrices $(A, B) \in \mathrm{SL}_2(\mathbb{C})$, lift to $\mathrm{SO}^+(3,1)$ via the exact spinor map $\mathrm{SL}_2(\mathbb{C}) \to \mathrm{SO}^+(3,1)$, find the exact intertwiner $\Phi_w \in \mathrm{O}^+(3,1)$ ($\det \Phi_w = (-1)^{\#F}$) conjugating $(A, B) \mapsto w(A, B)$, and compute the induced Fox-calculus pullback $M_w$ and half-turn $h$ directly on the 2D parabolic cohomology $H^1_{\text{par}}(F_2; \mathbb{R}^{3,1})$.

| Run $w$ | Orient. ($\det M_w$) | Matrix $\lambda$ | Second eig. | Matrix $\tau = \lambda - 1/\lambda$ | `NO_THIRD_BENDING` §1 | $\|h + I_2\|$ | SM $K$-rec. err vs. matrix $\lambda$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `F` | $-1$ | `2.41421356` ($1+\sqrt{2}$) | `-0.41421356` | **`2.000000`** | `2` | `1.3e-15` | `0.00e+00` |
| `LF` | $-1$ | `5.02733949` | `-0.19891237` | **`4.828427`** ($2+2\sqrt{2}$) | `4.8284` | `1.3e-15` | `3.55e-15` |
| `LLF` | $-1$ | `9.02272054` | `-0.11083132` | **`8.911889`** | `8.9119` | `2.1e-15` | `1.78e-15` |
| `LLLF` | $-1$ | `14.73977995` | `-0.06784362` | **`14.671936`** | `14.6719` | `2.4e-15` | `3.02e-14` |
| `FFF` | $-1$ | `14.07106781` ($(1+\sqrt{2})^3$) | `-0.07106781` | **`14.000000`** | `14` | `3.6e-15` | `3.55e-14` |
| `LFLFF` | $-1$ | `58.01291566` | `-0.01723754` | **`57.995678`** | `57.9957` | `4.6e-15` | `2.27e-13` |
| `LR` (`m004`) | $+1$ | `5.82842712` ($(1+\sqrt{2})^2$) | `+0.17157288` | **`5.656854`** ($4\sqrt{2}$) | *(orientable)* | `1.3e-15` | — |
| `LLR` | $+1$ | `11.57042702` | `+0.08642723` | **`11.484000`** | *(orientable)* | `2.1e-15` | — |
| `LLRR` (`(LF)^2`) | $+1$ | `25.27414237` ($\lambda_{LF}^2$) | `+0.03956613` | **`25.234576`** | *(orientable)* | `1.2e-15` | — |
| `LLRLRR` | $+1$ | `142.22832197` | `+0.00703095` | **`142.221291`** | *(orientable)* | `1.3e-15` | — |

**Note on indexing the `K`-recurrence:** Block $i$ is the tetrahedron whose 4 equatorial edges are the **surviving** pair $(A_{i+1}, B_{i+1})$ *after* move $i$ (flipping $A_i^{\pm 1} \leftrightarrow A_{i+1}B_{i+1}$). On `LF`, move `0` (`L`) has crossing angle $w_0 = 45^\circ$ and move `1` (`F`) has $w_1 = 90^\circ$; shifting the index by `-1` puts $s = \sin(22.5^\circ)$ instead of $\sin(45^\circ)$ and breaks the recurrence (`2.95` vs `5.03`). With the true post-move block indexing, all 6 runs match to `< 2.3e-13`.

---

## 2. Step (d): Zero-Drawing 4D Minkowski Proof + 23-Edge Direct Verification

### 2A. The 5-Line Proof of Step (d) Without Drawing a Block

Let $\tilde{e} = (\ell_p, \ell_q)$ be any lifted edge of the layered ideal triangulation, born as the top diagonal of block $B_{k_0}$ and dying as the bottom diagonal of block $B_{k_1}$ ($m = k_1 - k_0 \ge 2$ fiber layers contain $\tilde{e}$).

1. **Exact 2D vector closure in $\tilde{e}^\perp$:** Walking counterclockwise around $\tilde{e}$ through all $2m$ incident tetrahedra $T^{(0)}, \dots, T^{(2m)} = T^{(0)}$ in $\mathbb{H}^3$, the face normals $n_j^{\text{CCW}}$ lie in the Euclidean normal 2-plane $\tilde{e}^\perp = \{\ell_p, \ell_q\}^\perp \subset \mathbb{R}^{3,1}$, and the jumps $V_{T^{(j+1)}} - V_{T^{(j)}} = b_j^{\text{CCW}} n_j^{\text{CCW}}$ telescope to zero:
   $$\sum_{j=0}^{2m-1} b_j^{\text{CCW}} n_j^{\text{CCW}} = 0 \quad \text{in } \tilde{e}^\perp \cong \mathbb{R}^2.$$
2. **Exact $h$-reflection collapse to a single scalar sine equation:** The elliptic half-turn $h_{\tilde{e}}$ around the midpoint of $\tilde{e}$ reverses $\tilde{e}$ while preserving $\mathbb{H}^3$-orientation ($\det h_{\tilde{e}} = +1$), so it acts on $\tilde{e}^\perp$ as **reflection** across the bisector $\theta = 0$ of $B_{k_0}$: face ray $r(\theta) \mapsto r(-\theta)$ and CCW normal $n(\theta) = (-\sin\theta, \cos\theta) \mapsto (-\sin\theta, -\cos\theta) = -n(-\theta)$. Since $h^* u = -u$ (Step (c)), pushing the jump across $F_j$ forward by $h_{\tilde{e}}$ gives $V_{h(T^{(j+1)})} - V_{h(T^{(j)})} = -b_j^{\text{CCW}} h(n(\theta_j)) = +b_j^{\text{CCW}} n(-\theta_j)$ in the CW direction, hence $b_{h(j)}^{\text{CCW}} = -b_j^{\text{CCW}}$ in the CCW direction. Pairing $F_j$ ($0 < \theta_j < \pi$) with $h_{\tilde{e}}(F_j)$ ($2\pi - \theta_j$):
   $$b_j^{\text{CCW}}(-\sin\theta_j, \cos\theta_j) + (-b_j^{\text{CCW}})(\sin\theta_j, \cos\theta_j) = (-2\, b_j^{\text{CCW}} \sin\theta_j,\; 0).$$
   The $\cos\theta$ component vanishes identically, leaving $\sum_{i=k_0+1}^{k_1} b_i^{\text{CCW}} \sin\theta_i = 0$ with $\theta_i \in (0, \pi)$.
3. **Why *only* the last face flips sign (pure quadrilateral combinatorics, zero drawings):** In any block $B_k$ flipping bottom diagonal $e_{\text{old}}$ to top diagonal $e_{\text{new}}$ inside the punctured-torus fundamental square with opposite side-pairs $(e_1, e_2, e_1, e_2)$:
   - bottom triangle $t_k^{(+)}$ (bounded by $\text{bottom-}e_1, \text{right-}e_2, e_{\text{old}}$) shares $\text{bottom-}e_1$ with top triangle $t_{k+1}^{(A)}$ ($\text{bottom-}e_1, \text{left-}e_2, e_{\text{new}}$),
   - and shares $\text{right-}e_2$ with the **other** top triangle $t_{k+1}^{(B)}$ ($\text{top-}e_1, \text{right-}e_2, e_{\text{new}}$).

   Since $t_{k+1}^{(A)}$ and $t_{k+1}^{(B)}$ carry opposite bendings $\pm b_{k+1}$ (Step (c)), **every** labelling of layer $k+1$ makes one equatorial edge of $B_k$ keep its sign across $B_k$ and forces the other equatorial edge to flip sign. In any non-backtracking (Anosov) move sequence, **exactly one** of $\{e_1, e_2\}$ dies in the immediately following block $B_{k+1}$ while the other lives on. Choosing the sign of $b_{k+1}$ so that the surviving edge keeps its sign guarantees that every edge $e$ keeps a constant sign across layers $k_0+1, \dots, k_1-1$ and flips sign **once and only once**, entering its final layer $k_1$ just before death in $B_{k_1}$. Substituting into $\sum_{i=k_0+1}^{k_1} b_i^{\text{CCW}} \sin\theta_i = 0$ gives identically:
   $$b_{k_1} \sin\theta_{k_1} = \sum_{i = k_0+1}^{k_1-1} b_i \sin\theta_i.$$

### 2B. Direct 4D Cyclic Edge-Star Verification (`verify_step_d_and_closed.py`, `23/23` Edge-Orbits)

Starting purely from the block-free matrix-group dominant eigen-cocycle $u$, we solve $\langle \ell_p, V_T \rangle = h(p)$ for all $2m$ tetrahedra around every edge-orbit of `8` runs (`23` edge-orbits total, zero assumed signs):

| Run $w$ | Edge-orbits checked | Edge lifetimes $m = k_1 - k_0$ | Max $h$-pairing err | Max $\lvert b_{\text{last}}\sin f_{\text{last}} - \sum b_i\sin f_i\rvert$ | Exact Step (d) sign pattern? |
|---|---:|---|---:|---:|---|
| `F` | `1/1` | `[3]` | `3.3e-13` | `3.3e-13` | **ALL PASS** |
| `LF` | `2/2` | `[4, 2]` | `2.4e-12` | `9.6e-13` | **ALL PASS** |
| `LLF` | `3/3` | `[2, 5, 2]` | `1.1e-11` | `5.7e-12` | **ALL PASS** |
| `LLLF` | `4/4` | `[2, 2, 6, 2]` | `3.3e-10` | `1.5e-10` | **ALL PASS** |
| `FFF` | `3/3` | `[3, 3, 3]` | `1.1e-10` | `3.5e-11` | **ALL PASS** |
| `LFLFF` | `5/5` | `[4, 2, 3, 4, 2]` | `4.3e-10` | `3.4e-10` | **ALL PASS** |
| `LR` | `2/2` | `[3, 3]` | `3.3e-11` | `1.5e-11` | **ALL PASS** |
| `LLR` | `3/3` | `[3, 4, 2]` | `1.2e-11` | `9.7e-12` | **ALL PASS** |

---

## 3. Block-Free Matrix-Group Verification of Closed Five-Ticks (`NO_THIRD_BENDING` §2)

From `verify_step_d_and_closed.py` Part 2 (`verify_step_d_run.txt`): the closed odd five-ticks double cover is the hyperbolic Fibonacci manifold $M_5 = F(2, 10) = \langle x_0, \dots, x_9 \mid x_i x_{i+1} = x_{i+2} \pmod{10} \rangle$. Because the single tick $F: (A, B) \mapsto (B, AB)$ is orientation-reversing, $\operatorname{tr}(x_{2k}) = t$ and $\operatorname{tr}(x_{2k+1}) = \bar{t}$ lie on the exact circle $|t - 1| = 1$ ($t = 1 + e^{i\phi}$, giving $\operatorname{tr}([A, B]) = 2\cos(2\phi) + 2\cos(\phi) - 2$). Solving $x_{10} = x_0, x_{11} = x_1$ directly in $\mathrm{SL}_2(\mathbb{C})$ (zero blocks):

- **Exact closed holonomy:** $\phi = 1.762959814715$ rad ($101.010157^\circ$), relation error `5.24e-14`.
- **Exact algebraic commutator trace:** $\operatorname{tr}([A, B]) = -4.236067977500 = -(2 + \sqrt{5})$ (`diff = 2.66e-15`, purely hyperbolic with zero twist!).
- **Direct 10-generator, 10-relation group cohomology:** $\dim Z^1(M_5; \mathbb{R}^{3,1}) = 6$, $\dim B^1 = 4 \implies \mathbf{\dim H^1(M_5; \mathbb{R}^{3,1}) = 2}$ (exact!).
- **Action of $h$ and $T = F^5$ on 4D $H^1(F_2; \mathbb{R}^{3,1})$ at the closed $M_5$ holonomy:**
  - Half-turn $h$ has exact eigenvalues `(+1, +1, -1, -1)`.
  - On the `h = +1` 2D subspace: $T = F^5$ has eigenvalues **`(1.000000, 1.000000)`**, $\operatorname{tr}(T^2) = 2.000000$.
  - On the `h = -1` 2D subspace: $T = F^5$ has eigenvalues **`(40.385441, -0.024761)`**, $\operatorname{tr}(T^2) = \mathbf{1630.984472}$ — matching §2's `40.39, -0.0248 -> 1631.0` completely without blocks.
- **Geometric axis-end period doubling:** Under $h(A, B) = (A^{-1}, B^{-1})$, $(BA) h([A, B]) (BA)^{-1} = +[A, B]$ (`6.1e-16`), so $h$ preserves each end of the axis individually (`proj_dist = 6.1e-16`). By contrast, $F([A, B]) = [B, AB] = [A, B]^{-1}$ **swaps** the two ends $\ell_p^+ \leftrightarrow \ell_p^-$ (`proj_dist = 7.2e-16`)! Consequently, the blocks built from one fixed end $\ell_p^+$ alternate between crossing angles $w_0 = 29.010157^\circ$ and $w_1 = 173.010157^\circ$ (period `2`, so period `10 = T^2`, not `5 = T`), and $\operatorname{tr}((M_{\text{step}}(w_0, w_1) M_{\text{step}}(w_1, w_0))^5) = \mathbf{1630.984472}$ reproduces the block-free value to all printed digits.

---

## 4. Six Real Sharpenings & Unstated Steps Found Across §1–§2

None of the following breaks the theorem of §1 or the 637-run verification of §2, but each should be stated explicitly for a self-contained proof:

1. **Step (a) — Non-orientable bundles (`#F` odd):** Guéritaud–Futer (2006) explicitly treats *orientable* once-punctured torus bundles. Extending to *non-orientable* bundles (the primary table of §1!) requires the 1-sentence descent step: the Epstein–Penner canonical ideal decomposition of the orientable double cover ($w^2$) is unique, hence invariant under the orientation-reversing deck involution, so it descends to positively oriented (up to the deck orientation reversal) ideal tetrahedra on $M$.
2. **Step (b) — Why the vertex height $h(p)$ is canonical despite a 2D parabolic kernel:** For parabolic $C_p \in \mathrm{SO}^+(3,1)$, $\ker(\Lambda(C_p) - I)$ is **2-dimensional** ($\mathrm{span}\{\ell_p, e_\perp\}$), not 1-dimensional; $h(p) = \langle \ell_p, v_p \rangle$ is invariant only because **both** kernel directions are Minkowski-orthogonal to $\ell_p$. Likewise, *"no wall bends $\implies$ the way is none"* requires the cusp orbit $\{g(\ell_p)\}$ to span $\mathbb{R}^{3,1}$ (automatic for every non-elementary holonomy).
3. **Step (b) in §2 (*"Steps (b) to (e) ask nothing of the end"*) — Purely hyperbolic $C$ has rank-2 $(\Lambda(C) - I)$:** On $M_5$ (and any zero-twist closed history), $\operatorname{tr}(C) = -(2+\sqrt{5}) \in \mathbb{R}$, so $\Lambda(C) - I$ has rank `2` (not `4`), and $(\Lambda(C_p) - I) v_p = u(C_p)$ is **not** solvable for a general $u \in Z^1(F_2; V)$. Step (b) nevertheless survives intact by defining the height directly via the eigenvalue projection $h(p) := \langle \ell_p^+, u(C_p) \rangle / (e^{-\ell} - 1)$ (well-defined whenever translation length $\ell \neq 0$, and still obeying $h(g(p)) = h(p) - \langle g\ell_p^+, u(g) \rangle$ identically for every $u \in Z^1(F_2; V)$).
4. **Step (e) — Ruling out $\lambda = 1$ and deriving $\det = \pm 1$:** Preserving the positive cone alone does not force $\lambda > 1$ (e.g., $I_2$ preserves the positive cone). Strict inequality $\lambda > 1$ follows because every ideal dihedral angle lies in $(0, \pi)$, making $1 + \cot(w_{i-1}/2)\cot(w_i/2) > 0$ strictly positive so the period matrix $M$ has strictly positive entries (for $\det = -1$, $\operatorname{tr} = \lambda - 1/\lambda > 0 \implies \lambda > 1$; for orientable $\det = +1$, $a d = 1 + bc > 1 \implies \operatorname{tr} = a + d > 2 \implies \lambda > 1$). And $\det M = (-1)^{\#F} = \pm 1$ follows directly from the `K`-recurrence ($\det M_r = -s_{r+1}/s_r$ telescopes to $(-1)^{\#F}$ around a cycle) or from the symplectic intersection pairing on $H^1_{\text{par}}(F; V)$.
5. **§2 Period doubling and coplanarity check on inverted blocks:** As proved in §3 above, odd turns swap the two axis ends $\ell_p^+ \leftrightarrow \ell_p^-$, which is why the single-end triangulation closes only at $T^2$ (and why one half of $M_5$ already sits at $w_1 = 173.01^\circ$, near $180^\circ$). On the `549/637` closed histories with inverted blocks, the computer-assisted proof also implicitly requires that no block is strictly flat/coplanar ($\det[\ell_0, \ell_1, \ell_2, \ell_3] \neq 0$, so $V_T$ exists and $s_r = \sin(w_r/2) \neq 0$). As §6.2 honestly notes, §2 remains a verified 637-case theorem rather than an all-closed-histories proof.
6. **§1 One-`F` lower bound remark:** On `F, LF, LLF, LLLF`, the two end terms alone satisfy $s \cdot (\text{two end terms}) = 2.000, 4.828, 3.927, 3.082 \ge 2$ — which algebraically reduces to $w_0 \le (\pi + w_F)/2$ (strictly satisfied on all four, with equality $w_0 = w_F = \pi/3$ only on `F`).

---

## 5. Files Created & Custody

- [`EXPECT_M187.md`](./EXPECT_M187.md) — pre-read hostile audit plan committed at `3d48f34f6` before fetching `origin/sm/banking`.
- [`audit_m187_matrix_tau.py`](./audit_m187_matrix_tau.py) & [`audit_m187_run.txt`](./audit_m187_run.txt) — 100% block-free $\mathrm{SL}_2(\mathbb{C}) \to \mathrm{O}^+(3,1)$ Fox-calculus recomputation of $\tau$, $\lambda$, and $h$ across `10` open runs (`6` non-orientable + `4` orientable).
- [`verify_step_d_and_closed.py`](./verify_step_d_and_closed.py) & [`verify_step_d_run.txt`](./verify_step_d_run.txt) — direct 4D Minkowski cyclic edge-star verification of Step (d) across all `23/23` edge-orbits of `8` runs, exact `K`-recurrence cross-check on all `6/6` `{L, F}` runs, and 100% block-free `M_5 = F(2, 10)` verification (`dim H^1 = 2`, `40.385441, -0.024761 -> 1630.984472`).
- [`REPORT_M187.md`](./REPORT_M187.md) — this report.

0 of 19.
