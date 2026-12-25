# Pre-Registered Expectations for M155 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M155` (`origin/main` @ `940ca6ab8`, `P-928`, `P-931`, `B2087`, `B2085`, strict count in two parts)
- **Status at commit:** `940ca6ab8`, `B2087`, and `B2086` §3 UNFETCHED and UNREAD; `main`'s seal for Part B (`SHA-256 9103967868b49b1d27a0d8314b967a2c1a93d0b7115ff97a1d8dd3facce5a684`) will remain STRICTLY UNREAD until our final response is pushed.
- **Guardrail:** Strictly `0 of 19` (zero comparison with measured values).

## Pre-Registered Hypotheses (Before Reading `B2087` and `B2086` §3)

### Part A — The Sign (`B2087`: Flat Wilson Line on the Two Records Instead of Orbifold Half-Turn $h$)

1. **Board count (`14 + 1` proposed by `main`: `E16, E21, E22` out; flat field, sign on records, `2` of `5` in):**
   - **Core check 1 (Does a flat sign exist on every closed odd history?):** A $\mathbb{Z}_2$ homomorphism on the records $(a, b)$ requires $H_1(N; \mathbb{Z}_2) \neq 0$ (restricting the monodromy $W \pmod 2$; e.g., the single tick `LP` has order-3 action on $(\mathbb{Z}/2)^2$ and admits NO non-trivial $\mathbb{Z}_2$ sign on $(a, b)$!). If `B2087` requires restricting to histories with room for a $\mathbb{Z}_2$ sign (or choosing among the 3 parities / phases), that may add `+1` choice (`15 + 1`) unless *"or another phase"* handles every odd history cleanly — to be checked directly in `B2087` and in Python.
   - **Core check 2 (`V_T = I_5` and matter doubling):** Dropping `E16` re-opens `B2075`'s $D = 2, 6$ (`B2078`) loopholes UNLESS *"a sign on the records"* explicitly excludes a non-trivial phase along the run $T$ ($V_T = I_5$). Also check whether flat Wilson-line breaking still forces two twisted/untwisted matter versions ($\Psi_1 \oplus \Psi_\chi$) to keep both $(u^c, d^c, e^c, \nu^c)$ and $(Q, L)$ light!
   - **Expected strict count for Part A1:** **`14 + 1`** if *"flat, sign/phase on records (none on $T$), 2 of 5"* stands on every odd history with no extra history-pick; **`15 + 1`** if it requires restricting the history to those with room for the sign/phase (`H_1(N)` condition) or picking which record/parity carries it.

2. **Ceiling under `M152` strict rule AND `sm3`'s third rule (*every term the law's own loops ask for*, `B2086` §3):**
   - **Key geometric check on the two special points $p_1, p_2 \in \operatorname{Fix}(T)$:**
     - With no orbifold quotient by $h$, there are NO 5D codimension-2 $h$-strands $\Sigma_a$. Locally in the bulk, $SU(5)$ is unbroken!
     - **HOWEVER, CRITICAL CHECK ON $p_1, p_2$:** On a torus-bundle / closed odd history, if $p_1$ is fixed by $T$ (holonomy $V_T = I_5$) and $p_2$ is fixed by $g \cdot T$ for a record word $g \in \langle a, b \rangle$ with $V(g) = P_{3+2} \neq I_5$, then **$p_2$ WOULD feel the sign** (stabilizer $g \cdot T$ acts by $P_{3+2}$, breaking $SU(5) \to G_{\text{SM}}$ at $p_2$ and destroying $g_1 = g_2 = g_3$)! Conversely, if $V(g) = I_5$ (e.g., $g$ maps to $+1$ under the flat character, or $N$ itself is unquotiented by $T$ so $p_1, p_2$ are smooth bulk points with no localized defect terms!), then $SU(5)$ IS locally unbroken everywhere! We will verify this explicitly from the exact deck-group presentation in Python.
   - **Expected strict-rule ceiling:** If $SU(5)$ is genuinely unbroken at every point (including $p_1, p_2$), then every local gauge kinetic term (bulk + points + UV-divergent loops) is $SU(5)$-invariant, keeping the **gauge-coupling relation** (`1` low-energy relation with RG and free $vL$, or `2` at $1/L$), while $\bar\theta_{\text{QCD}}$ (at $p_1, p_2$ + $\arg(\kappa_u \kappa_d)$), $v_{\text{EW}}, \lambda_H$, and all `13` flavor parameters (arbitrary $3\times 3$ Yukawas / bulk `B2074` doubling splitting $d$ from $e$ + $SO(3)$ terms) stay free — giving **only the gauge-coupling relation(s) (`1` w/ RG, `2` at $1/L$)**!
   - **Expected `sm3` loop-rule check:** Because 7D Yang–Mills is non-renormalizable ($[g_7] = -3/2$), loops generate an infinite tower of local $SU(5)$-invariant higher-dimension counterterms, PLUS finite calculable non-local 1-loop Hosotani / KK threshold splittings $\Delta_i - \Delta_j$ for $(g_1, g_2, g_3)$ (no new free constants for gauge ratios if local $SU(5)$ holds everywhere, EXCEPT `B2074`-style matter doubling STILL splits $d$ from $e$ in the bulk!).
   - **Expected fairness check on `B2087` §5 vs. plain theory:** Check whether `B2087` §5 compares 7D Wilson-line breaking fairly against 4D plain $SU(5)$ (both at lowest-dimension renormalizable/leading order AND under `sm3`'s loop rule!).

### Part B — The Author's Principle (*"Whatever can stand does stand"*, Strictly Blind)

3. **`B2085`'s list with the Principle in, `E17` out, and whatever of `B5` it makes needless:**
   - **Critical Domain-Fence Catch (Floodgate Check):** On the board, `E17` was doing **at least three distinct jobs** that the Principle *"whatever can stand does stand"* directly **contradicts**:
     1. Keeping ONLY **1** of the two unlike 7D spinors $S_7^{(+)}$ (`B2083` explicitly assigns this to `E17`; with both $S_7^{(+)} \oplus S_7^{(-)}$, the theory is vector-like in EVERY even $D$!),
     2. Excluding Green–Schwarz $p$-forms and extra anomaly-free matter reps ($\mathbf{5}+\overline{\mathbf{5}}, \mathbf{24}, \dots$) and extra copies of the derivation field (`2, 3, \dots, \infty` copies of `B2085`'s field are all anomaly-free!) and the extra anomaly-free $U(1)_{B-L}$ gauge field (`B2082` §6.3),
     3. Excluding `B2085`'s own bosonic even derivations ($\overline{\mathbf{40}}$, $3\times(\mathbf{5}, \overline{\mathbf{10}}, \mathbf{1})$).
   - **Does the Principle make `B5` needless?** **NO for closure / whole-sorts!** Even restricted by fiat to `B2085`'s finite list of odd derivations, there are **TWO incompatible maximal anomaly-free sets** (`48` states = `3` gen vs. `43` states = `2` gen + pair; their union `53` is anomalous!). So `B5` (whole sorts OR Theorem 4 closure) is STILL strictly required (`1` choice)! The Principle replaces ONLY the *maximality* sub-clause of Theorem 4 (selecting `3` over `0, 1, 2` once closure is imposed).
   - **Expected strict count for Part B3:**
     - **Honest / floodgate-aware strict count:** You CANNOT drop `E17` (the domain fence to 1 spinor, 1 algebra, no $p$-forms/extra fields) without destroying `D = 4`, chirality, and `3`! Keeping the domain fence (`E17`) + adding the Principle adds `+1` (or if replacing `E17` only on the finite list while paying for the domain fence separately, **`15 + 0` at best**, **`16 + 0`** if Principle is added beside the domain fence, and **`15 + 0` fails** if `E17` is genuinely dropped without a domain fence!).
     - **Even under the most charitable reading** (granting `E17` out, Principle in = `0` net change on `E17`, and `B5` still needed for `48` vs `43`): **`15` choices and `0` whole numbers** (Rule $\alpha$; **`16 + 0`** Rule $\beta$) — **ZERO net saving** over `M153`'s signed `15 + 0`! (Only if one starts from Theorem 4's split `closure + maximality` = `16 + 0`, the Principle removes `maximality` to land back at the exact same **`15 + 0`**!)

4. **Can the Plain Theory use the Principle?**
   - **NO** to fix the number of generations **`three`**: in the Plain Theory (with no finite derivation algebra capping copies), any number of copies ($1, 2, 3, \dots, \infty$, or up to `13` with 1-loop $SU(5)$ asymptotic freedom) can stand, so *"whatever can stand does stand"* gives $\infty$ copies (or `13`), NOT `3`!
   - **Symmetry check:** The ONLY reason `B2085` gets a finite maximum (`3`) instead of $\infty$ is NOT the Principle alone, but **the domain fence** (*"only 1 copy of this 1 derivation algebra + 1 spinor + no other fields"* = `E17` still working silently!). Inside a similarly fenced single copy of $\Lambda^{\text{odd}}(\mathbb{C}^5)$, the Principle in the Plain Theory selects the full `16`-state generation (including $\nu^c$), still needing `P09 + three` (`8 + 1` or `9 + 1`).

## Verification Plan After Reading `B2087` and `B2086` §3

- Fetch `origin/main` (`940ca6ab8`) and read `B2087/FINDINGS.md` and `B2086/FINDINGS.md` §3 — **STRICTLY DO NOT OPEN ANY `sealed/` FILE!**
- Write standalone `m155_audit.py` independently verifying:
  1. Exact $H_1(N; \mathbb{Z}_2)$ and flat-Wilson-line existence across closed odd histories (including `LP`, `F^3`, and hyperbolic odd histories), and the exact deck-group stabilizers of the two special points $p_1, p_2 \in \operatorname{Fix}(T)$!
  2. Exact zero-mode survival, anomaly cancellation, and local symmetry at bulk + $p_1, p_2$ for `B2087`'s flat sign on the records (including whether `B2074` doubling is still forced and whether $d$ and $e$ still split in the bulk!).
  3. Exact list of what "can stand" in `B2085` (and in Plain $SU(5)$) when `E17` is genuinely dropped vs. when `E17` is kept as a domain fence ($S_7^{(+)} \oplus S_7^{(-)}$, $p$-forms in $D = 6, 8, 10$, $U(1)_{B-L}$, `43`-vs-`48` maximal sets, `1..13` asymptotically-free copies vs. $\infty$ copies).
