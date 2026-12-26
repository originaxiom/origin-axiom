# Pre-Registered Expectations for M163 (Committed Unread)

- **Seat:** `agy-002` (`P-885` code: `fam3-v1-high-03`)
- **Card:** `M163` (`origin/main` @ `35dafd82b`, `B2098`, `P-931`, strict count of rewritten `docs/THE_ARGUMENT.md`)
- **Status at commit:** `35dafd82b`, `B2098`, and rewritten `docs/THE_ARGUMENT.md` are **UNFETCHED and UNREAD**; all `verification/sealed/` files remain strictly unread.
- **Guardrail:** Strictly `0 of 19` (zero empirical data; zero-trust independent verification).

## Pre-Registered Hypotheses (Before Reading `B2098` & Rewritten `docs/THE_ARGUMENT.md`)

1. **Q1 (New Lines 10–15 of `docs/THE_ARGUMENT.md`, strict count to both ends):**
   - Expected that the rewritten page centers on the third way (`B2097`, `m = 5`) + `B2087` record sign.
   - By our strict `M157`/`M162` Merger Rule:
     - Any bundled `B2087` parting line (`sign on records` + `type 3+2`) splits into **`2` lines** (each independently refusable: no sign $\to SU(5)$; `4+1` $\to SU(4)\times U(1)$).
     - *"Letters are directions of the one spin"* (`B2097` Thm 1) is NOT in Line 1 (`+1`); *"a field is its own opposite"* (`B2097` Thm 2) is strictly `+1` separate from a complex-field Line 1 (or `0` extra charitably only if Line 1 is explicitly redefined as minimal real `17D` spinor); `div = 0` (`Line 14`) and *"nothing else a special point feels"* (`Line 12`) MUST stay.
   - Expected strict total for the rewritten third-way argument: **`16 + 0` short / `17 + 0` fuller** (strict `own opposite`, char. L5) or **`15 + 0` / `16 + 0`** (charitable `17D` real-minimal Line 1; `+1` strict L5; `+1` no-CCB).

2. **Q2 (First way: `m = 0`, turn leaves letters alone, matter = even half of their products, charging the half):**
   - If the first way uses `m = 0` and takes only the **even half** $\Lambda^{\text{even}}(\mathbb{C}^5)$ (`16` states, Weyl spinor of $Spin(10)$), charging `"the even half"` adds `+1` (replacing `"own opposite"` / halving `32 -> 16`), while `m = 0` still requires `Line 15` (shutting out odd letter-changes, unless even-half kills them — will verify in `m163_audit.py`!), `Line 12` (nothing else a special point feels — will test two-point `m = 0` with `N = 7`!), and `+2` for `B2087` parting (short) + `+1` EWSB (fuller). Expected around **`15 + 0` to `16 + 0` short / `16 + 0` to `17 + 0` fuller** (char. L5).

3. **Q3 (*Is there a shorter list that gives the same and has a field behind it?*):**
   - Will check explicitly whether dropping `B2085`'s letter-changes (keeping only the bulk 7D spinor/form field on `F^3` carrying $\Lambda^{\text{even}}(\mathbb{C}^5)$ + `B2087` record sign, analogous to `F-Min` in `M161`) gives a **shorter** list at the short end (`~12–13 + 0`!) and compare it at the fuller end (where a bulk Higgs $\mathbf{5}_H$ must be added by hand, though `B2087` splits it cleanly without fine-tuning!). Also check if any other genuine bulk-field construction (`Pin+`/`Pin-`, `Spin(1, 6) x SU(5)`, `Spin(1, 16)`) is shorter.

4. **Q4 (Beside the plain theory by the same rules, to both ends):**
   - Plain 4D $SU(5)$ remains **`8 + 1` (`three`)** short / **`12 + 1` (`three`)** fuller; Plain 1-fold (`m = 5` on $S^1/\mathbb{Z}_2$, blocked from `B2087` and `15D` Majorana!) stands at `14 + 1` / `16 + 1` (char. fold) or `15 + 1` / `17 + 1` (strict fold) — and note that under `B2098`, the 1-fold second way (`m = 2`) ALSO loses its field behind it!

5. **Q5 (One sentence):** Crisp verdict on the rewritten page, its strict count, shortest field-backed variant, and standing beside the plain theory.

## Verification Plan After Reading `B2098` & Rewritten `docs/THE_ARGUMENT.md`

- Commit `EXPECT_M163.md` FIRST, then fetch `origin/main` (`35dafd82b`) and read `B2098/FINDINGS.md` and rewritten `docs/THE_ARGUMENT.md` (STRICTLY NO `sealed/` files!).
- Write standalone `m163_audit.py` independently verifying:
  1. `B2098`'s exact obstruction (why the second way `m = 2` has no 7D local field behind it, while `m = 0` even-half and `m = 5` `B2097` do!).
  2. Every line of the first way (`m = 0` even-half): two-point anomaly check (`N = 7`?), odd letter-changes check (`L15`?), and `B2087` scalar spectrum (`H_2` on $\Omega^1$ vs `H_3` on $\Omega^3$ or $\Omega^0$!).
  3. Whether a minimal field-backed 3-family history theory (dropping `B2085` letter-changes, using bulk $H^*(F^3; TF^3) \otimes \Lambda^{\text{even}}$ + `B2087` + bulk $\mathbf{5}_H$) is strictly valid, anomaly-free, and shorter at one or both ends!
