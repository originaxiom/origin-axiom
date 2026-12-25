# Pre-Registered Expectations for M157 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M157` (`origin/main` @ `fac13b2a8`, `P-931`, `P-933`, strict count of both sides to the fuller end + 4 merger tests)
- **Status at commit:** `fac13b2a8`, `docs/THE_ARGUMENT.md`, and `B2088` UNFETCHED and UNREAD; all `sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (no data; every sentence someone could refuse while accepting all others is `1` choice, applied identically on both sides).

## Pre-Registered Hypotheses (Before Reading `docs/THE_ARGUMENT.md` and `B2088`)

1. **Question 1 — Extending Both Sides to the Fuller End (SM forces + 3 families + light Higgs doublet giving mass to $u, d, e$):**
   - **Plain 4D $SU(5)$ (from `8 + 1` base under Rule $\alpha$, or `9 + 1` Rule $\beta$):**
     - Using $\Sigma_{24} + \mathbf{5}_H$: trades abstract `P07` for real adjoint $\Sigma_{24}$ + $\mu_\Sigma^2 < 0$ (VEV) + $\lambda_2 > 0$ (`3 + 2` over `4 + 1`, trading `P08`); adds scalar $\mathbf{5}_H$ (`+1`), doublet-triplet splitting fine-tuning (`+1`), and EWSB sign $m_{H_2}^2 < 0$ (`+1` under Q4) $\implies$ expected **`+3` to `+4` choices** over `8 + 1` (around **`11 + 1` to `12 + 1`** Rule $\alpha$, or **`10 + 1`** if sign conditions are not charged).
   - **Closed-History Line (from `B2085`/`B2088` `15 + 0` / `16 + 0` base, or `14 + 1` / `15 + 1` board):**
     - **With `B2088` (even derivations as scalars) + half-turn `E21`/`E22`:** Even if `B2088` supplies `3` scalars in the $\mathbf{5}$ without adding a new field, (i) check whether `B2088`'s place-derivation $\mathbf{5}$ has the *right* $h$-sign to leave $H_2$ light (and not $H_3$!), (ii) check EWSB sign $m_{H_2}^2 < 0$ (`+1` under Q4, same as plain), and (iii) check the `88` extra bosons (`40-bar`, `3 x 10-bar`, `3 x 1`) which require keeping $m^2 > 0$ (no color/charge-breaking VEVs!) and are unwanted light charged scalars!
     - **With `B2087` (record sign):** Adds scalar $\mathbf{5}$ (`+1`, unless from `B2088`), `T` turns the 1-form scalar round (`+1`, per `B2087` §4!), and EWSB sign $m_{H_2}^2 < 0$ (`+1` under Q4) — plus `B2087`'s `+1` for commuting order-2 sign on records (`S3`).
     - **Expected comparison:** Even to the fuller end, the closed-history road stays noticeably longer in choices than Plain 4D $SU(5)$ (unless `B2088` genuinely delivers both the split and a light doublet for `0` extra lines AND passes Q3's merger tests — which we expect most of Q3's mergers to FAIL!).

2. **Question 2 — The Rule About Terms ("every term that the symmetry allows") vs. Line 5 ("whatever can stand does stand"):**
   - **Expected verdict:** **TWO distinct lines** (NOT one!). Someone can accept writing every symmetry-allowed term for the chosen fields (standard QFT/EFT action principle) and refuse putting in every anomaly-free field (e.g. refuse `S_7^(-)`, extra copies, `U(1)_{B-L}`, `40-bar`, `3 x 10-bar`), and vice versa.
   - If the QFT action principle ("every allowed term") is treated as shared background (`0` on both sides), then Line 5 (for fields) is `1` choice on the history side only (`0` on plain). If "every allowed term" is charged (`+1`), then Plain owes `1` and History owes **`2`** (terms + fields).

3. **Question 3 — Four Proposed Mergers `(a), (b), (c), (d)` (strict refutability test, no rubber-stamping `main`'s wish!):**
   - **(a) *"Closes along the turn done twice" + "no axis"*:** Check exact wording in `THE_ARGUMENT.md`! If *"closes along $T^2 = 1$"* literally imposes $T^2 = 1$ (exponent `1`, vs. $(T^2)^n = 1$ for an axis of order $n \ge 2$), then **(a) CAN be `1` line** (fixing the closure relation directly as $T^2 = 1$). If `E03` only specifies the filling slope while leaving cone order $n \ge 1$ open, then picking $n = 1$ is **`2` lines**.
   - **(b) *"Force turns the letters into one another" (`E09`) if all standing changes are there and only those keep a length:** **Expected: `2` lines.** Having $\mathfrak{su}(N)$ as the norm-preserving subalgebra of `S(N)` gives at most a *global* symmetry (and requires a Hermitian inner product on $\mathbb{C}^N$ beyond the Berezin measure!), NOT a dynamical local gauge field $A_M$.
   - **(c) *"A sort stands whole" (`B5`) if the ordinary changes that are there act on what is there:** **Expected: `2` lines.** Even if `40-bar` and `3*(5, 10-bar, 1)` exist as bosonic fields, QFT does not force the fermion spectrum to be closed under the non-unitary super-Lie bracket of those derivations (`B2085` §6.7!).
   - **(d) *"Nothing runs along the history" (`E16`) if whatever runs there is asked for at the two points:** **Expected: `2` lines.** Asking for anomaly cancellation at the two special points does NOT force "nothing runs along the history": `B2087` proves abelian flat record fields pass at both points while breaking $SU(5)$, and `B2074` §2 proves non-trivial $V_T$ passes in $D = 4$ and $D = 2$!

4. **Question 4 — A Condition on a Free Number (e.g., sign of a scalar mass $m^2 < 0$, or $\lambda_2 > 0$):**
   - **Expected verdict:** **YES — `1` choice** by the strict refutability rule (someone can accept the law and choose $m^2 > 0$, staying in the unbroken phase where nothing gets mass!), applied identically on **both** sides (`+1` for EWSB on both sides; `+1` for $\Sigma_{24}$ VEV and `+1` for `3 + 2` in plain $SU(5)$, mirroring `E21 + E22`; and an equality/fine-tuning like doublet-triplet splitting is a fortiori at least `1` choice!).

## Verification Plan After Reading `docs/THE_ARGUMENT.md` and `B2088`

- Fetch `origin/main` (`fac13b2a8`) and read `docs/THE_ARGUMENT.md` and `B2088/FINDINGS.md` (STRICTLY no `sealed/` files!).
- Write standalone `m157_audit.py` explicitly verifying:
  1. $h$-parities and $T$-parities of `B2088`'s bosonic even derivations (`24`, `40-bar`, `3*(5, 10-bar, 1)`) under BOTH the half-turn (`E21`/`E22`) AND the record sign (`B2087`), checking whether a light Higgs doublet $H_2$ actually survives (and what unwanted light charged scalars survive beside it!).
  2. Exact 4D renormalizable $V(\Sigma_{24})$ phase structure ($\mu_\Sigma^2 < 0$, $\lambda_2 > 0 \implies 3+2$ over $4+1$) and $V(\Sigma_{24}, \mathbf{5}_H)$ doublet-triplet splitting condition!
  3. Explicit matrix/group counterexamples proving/checking each of Q3's four mergers `(a), (b), (c), (d)` (e.g., Berezin measure $SL(5,\mathbb{C})$ vs. unitary $SU(5)$ for `(b)`; `43`-state fermion set + `B2088` bosons as a consistent QFT for `(c)`; flat record signs & $V_T$ passing point anomalies for `(d)`).
