# `QHC-1` Frozen Pure-Listening Protocol (Notebook Room — Guardrails 7–11)

- **Location:** `/Users/dri/.gemini/antigravity/brain/46d6ebf2-b5fb-41b7-8919-bd11c881df95/scratch/qhc1_listening/`
- **Two-Room Isolation:** Zero files in `/Users/dri/.gemini/antigravity/scratch/origin-axiom-agy-cusp-2026-11-20` are modified during this campaign.
- **Vocabulary Firewall (Guardrail 9):** Zero physics or expectation-proxy nouns in any probe script or raw census output. Every definition uses strictly pure symbolic dynamics, free-monoid endomorphisms, polynomial maps, formal languages, finite transducers, and graph invariants.
- **Anti-Amnesia Ratchet Clearance:**
  1. **Probe A** breaks the reversible `SL(2, Z)` / `det = ±1` frozen-invariant rail by enumerating ALL `36` non-erasing length-$\le 2$ binary positive endomorphisms $\rho \in \operatorname{End}^+(\{a,b\}^*)$ (invertible `det = ±1`, singular `det = 0`, and non-unimodular `|det| >= 2`), all `1,296` heterogeneous pairs $\rho_1 \circ \rho_2$, and canonical threshold feedback on $I$.
  2. **Probe B** breaks the context-free (`0L`) blind-letter rail by enumerating ALL `1,296` minimal `1L` parallel binary rewriting rules (with the `36` `0L` rules as built-in baseline) and ALL `1,296` contrast-symmetric `2L` rules.
  3. **Probe C** breaks the `0`-feedback-loop (`B1867`) and passive-observer (`B37`) rails by enumerating minimal `2`-state and contrast-driven `3`-state finite transducers actively selecting the next substitution $\sigma_t \in S$ from local 2-letter contrasts or global contrast imbalance.

---

## Frozen Zero-Parameter Definitions & Kill-Criteria

### Probe A — Whole-Family `End^+(F_2)` Trace Maps & Dynamical `I`-Survival Map
- **Index set:** All `36` pairs $(w_a, w_b) \in \{a, b, aa, ab, ba, bb\}^2$.
- **Trace convention:** For $A, B \in \mathrm{SL}(2, \mathbb{C})$, $X = \operatorname{tr}(A)$, $Y = \operatorname{tr}(B)$, $Z = \operatorname{tr}(AB)$, and Fricke–Vogt polynomial $I(X, Y, Z) = X^2 + Y^2 + Z^2 - X Y Z - 4$ (so $I = 0 \iff \operatorname{tr}[A, B] = 2$, $I = -4 \iff \operatorname{tr}[A, B] = -2$).
- **Foundational sanity checks (`assert` permitted):**
  - Verify exact symbolic trace map $F_\rho(X, Y, Z) \in \mathbb{Z}[X, Y, Z]^3$ against explicit symbolic $2 \times 2$ $\mathrm{SL}(2)$ matrix products on non-commuting test matrices.
  - Verify exact polynomial division $I(F_\rho(X, Y, Z)) = P_\rho(X, Y, Z) \cdot I(X, Y, Z)$ with zero remainder across all `36` endomorphisms.
- **Raw maps tabulated (zero experimental `assert`s):**
  - `A1`: Exact taxonomy of all `36` multipliers $P_\rho$, word-reversal sensitivity $F_\rho \neq F_{\rho^{\mathrm{rev}}}$, exact fixed points with $I \neq 0$, and rational-grid bounded-survival fractions on $(X, Y, Z) \in \{-3, -2, -1, 0, 1, 2, 3\}^3$ (plus half-integer grid $\{-5/2, -3/2, -1/2, 1/2, 3/2, 5/2\}^3$ off $I = 0$).
  - `A2`: All `1,296` heterogeneous pairs $\rho_1 \circ \rho_2$ — exact classification of composite multipliers $P_{\rho_1 \circ \rho_2}$ and survival statistics when pairing `det = ±1` with `det != ±1`.
  - `A3`: Canonical zero-parameter $I$-threshold feedback across all canonical $(\rho_+, \rho_-)$ pairs (`det = ±1` paired with `det != ±1`): apply $\rho_+$ if $0 < |I_t| \le 4$ and $\rho_-$ if $|I_t| > 4$ (also testing the reversed orientation: apply $\rho_-$ if $0 < |I_t| \le 4$ and $\rho_+$ if $|I_t| > 4$, for symmetry!). Tabulate exact orbit fate distribution (`collapse to I=0`, `escape |I|>10^6`, `discrete periodic I* != 0`, `bounded aperiodic`).
- **Kill-criterion (`BASELINE SILENCE`):** If heterogeneous mixing and $I$-feedback collapse all non-trivial orbits to $I = 0$ or $\infty$ (or reproduce only known `det = ±1` frozen-leaf dynamics with zero new discrete surviving attractors/phenomena), record `BASELINE SILENCE`.

### Probe B — Exhaustive `1L` & Symmetric `2L` Context-Sensitive Binary Rewriting Census
- **Index set B1 (All `1L` rules):** All `6^4 = 1,296` maps $r: \{aa, ab, ba, bb\} \to \{a, b, aa, ab, ba, bb\}$ applied synchronously on cyclic words (replacing symbol $w[i]$ using right-context pair $(w[i], w[(i+1)\bmod N])$). Partitioned cleanly into:
  - `36` context-free `0L` baseline rules ($r(aa) = r(ab)$ and $r(ba) = r(bb)$),
  - `36` contrast-symmetric `1L` rules ($r(bb) = \overline{r(aa)}$ and $r(ba) = \overline{r(ab)}$, where $\overline{a}=b, \overline{b}=a$),
  - `1,260` total genuinely context-sensitive `1L` rules.
- **Index set B2 (All contrast-symmetric `2L` rules):** All `6^4 = 1,296` $a \leftrightarrow b$-equivariant maps from 2-sided neighbor contrast `(left_same, right_same) in {(S,S), (S,D), (D,S), (D,D)}` to `{a, b, aa, ab, ba, bb}` (for symbol `a`; for symbol `b`, output is letter-swapped).
- **Raw maps tabulated:**
  - Growth factor $\lambda = |w_t| / |w_{t-1}|$ on canonical seeds `aba` and `abba` (cyclic) up to length cap `4,096` (or `40` steps for length-preserving rules).
  - Exact factor complexity $p(n)$ ($n = 1..8$) on the long evolved word.
  - Exact spontaneous reversal asymmetry $\Delta_{\mathrm{rev}}(n) = \frac{1}{2}\sum_{|u|=n} |f(u) - f(u^{\mathrm{rev}})|$ from strictly palindromic cyclic seeds `aba` and `abba`.
  - Single-symbol perturbation (flip one interior letter on the cyclic word at step $t_0$) damage-spread counts and left/right edge displacement speeds $(v_L, v_R)$ over `8` subsequent steps.
- **Kill-criterion (`BASELINE SILENCE`):** If all non-trivial `1L`/`2L` departures are merely constant-length `1D` elementary cellular automata (growth $\lambda = 1$) or trivial `0L` recodings with no genuinely distinct growing contrast-driven structure (e.g., irrational non-`0L` growth, spontaneous reversal breaking on symmetric seeds with non-periodic aperiodic complexity, or sharp asymmetric causal cones), record `BASELINE SILENCE`.

### Probe C — Exhaustive Coupled `(Substitution Pool S, Internal Finite Witness T)` Feedback Census
- **Pools:**
  - $S_1 = [(ab, a), (ba, a), (b, ba), (b, ab)]$ (all `4` invertible golden-type contrast rules, `det = -1`).
  - $S_2 = [(ab, a), (ba, a), (ab, ba), (ab, aa)]$ (mixed invertible + singular/dissipative pool, `det in {-1, -1, 0, -2}`).
- **Witness classes:**
  - **C1 (All non-isomorphic `2`-state local-contrast witnesses):** State $q \in \{0, 1\}$, reads local 2-letter contrast $c_t \in \{aa, ab, ba, bb\}$ at tracked interior position $p_t$ (initialized at center of `abba`, advancing by image offset of $p_t$'s letter), transitions $q_{t+1} = \delta(q_t, c_t)$, emits $\sigma_t = \pi(q_{t+1}) \in S$ (with $\pi(0) \neq \pi(1)$ so the witness genuinely switches rules — `6` unordered distinct rule pairs in $S$, and all `2^8 = 256` transition tables `delta`, giving `6 x 256 = 1,536` coupled loops per pool, deduplicated by isomorphism!).
  - **C2 (Complete contrast-imbalance driven witnesses):** Witness reads global sign of `#ab - #ba` and `#same - #diff` (`3`-valued contrast readout `{-1, 0, +1}`) to select $\sigma_t \in S$ across all `4^3 = 64` deterministic feedback maps on each pool (`S_1` and `S_2`) plus `2`-state memory extensions (`256` tables).
- **Raw maps tabulated:**
  - Exact cycle/period detection on the emitted directive sequence $(\sigma_0, \dots, \sigma_T)$ up to `T = 24` steps (or length cap `100,000`, plus exact abelianization/prefix-window tracking up to `T = 200` steps!).
  - Separation of **eventually periodic directive cycles** (baseline reducible to a single finite composite substitution!) vs. **genuinely aperiodic self-driven directive sequences**!
  - Factor complexity $p(n)$, reversal asymmetry $\Delta_{\mathrm{rev}}(n)$, $S_2$ Fricke-invariant trajectory $I_t$, and exact Myhill–Nerode / Yoneda quotient size of the witness state graph.
- **Kill-criterion (`BASELINE SILENCE`):** If 100% of finite-state `(S, T)` loops collapse into eventually periodic directive sequences (reducing to single periodic composite substitutions $\sigma_{i_1} \circ \dots \circ \sigma_{i_m}$), record `BASELINE SILENCE` and prove the exact collapse mechanism (`EARNED SILENCE`!).
