# Pre-Registered Expectations for M161 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M161` (`origin/main` @ `b4505e69d`, `B2095` §3a, `P-936`, strict count: *what does the three cost?*)
- **Status at commit:** `b4505e69d`, updated `B2094`, `B2095` §3a, and updated `docs/THE_ARGUMENT.md` are **UNFETCHED and UNREAD**; all `verification/sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; zero-trust independent verification).

## Pre-Registered Hypotheses (Before Reading `B2095` §3a)

1. **Q1 (Plain theory with one folded direction $S^1/\mathbb{Z}_2$ using our `B2095` theorem, to both ends):**
   - A single folded direction ($S^1/\mathbb{Z}_2$, reflection $T: y \mapsto -y$, $T^2 = 1$, two endpoints $y = 0, \pi R$) flips 4D chirality just like a closed odd history without an axis, so our exact `B2095` theorem `#(D) = (N - 3)/2 + max(0, k - 1)` works identically on $S^1/\mathbb{Z}_2$: `(N = 5, m = 2, D = 4)` gives $G_{\text{SM}}$ and **1** whole generation without putting in `5`, `4`, or `3 + 2`!
   - **Expected Short End (SM forces + 3 families):** Replaces Plain 4D's `something parts letters` + `into 3+2` (`2` lines) with: `one folded direction` (`+1`), `T does something in SU(N)` (`+1` char. / `+2` strict by `M157` Merger Rule), and `nothing else runs along the circle` (`+1`, zero Wilson line so $P_1 = P_2$, needed by `B2095` §1a to kill $N = 7$). Expected total: **`9 + 1` (`three`)** charitable Line 10 / **`10 + 1` (`three`)** strict Line 10 (up `+1`/`+2` over Plain 4D's `8 + 1`!).
   - **Expected Fuller End (+ light Higgs doublet & EWSB):** Because $S^1/\mathbb{Z}_2$ breaks $SU(5) \to G_{\text{SM}}$ geometrically without $\Sigma_{24}$ AND projects out the color triplet $H_3$ from a bulk $\mathbf{5}_H$ by orbifold parity (Kawamura geometric doublet-triplet splitting!), Plain + $S^1/\mathbb{Z}_2$ drops $\Sigma_{24}$ and fine-tuned doublet-triplet splitting, adding only bulk $\mathbf{5}_H$ (`+1`, plus `+1` if its overall orbifold sign $\pm$ keeping $H_2$ over $H_3$ is charged) + EWSB (`+1`) + optional `+1` no-CCB for the massless $A_5$ `(3,2)` zero modes (`12` real / `6` complex states at tree level!). Expected fuller end: **`11 + 1` to `12 + 1` (`three`)** charitable / **`12 + 1` to `13 + 1` (`three`)** strict Line 10 — matching or even beating Plain 4D's `12 + 1`!

2. **Q2 (Line-by-line beside `B2095` — *"what does the three cost?"*):**
   - Expected shared core: Lines `1, 2, 3, 4, 5`, `folded T^2 = 1`, `Line 10` (`does something` + `in SU(N)`), and `Line 11` (`nothing else runs along`).
   - Expected extra lines on `B2095` to buy `3` families (eliminating `copies + three` = `1` choice + `1` whole number): two records + tick (`L6`), 3D space over a surface instead of 1D interval (`L7`), odd history with `3` direction-waves / `F^3` (`L9`), matter = odd changes of places (`L12`), measure up to a sign (`L13`), and whole sort / closure shutting out odd letter-changes (`L14`).
   - Expected net price of removing the single whole number `three`: roughly **`+5` choices** at the short end (`14+0`/`15+0` vs `9+1`/`10+1`) and **`+3` to `+4` choices** at the fuller end (`15+0`/`16+0` vs `11+1`/`12+1` or `12+1`/`13+1`), plus carrying `100` unseen scalars (including `3` proton-decay colored triplets) vs. only $A_5$ (`12` states, `0` colored triplets).

3. **Q3 (Two specific lines flagged by `sm3`):**
   - **(a) *"That a dimension in which the two hands cancel counts as one"*:** Expected to be the **literal meaning** of "no anomaly" (NOT an extra line when counting vector-like / cancelling dimensions as anomaly-free so Line 4 kills same-parity $(N, m)$); will check carefully whether `sm3` means an extra assumption is hidden in counting non-chiral dimensions as valid in Line 4 (e.g., excluding or including $D$ where $n_L = n_R$ / $L = R$ — if you *exclude* vector-like dimensions from Line 4, does `m = 4` or `m = 5` change? Will test explicitly in `m161_audit.py`!).
   - **(b) *"That the letters' own changes are shut out"*:** Already explicitly counted as `Line 14` on `B2095` (`65` odd letter-changes stand under `m = 2`); **NOT** a line on Plain + $S^1/\mathbb{Z}_2$ (which puts matter directly in $\Lambda^*(\mathbb{C}^N)$, not in derivations of $\Omega^* \otimes \Lambda^*$).

4. **Q4 (One sentence):** Crisp statement of what the history adds (replacing `copies + three` with `3` spatial directions + bringing `H_2` on its own list) and its exact price in choices and unseen scalars.

## Verification Plan After Reading `B2095` §3a

- Commit `EXPECT_M161.md` FIRST, then fetch `origin/main` (`b4505e69d`) and read `B2095` §3a and updated `docs/THE_ARGUMENT.md` (STRICTLY NO `sealed/` files!).
- Write standalone `m161_audit.py` independently verifying:
  1. Exact 5D $S^1/\mathbb{Z}_2$ orbifold spectrum (gauge $A_\mu, A_5$, bulk fermions in $\Lambda^*(\mathbb{C}^N)$ under $P \in SU(N)$, bulk scalar $\mathbf{5}_H$ under both signs $\pm P$, verifying geometric doublet-triplet splitting and checking $A_5$ zero modes `(3,2)_{-5/6}`).
  2. Exact test of `sm3`'s Q3(a) (*"a dimension in which the two hands cancel counts as one"*): test what happens to our `(N, m, D)` uniqueness theorem across $N = 1..9, m = 0..N, D = 2..16$ if vector-like (cancelling-hand) dimensions are **included** vs. **excluded** from Line 4!
  3. Exact verification of `B2095` odd letter-changes (`65`) vs. Plain $S^1/\mathbb{Z}_2$ (Q3(b)).
