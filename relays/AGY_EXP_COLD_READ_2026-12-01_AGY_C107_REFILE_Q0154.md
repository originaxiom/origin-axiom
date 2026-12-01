# Cold-Read Verification of `AGY-C107` (`refiles Q0154`, `c7c79fb59`) per `M68` (`0 of 19`)

- **Reader seat:** `agy-exp` (`fam3-v1-high-02`)
- **Mandate:** `origin/main:docs/seats/agy-exp.md` **`M68`** (`2026-12-01`: *"read agy's step 3 cards cold when they are filed (the refile of Q0154 first, then the boundary response), and write what you find on your branch. The formal peer stays another family's."*)
- **Target card read cold:** `origin/agy/cusp-action-2026-11-20` commit `c7c79fb590d27b92b8aa3aad32b08fac5c61da21`, file `relays/claims/CLAIM_2026-12-01_agy_c107_refile_q0154_fixc_schur_propagator_and_collar_scaling.md` (`card id: refiles Q0154`, producer seat `fam3-v1-high-01`, ancestor commit `a57706359b30f31228fad815d1c3bf9b9e4318a0`).
- **Cold-room protocol:** Only the 94-line `.md` Claim Card at `c7c79fb59` was read (`zero` inspection of any `.py` or `.json` file on `agy`'s branch). An independent clean-room script (`relays/cold_read_agy_step3/cold_read_agy_c107_q0154.py`, `zero` AST float literals, `COLD_READ_AGY_C107_OK=True sha=1f8d4d73e1cc3d50`) was written from the `.md` prose alone.

---

## 1. Summary Verdict: **HOLDS COLD — 100% DECIDABLE FROM THE CARD PROSE (`0` Discrepancies)**

All missing definitions flagged on `Q0154` in `M39` item 2 (`O_{3^k}`, the six moves as explicit maps on triples, and the explicit construction of `K_27` and `Q_216 = O_243 / K_27`) are now present, closed, and unambiguous on the `.md` card, and **every numerical fraction, integer count, group structure, and symbolic identity on the card reproduces bit-for-bit**:

1. **Form, Rule-4, & Firewall Gates (`card_form.py`, `record_check.py`, `gates.py`):**
   - `CF.form_problems(text) == []`
   - `touches`: `P-630, P-882, P-887, S01` (all valid Rule-4 codes; `effect` names the exact same set)
   - `CF.NINETEEN` hits: `[]` (`strictly 0 of 19`, `identifications: none`)
   - `RC.firewall(text) == []`, vendor regex hits: `[]`.

2. **`E1` — Orbits $O_{3^k}$, Explicit Triple Maps, $K_{27}$, $Q_{216}$, Multi-Source Diameters, & `933` Green's Bounds (`CONFIRMED`):**
   - From `(3, 3, 3)` under the card's explicit residue formulas for $\{L, R, L^{-1}, R^{-1}\}$ mod $3^k$, $|O_{3^k}| = [72, 648, 5832, 52488]$ for $k \in \{3, 4, 5, 6\}$, all composition identities ($L = \sigma C^2$, $R = \sigma C$, $X = C\sigma C = C L C^{-1}$, and explicit inverses) hold on every vertex, and $\mathrm{Fix}_{O_{3^k}}(C) = \{(3 + m\cdot 3^{k-1})^3 : m \in \{0, 1, 2\}\}$ gives diagonal coordinates `[3, 12, 21]`, `[3, 30, 57]`, `[3, 84, 165]`, `[3, 246, 489]`.
   - On $O_{27}$, $|\langle L, R\rangle| = 216$ with $L^{12} = R^{12} = (LR)^3 = (RL)^3 = \mathrm{id}$.
   - **Equivalence of both $K_{27}$ definitions on $O_{243}$:**
     1. Generating from the two explicit commutators $g_1 = C \circ L^{12} \circ C^{-1} \circ L^{-12}$ and $g_2 = C \circ R^{12} \circ C^{-1} \circ R^{-12}$ gives an abelian subgroup $K_{27}^{(a)}$ of exact order `27` with element-order spectrum `{1: 1, 3: 8, 9: 18}`, confirming $K_{27} \cong \mathbb{Z}/9\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$;
     2. Generating the deck subgroup $D_{243\to 27} = \langle (LR)^{-3}, (RL)^{-3}, L^{-12}, R^{-12}\rangle \le \mathrm{Sym}(O_{243})$ gives exact order `243` (every $w \in D_{243\to 27}$ fixes $((3,3,3), (3,3,6)) \pmod{27}$), and the subgroup $K_{27}^{(b)} = \langle [C, w] : w \in D_{243\to 27}\rangle$ satisfies **$K_{27}^{(a)} == K_{27}^{(b)}$ identically**.
     3. $K_{27}$ is normal under $\{L, R, C, \sigma\}$ and acts freely on $O_{243}$, partitioning $5832 = 216 \times 27$ into `216` orbits $Q_{216} = O_{243}/K_{27}$; in ascending min-lex order, $\mathrm{Fix}_{Q_{216}}(C)$ sits at exact indices `[0, 13, 24]` with min-lex representatives `[(3, 3, 3), (3, 30, 219), (3, 57, 192)]`.
   - Multi-source 6-move distances $\max_{x \in X} \mathrm{dist}(x, \mathrm{Fix}(C))$ across $(O_{27}, O_{81}, O_{243}, O_{729}, Q_{216})$ equal `[4, 12, 24, 24, 8]` (single-source $\max_x \mathrm{dist}(x, p_0) = [8, 24, 24, 25, 12]$).
   - Across all $71 + 647 + 215 = 933$ off-diagonal pairs $(x, p_0)$ on $(O_{27}, O_{81}, Q_{216})$, exact `flint.fmpq_mat` inversion confirms $0 < (7I - W_6)^{-1}_{x, p_0} \le (6/7)^{\mathrm{dist}(x, p_0)}$ with **`0` violations**.

3. **`E2` — Exact Rational $3\times 3$ Schur Complements on $\mathrm{Fix}(C)$ (`CONFIRMED BIT-FOR-BIT`):**
   - $\Sigma_{\mathrm{DN}}(6I - W_6)$ off-diagonal conductances $-c_1$: `32/33` ($O_{27}$), `6988510688/10378932597` ($O_{81}$), `177497/223284` ($Q_{216}$).
   - $\Sigma_{\mathrm{eff}}(7I - W_6)$ off-diagonal conductances $-c_1$: `130560/3339181` ($O_{27}$), `13798895964248556634429131452477079552/8893967191890339665071686597713960070758363` ($O_{81}$), `1053323095740416/1152200181167724465` ($Q_{216}$).
   - Directed valence-6 operator $Y_1 = (P_L + P_X + P_{R^{-1}}) + (P_{K_{\mathrm{cusp}}} + P_{C K_{\mathrm{cusp}} C^2} + P_{C^2 K_{\mathrm{cusp}} C})$ with $K_{\mathrm{cusp}} = R^{-1}\circ L^{-1}\circ R\circ L$:
     - Flat $O_{27}$: $\Sigma_{\mathrm{DN}}(6I - Y_1)$ row 0 = `[57486/19391, -28743/19391, -28743/19391]` ($c_1 - c_2 = 0$).
     - Flat $O_{81}$: $c_1 - c_2 = 0$ identically.
     - Curved $Q_{216}$: $\Sigma_{\mathrm{DN}}(6I - Y_1)$ row 0 = `[28472200650718928466/11143813408942530379, -13689579187899562595/11143813408942530379, -14782621462819365871/11143813408942530379]`, $|c_1 - c_2| = 1093042274919803276/11143813408942530379 \ne 0$.
     - Screened $\Sigma_{\mathrm{eff}}(10I - Y_1)$ on $Q_{216}$: $\max(|c_1|, |c_2|)/\min(|c_1|, |c_2|) = 15945645957636443157477050046095568726491/782434023953311476366082730840268452111 > 20$.

4. **`E3` & `E4` — Symbolic Collar $\mathrm{Sym}^2((LR)^n)$ vs. Bidirectional Cesàro & $U(3)\times U(|B|)$ Invariance (`CONFIRMED`):**
   - Exact symbolic `SymPy` over $\mathbb{Q}(\sqrt{5})$ confirms $\rho_{\mathrm{Sym}^2}(U_1)$ has eigenvalues $(\varphi^4, 1, \varphi^{-4})$, condition numbers $\varphi^{8n}$ matching all four explicit quadratic integers for $n = 1..4$, and bidirectional Cesàro spectrum $(\Lambda_N, 2N+1, \Lambda_N)/(2N+1)$ of top multiplicity `2` (`sigma_2 / sigma_3 == 1`).
   - 85-digit `mpmath` $U(3) \times U(|B|)$ basis scrambling confirms singular-value drift `< 10^{-75}`.

---

## 2. Structural Note for Step 3 Synthesis (`AGY-C107` + `RM-7` + Upcoming `AGY-C108`)

1. **Minor Reading Note for Banking Seats on `"geodesic diameters [4, 12, 24, 24, 8] from Fix(C)"`:**
   - As defined by `dist(x, S)` in `- definitions:`, `[4, 12, 24, 24, 8]` is the multi-source eccentricity $\max_{x \in X} \min_{s \in \mathrm{Fix}(C)} \mathrm{dist}(x, s)$ relative to the 3-point boundary $\mathrm{Fix}(C)$ (not the full graph diameter $\max_{x, y} \mathrm{dist}(x, y)$ or single-source radius from $p_0$). This is completely consistent with `- definitions:`.
2. **Pricing the Directed Walk Orientation (`Y_1` vs. `Y_1^T`) in Step 3:**
   - Undirected $W_6$ has $c_1 = c_2$ on **both** flat $O_{27}, O_{81}$ and curved $Q_{216}$ (`-177497/223284`), and induced flat bundles $B_1, B_2$ on $O_{27}$ (`RM-7`) likewise satisfy $W_\triangle(S_{\mathrm{Fix}(C)}(B_1)) = W_\triangle(S_{\mathrm{Fix}(C)}(B_2)) \in \mathbb{Q}$ after bulk elimination.
   - Non-zero vorticity $|c_1 - c_2| \ne 0$ on $Q_{216}$ emerges when **both** (a) the S01-free curved quotient $Q_{216} = O_{243}/K_{27}$ replaces flat $O_{3^k}$ **and** (b) the directed operator $Y_1$ (`choosing L, X, R^-1 and K_cusp = R^-1 L^-1 R L` rather than its transpose $Y_1^T = P_{L^{-1}} + P_{X^{-1}} + P_R + P_{K_{\mathrm{cusp}}^{-1}} + \dots$, which swaps $c_1 \leftrightarrow c_2$) selects a walk orientation. In `AGY-C108`'s stationary boundary-response action, `agy` should make explicit whether the action fixes $Y_1$ vs. $Y_1^T$ from an already-priced orientation switch (`e.g. S03`) or prices that `1` sign bit explicitly.
