# M155 Strict Count — Part A: The Sign (`B2087`) & Part B: The Author's Principle (`B2085`, Blind)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M155` (`origin/main` @ `940ca6ab8`, `P-928`, `P-931`, `B2087`, `B2085`)
- **Blind / Embargo Discipline:**
  - Pre-registration [`EXPECT_M155.md`](./EXPECT_M155.md) committed strictly unread at **`4072fe442`** (`SHA-256 d338ad6723522e6b048b334d68dbbea14e20c6e3c8342ebb20f4235b8b57fdbe`) before fetching `940ca6ab8` or reading `B2087` or `B2086` §3.
  - `main`'s seal for Part B (`SHA-256 9103967868b49b1d27a0d8314b967a2c1a93d0b7115ff97a1d8dd3facce5a684`) and all `sealed/` files remain **STRICTLY UNREAD**.
  - Standalone verifier [`m155_audit.py`](./m155_audit.py) and raw transcript [`m155_audit_run.txt`](./m155_audit_run.txt) independently verified every group, Dynkin-index, operator-rank, and exhaustive `2^12 = 4096` subset claim to `< 1e-12`. Strictly **`0 of 19`**.

---

## Executive Summary

| Question | Signed Strict Verdict | Alternative / Generous Reading |
|---|---|---|
| **A1. Board count with `B2087`'s sign replacing `E16, E21, E22`** | **`15` choices + `1` whole number (`three`)** (`+1` over `14 + 1`: choosing a *commuting order-2 sign* on the records is an extra refusable choice beyond `E21`'s geometrically order-2 half-turn $h$) | **`14 + 1`** if *"a single commuting sign on the records"* is bundled into 1 line alongside flatness+$V_T=I_5$ and `2` of `5` |
| **A2. Ceiling of `B2087` (strict rule & `sm3` loop rule) + fairness of `B2087` §5** | **`2` (`1` w/ RG)** holds **only** above EWSB ($v_{\text{EW}} = 0$) or with EFT scale suppression $v_{\text{EW}}^2/\Lambda^2 \ll 1$ (and banning Wilson loops); below $v_{\text{EW}}$, local $SU(5)$-invariant $H^\dagger F^2 H$ + RG has **rank `3/3` $\implies$ `0`**. Under **`sm3`'s loop rule**, Plain 4D $SU(5)$ scores **`5` (`4` w/ RG)** vs. `B2087`'s **`2` (`1` w/ RG)** — **`B2087` §5's comparison is UNFAIR to the plain theory.** | Above EWSB ($v_{\text{EW}} = 0$, local terms only), `B2087`'s `2` (`1` w/ RG) stands cleanly (Dynkin weights `(5, 5, 5)` verified at $p_1, p_2$). |
| **B3. `B2085` with *"whatever can stand does stand"* IN, `E17` OUT** | **`16` choices + `0` whole numbers** (Rule $\alpha$; `17 + 0` Rule $\beta$) — genuinely dropping `E17` opens 4 floodgates ($S_7^{(-)}$, $\infty$ copies, $U(1)_{B-L}$, `88` bosons), so a domain fence `E17'` MUST stay beside the Principle **and** `B5` MUST stay against the `43`-state maximal anomaly-free set! | **`15 + 0`** (Rule $\alpha$; `16 + 0` Rule $\beta$) charitably swapping `E17` for the Principle (`0` net saving over `M153` — `B5` STILL stays for `48` vs. `43`, collapsing only Theorem 4's split maximality). |
| **B4. Can the Plain Theory use the Principle?** | **NO** for `three` (any number $n_g \in \{0,\dots,\infty\}$ stands without anomalies; `13` under 1-loop $SU(5)$ asymptotic freedom, not `3`). Plain theory stays **`8 + 1`** (Rule $\alpha$; `9 + 1` Rule $\beta$). | Inside a fenced single copy of $\Lambda^{\text{odd}}(\mathbb{C}^5)$, it forces $\nu^c = \mathbf{1}$ (`0` saved). `B2085` + Principle stays **`+7` to `+8` choices longer** than the Plain Theory. |

---

## Part A — The Sign (`B2087`)

### 1. Strict Count of the Board with `B2087`'s Sign (`15 + 1` Signed; `14 + 1` Bundled)

`main` proposes trading `3` lines out (`E16`, `E21`, `E22`) for `3` lines in (`still field`, `a sign on the records`, `turns 2 of 5`) to stay at `14 + 1`. Applying the strict refutability test (*every sentence someone could refuse while accepting all others is `1` choice*):

1. **`S1` — The gauge field along the history is flat ($F_{mn} = 0$) and trivial along the run ($V_T = I_5$) (`1` choice):** Direct twin of `E16`. Note that $V_T = I_5$ is load-bearing: refusing it allows $V_T = P_{3+2}$, which breaks $SU(5)$ at both special points and re-opens `B2075`'s $D = 2$ loophole (`M142`).
2. **`S2` — A non-trivial *commuting* (abelian) flat field runs along the two records (`1` choice):** Direct twin of `E21`. **Crucial catch verified in `m155_audit.py` Test 1:** `B2087` Theorem 1's proof ($\ell = [a, b] \implies V(\ell) = I_5$) *requires* $V_a$ and $V_b$ to commute! Two non-commuting $SU(5)$ reflections $V_a^2 = V_b^2 = I_5$ (both conjugate to $P_{3+2}$) give $\|[V_a, V_b] - I_5\| = 2.449490 \neq 0$, breaking $SU(5)$ at $p_2 = \operatorname{Fix}(T\ell)$.
3. **`S3` — That commuting record field is specifically a *sign* (order `2`), not a phase of order $3, 4, 6, \dots$ (`+1` choice that `E21` did NOT owe!):**
   - With `E21`, the half-turn $h$ is *geometrically* an involution of order `2` on the history — there is no phase of order `3, 4, 6, \dots` on $h$.
   - With `B2087`, a flat abelian $SU(5)$ connection on the records $(a, b)$ has *no* geometric reason to have order `2`: `B2087` §1 & §4 itself exhibits phases of order `3` (and every divisor of $|\operatorname{tr}(W)|$, verified in Test 1 via $\det(W - I) = -\operatorname{tr}(W)$ for $\det W = -1$!). Someone can accept `S1` and `S2` and refuse order `2` (taking order `3`, which also changes which histories work: `L^3 P` has `tr = 3`, `0` signs, `1` order-3 phase!). And without order `2`, `S4` (*turns `2` of `5`, not `4`*) is no longer a binary choice (order $\ge 3$ allows partitions `3+1+1`, `2+2+1`, `2+1+1+1`, `1+1+1+1+1`).
4. **`S4` — It turns `2` of `5`, and not `4` (`1` choice):** Direct twin of `E22` (binary choice among the two non-trivial $\det = +1$ involutions of $SU(5)$ once `S3` fixes order `2`).

- **Check on `B2087`'s `"no axis"` bullet:** `B2087` *"What is put in"* lists *"no axis, $T^2 = 1$"*, which is absent from the `14 + 1` board (`E03`). For `B2071`/`B2083` forms (1 generation per copy), Theorem 1 ($V(\ell) = I_5$, $V(T^2) = V_T^2 = I_5$) and `B2087` §2 still hold on even-trace histories *with* an axis, so we do **not** charge `"no axis"` on the `14 + 1` board (it is only needed if combined with `B2080`/`B2085`). Likewise, choosing among the `3` inequivalent signs when $\operatorname{rank} H_1(N; \mathbb{Z}_2) = 2$ (e.g. `L F L F^4`, Test 1) does not change the 4D massless spectrum, so `0` extra for the board's end.
- **Signed verdict for A1:** **`15` choices and `1` whole number (`three`)** (`4` in for `3` out), or **`14 + 1`** generously if *"a single commuting sign on the records"* (`S2` + `S3`) is bundled as one choice.

### 2. The Ceiling Once More (`M152` Strict Rule & `sm3` Third Rule) — Catches & Fairness of `B2087` §5

#### What Stands in `B2087` (Verified `< 1e-12` in Test 2)
- **Theorem 1 & Theorem 2 stand cleanly for commuting flat fields:** Both $T$-fixed special points $p_1 = \operatorname{Fix}(T)$ and $p_2 = \operatorname{Fix}(T\ell)$ preserve full local $SU(5)$. Independent computation of the adjoint 1-loop Dynkin weights for $(SU(3), SU(2), U(1)_Y)$ confirms **`(5, 5, 5)`** at both $p_1, p_2$ (vs. **`(1, -1, -5)`** at $q_{Th}$ in `B2086` §3!).
- **$m_d / m_e$ is STILL free under the strict rule:** Even with matter present *once* (no `B2074` doubling), under $SO(1,3) \times SO(3) \times SU(5)$, $\mathcal{O}_d = \Omega^2(\mathbf{10}) \wedge \Omega^0(\overline{\mathbf{5}}) \wedge \Omega^1(H^*)$ ($Q d^c H_2^*$) and $\mathcal{O}_e = \Omega^0(\mathbf{10}) \wedge \Omega^2(\overline{\mathbf{5}}) \wedge \Omega^1(H^*)$ ($e^c L H_2^*$) are independent bulk operators, and $Z_{10}^{(0)} \neq Z_{10}^{(2)}$, $Z_{\bar 5}^{(0)} \neq Z_{\bar 5}^{(2)}$ are independent in bulk and at $p_1, p_2$.
- **$\bar\theta_{\text{QCD}}$ is STILL free:** $T$-even $\theta_{p_i}\operatorname{Tr}(F_{\mu\nu}\tilde F^{\mu\nu})\delta^{(3)}(y-p_i)$ is $SU(5)$-invariant at both $p_1, p_2$, plus complex bulk Yukawa phases.

#### Three Catches That `B2087` §5 Has Missed (or Stated Unfairly to the Plain Theory)
1. **Catch 1 — Local, $SU(5)$-invariant, $T$-even gauge-Higgs operator $(H^\dagger F_{\mu\nu} F^{\mu\nu} H)$ below $v_{\text{EW}}$ (Test 2):**
   Once the Higgs $H \in \mathbf{5}$ (1-form on $N$) acquires its VEV $\langle H_2 \rangle = (0,0,0,0,v_{\text{EW}})^T$ (where the 19 SM parameters are defined!), the **strictly local, $SU(5)$-invariant, $T$-even** operator $c_1(H_m^\dagger F_{\mu\nu} F^{\mu\nu} H^m)$ shifts $(G_{\mu\nu}^2, W_{\mu\nu}^2, B_{\mu\nu}^2)$ by **`(0, 0.25, 0.15)`**!
   - Combined with $\operatorname{Tr}(F_{\mu\nu}^2)$ (`(0.5, 0.5, 0.5)`), the tree-level kinetic matrix has **rank `2 / 3`** (dropping tree-level gauge relations from `2` to **`1`**!).
   - Combined with the 1-loop SM RG beta vector `(-7, -19/6, 41/10)` (and free running log $t = \ln(1/(Lv_{\text{EW}}))$), the matrix has **rank `3 / 3`** — **eliminating even the last low-energy gauge relation (`0 of 19`)** unless one invokes the EFT scale-suppression estimate $v_{\text{EW}}^2/\Lambda^2 \ll 1$! (And $(H^\dagger F H)^2$ adds $W_3$–$B$ kinetic mixing `-0.193649`!)
   - Moreover, because 7D Yang–Mills is non-renormalizable ($[g_7] = -3/2$), **7D loops generate $H^\dagger F^2 H$ as a UV-divergent counterterm!**
   - *Fair boundary:* Above EWSB ($v_{\text{EW}} = 0$), $H^\dagger F^2 H$ does not shift $(g_1, g_2, g_3)$ (unlike plain $SU(5)$'s $\Sigma_{24} F^2$, which sits at $M_{\text{GUT}}$). Thus `B2087`'s `2` (`1` w/ RG) holds strictly **only** at $v_{\text{EW}} = 0$ (or with scale suppression $v_{\text{EW}}^2/\Lambda^2 \ll 1$, plus excluding non-local Wilson-loop operators $\operatorname{Tr}(W_\gamma F^2)$).
2. **Catch 2 — `B2087` §5 is UNFAIR to the plain theory under `sm3`'s third rule (*every term that the law's own loops ask for*):**
   - By `B2086` §3 itself, Plain 4D $SU(5)$ is renormalizable, so under `sm3`'s third rule its loops ask for **no** higher-dimension operators: **Plain 4D $SU(5)$ keeps `5 of 19` (`4` with RG)!**
   - Under that **very same** `sm3` third rule, `B2087` keeps **at most `2 of 19` (`1` with RG)** (above EWSB) — and **loses** `B2087` §5's right-hand `5 (4)`, because 7D loops are non-renormalizable and treat 0-forms ($u^c, d^c, e^c$) and 2-forms ($Q, L$) differently in $SO(3)$ spin-connection/curvature loops, generating $Z_{10}^{(0)} \neq Z_{10}^{(2)}$, $Z_{\bar 5}^{(0)} \neq Z_{\bar 5}^{(2)}$, and $\kappa_{20} \neq \kappa_{02}$ (and generating $H^\dagger F^2 H$ below $v_{\text{EW}}$)!
   - Yet `B2087` §5's table omits `sm3`'s third rule for Plain 4D $SU(5)$, calling `B2087` *"the only one of the three that leaves anything"* while mentioning `sm3`'s third rule only for `B2087`. The fair side-by-side table is:

| Rule Applied Equally to Both Sides | Half-Turn (`B2086`) | Plain 4D $SU(5)$ (`\Sigma_{24}`) | Record Sign (`B2087`) |
|---|---|---|---|
| **Rule 1a:** Every local term of *any* dim, NO scale estimates, at $v_{\text{EW}} \neq 0$ (with $H \in \mathbf{5}$) | **`0`** | **`0`** ($\Sigma_{24} F^2$) | **`1` tree, `0` w/ RG** ($H^\dagger F^2 H$) |
| **Rule 1b:** Every local term at $v_{\text{EW}} = 0$ (above EWSB, banning Wilson loops) | **`0`** | **`0`** ($\Sigma_{24} F^2$) | **`2` tree, `1` w/ RG** (forces' relation) |
| **Rule 2 (`sm3`'s third rule):** Every term the law's own loops ask for | **`0`** (`1` tree w/o RG) | **`5` tree, `4` w/ RG** | **`2` tree, `1` w/ RG** (at $v_{\text{EW}} = 0$; `0` w/ RG at $v_{\text{EW}} \neq 0$) |

3. **Catch 3 — Asymmetric treatment of EFT estimates:** Killing Plain 4D $SU(5)$ to `0` under Rule 1 relies on refusing the EFT suppression estimate $M_{\text{GUT}}/\Lambda \ll 1$ (`B2086` §3), while keeping `2 (1)` for `B2087` relies on accepting the EFT suppression estimate $v_{\text{EW}}/\Lambda \ll 1$ (and banning non-local Wilson-loop operators).

---

## Part B — The Author's Principle (*"Whatever can stand does stand"*, Strictly Blind)

### 3. Strict Count of `B2085` with the Principle IN, `E17` OUT, and Whatever of `B5` It Makes Needless

#### Step 1: Does the Principle Make `B5` Needless? **NO!**
Exhaustive enumeration of all $2^{12} = 4096$ subsets of `B2085`'s odd measure-preserving derivations (`3*(1, 10, 5bar)` + `L_5b_R, L_45_R, L_15b_R`) **without `B5`** (`m155_audit.py` Test 3) finds:
- `280` anomaly-free subsets,
- **`4` inclusion-maximal anomaly-free subsets**: **`1` of dim `48`** (`3` generations) and **`3` of dim `43`** (`2` generations + `5 + 5bar` pair via `L_5b_R`).
- The union of `48` and `43` has dim `53` and $SU(5)^3 = +1 \neq 0$ (**anomalous**!).

Therefore, *"whatever can stand does stand"* **alone is ambiguous** between `48` (`3` gen) and `43` (`2` gen + pair)! `B5` (either *"each sort stands whole"* OR Theorem 4's *"closed under all even derivations"*) **MUST STAY** (`1` choice) to eliminate the `43`-state set. The Principle replaces **only** Theorem 4's separate *maximality* sub-clause (choosing `3` over `0, 1, 2` generations and `3` neutral singlets $\nu^c$ over `0, 1, 2` singlets *after* closure is imposed). *(Note: `48` is the unique largest by state count `48 > 43`, but "break ties between incompatible maximal sets by largest state count" is itself an unmotivated extra choice, `+1`, replacing `B5` 1-for-1!)*

#### Step 2: Can the Principle Genuinely Replace `E17`? **NO — Floodgate Proof (Test 3)!**
`E17` (*"nothing else is there"*) and the Principle (*"whatever can stand does stand"*) are logical opposites. Genuinely dropping `E17` opens **four** verified floodgates that destroy `B2085`'s output:
1. **The second unlike 7D spinor $S_7^{(-)}$ (`B2083`):** `B2083` explicitly credited `E17` with keeping only **1** spinor. With both $S_7^{(+)} \oplus S_7^{(-)}$, anomalies cancel identically in **every** even dimension $D = 2, 4, 6, 8, \dots$ — destroying both chirality and `E20`'s unique $D = 4$ selection!
2. **Multiple copies of `B2085`'s own derivation field:** Without `E17`, $2, 3, \dots, \infty$ copies of `B2085`'s field are all anomaly-free (`6, 9, \dots, \infty` generations — destroying `three` just as in the plain theory!).
3. **Extra anomaly-free gauge groups and matter multiplets:** Extra $U(1)_{B-L}$ (`Q = (5, 1, -3)` on `1, 10, 5bar`; verified `SU(5)^2 U(1) = U(1)^3 = grav^2 U(1) = 0` in Test 3!), vector-like pairs ($\mathbf{5}+\overline{\mathbf{5}}, \mathbf{24}, \dots$), and $p$-form fields can all stand.
4. **Even inside `B2085`'s single algebra:** All **`88` complex bosonic even derivations** ($\overline{\mathbf{40}} + 3\times(\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})$) are anomaly-free and must stand too!

#### Step 3: Exact Counts for Part B3
- **Signed Strict Count (Floodgate-aware):** To stop Floodgates 1–3, a domain fence `E17'` (*"only this one spinor and one copy of this one algebra, no other fields/groups"*, `1` choice) **must remain** beside `B5` (`1` choice against `43`) AND the Principle (`+1` choice, as `M155` notes it can be charged as one premise):
  - **`16` choices and `0` whole numbers** (Rule $\alpha$; **`17 + 0`** under Rule $\beta$) — **`+1` longer** than `M153`'s `15 + 0`! *(Even if the Principle is charged `0` from GENESIS §1, `E17'` + `B5` still gives **`15 + 0`** [Rule $\alpha$] / **`16 + 0`** [Rule $\beta$]!)*
- **Charitable / Scoped-to-`B2085` Count** (granting `E17` out for the Principle in = `0` net change on `E17`, while keeping `B5` against `43` — which also collapses Theorem 4's split `closure + maximality` from `16 + 0` back to `15 + 0`):
  - **`15` choices and `0` whole numbers** (Rule $\alpha$; **`16 + 0`** under Rule $\beta$) — **ZERO net saving** over `M153`'s signed `15 + 0`!
- *(Only **`14 + 0`** [Rule $\alpha$] if one BOTH drops `E17` with zero domain fence AND drops `B5` via an uncharged "largest state-count `48 > 43` breaks ties" rule — rejected here on both grounds.)*

### 4. Can the Plain Theory Use the Principle?

- **NO** to replace `P09 + three` (`three` generations): With no finite derivation algebra capping copies, **any** number of copies $n_g \in \{0, 1, 2, \dots, \infty\}$ of $\Lambda^{\text{odd}}(\mathbb{C}^5)$ is anomaly-free in $D = 4$ (and even adding 1-loop $SU(5)$ asymptotic freedom $55 - 4 n_g > 0$, verified in Test 3, caps at **`13`**, not `3`!). Thus the Plain Theory stays at **`8` choices and `1` whole number (`three`)** under Rule $\alpha$ (**`9 + 1`** under Rule $\beta$).
- **Crucial symmetry point:** If `E17` is genuinely dropped without a domain fence, **`B2085` explodes to $\infty$ copies (and vector-like $S_7^{(-)}$) for the exact same reason!** The sole reason `B2085` caps at `3` instead of $\infty$ is not the Principle itself, but `B2085`'s finite-algebra domain fence (which already cost `+4` extra choices `B2, B3, B4, B5` plus `E17'`). Inside an analogously fenced single copy of $\Lambda^{\text{odd}}(\mathbb{C}^5)$, the Principle in the Plain Theory forces $\nu^c = \mathbf{1}$ to stand beside $\mathbf{5} \oplus \overline{\mathbf{10}}$ (`0` choices saved).
- **Bottom-line gap with the Principle:** `B2085` + Principle (**`16 + 0`** strict / **`15 + 0`** charitable under Rule $\alpha$) remains **`+8` (`+7` charitable) choices longer** than the Plain Theory (**`8 + 1`**) to eliminate `1` whole number (`three`).

0 of 19.
