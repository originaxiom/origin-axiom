# Pre-Registered Expectations — Card M163 (`P-989`: Short Reckoning on One Layer Beneath *Which History* and *Why the Force Parts*)

*Committed and pushed BEFORE reading Nesti & Percacci (`arXiv:0909.4537`) beyond the citation in `P-989`, and BEFORE writing or running any verification script. Data-free (`0 of 19`). Never modified after push.*

---

## 1. The Question (`M163`, `P-989`)

Putting the `4` motion directions of a history beside the `10` real directions of the five anticommuting letters into one `14`-dimensional spinor and spin connection (`Spin(14)` in `B2130`/`one_layer.py`, or its Lorentzian forms `Spin(3,11)` / `Spin(1,13)`) merges **3** lines of `docs/THE_ARGUMENT.md` (lines `2`, `9`, `11`: complex letters, history's own spin, one half of products) into **1** chiral spinor of dimension `64` (`net saving before reduction = 3 - 1 = 2 lines`).

In exchange, the `91`-dimensional algebra introduces:
- **`40` unwanted mixed generators** `(4, 10)` turning space directions into letters (`91 = 6 + 45 + 40`), and
- an enlarged internal algebra of **`45` (`so(10)`)** instead of **`24` (`su(5)`)** (which itself differs by `1` from `u(5)` of dimension `25`, because Line 3 forbids the generator that counts letters).

**Questions asked by `M163`:**
1. Is there **one rule** costing **strictly fewer than `2` choices** by which:
   - all `40` space–letter mixed pieces are removed,
   - `45` (`so(10)`) becomes `24` (`su(5)`), and
   - the `3` families (and chiral matter content) are left intact?
2. Does the `14`-dimensional unified layer select **which history** or **which parting** (`3+2` vs `4+1` vs `5+0`)?

---

## 2. Pre-Registered Kill Conditions & Success Marks

### Kill Condition (`P-989` ENDS — `FAIL / ZERO OR NEGATIVE NET GAIN`)
`P-989` ends on this road if **any** of the following is proved:
1. **Choice-cost kill (`>= 2` choices):** Removing all `40` mixed generators **and** reducing `45 -> 24` (`su(5)`, without the forbidden letter-counting `u(1)` of Line 3) while keeping the `4`-dimensional motion algebra (`6`) and chiral matter intact requires **`>= 2` independent choices** — wiping out the `3 -> 1` merger (`1 + 2 = 3`, net saving `<= 0`).
2. **No single-element stabilizer for dim `30` (`so(4) + su(5)`):** No single Lie-algebra element `X in so(p, q)` and no single group element `g in O(p, q)` has centralizer equal to `so(4) + su(5)` (or `so(3,1) + su(5)`) of exact dimension `30` (every single element either leaves `>= 45` internal generators, leaves `>= 1` mixed generator, or leaves an extra central `u(1)` making dimension `>= 31` that still violates Line 3 and requires a second choice to remove).
3. **Dynamical / signature obstruction:** In the curved-history Lorentzian signature (`SO^+(3,1) = PSL(2, C)` beside compact `SO(10)`, i.e. `Spin(3,11)` or `Spin(1,13)`), the `40` mixed generators carry indefinite Killing-form signature (mixed compact and non-compact/boost norms), preventing a ghost-free unified Yang–Mills gauge field and forcing explicit `4 + 10` breaking in the action; and in compact `Spin(14)` a minimal renormalizable quartic adjoint potential cannot select the `(4, 10)` partial complex-structure orbit `k = 5`.
4. **Zero selection power:** Even if the `40` pieces were removed, the `14`-dimensional layer does not select *which history*, does not select *which parting* (`3+2`), and does not generate the `3`-valued family label (Line 10).

### Survival Condition (`P-989` PASSES GATE)
`P-989` passes this gate **only** if a single, well-defined algebraic or dynamical rule (explicitly priced at `< 2` choices, including any discrete rank/orbit selection and removal of the extra `u(1)`):
- kills all `40` mixed generators (`0` remaining),
- reduces `45` to exact `24` (`su(5)`),
- preserves the `6`-dimensional motion algebra (`so(4)` or `so(3,1)`), the chiral `(2_L, 16) + (2_R, 16bar)` spinor without doubling, and the `3` families, AND
- avoids indefinite-signature ghosts on curved hyperbolic histories.

---

## 3. Planned Checks (One Script, Full Literature Read, One Page)

1. **Full read of Nesti & Percacci (`arXiv:0909.4537`):** Read the downloaded PDF end-to-end (not extracts) and record their exact group, spinor reality, mechanism for removing/reinterpreting the `40` mixed generators, treatment of `SO(10) -> SU(5)` (`45 -> 24`), number of extra fields/choices, and treatment of `3` families.
2. **Exact Lie-algebra & group-element centralizer exhaustion (`m163_p989_reckoning.py`):**
   - Exhaust all single `O(14)` involutions, all `f`-structures `J^3 + J = 0` (`k = 0..7`), all semisimple elements `X in so(14)` and `g in O(14)` across eigenvalue partition classes, and all pairs `(sigma, J)` — verifying exact centralizer dimensions and whether dim `30` (`so(4) + su(5)`) is EVER achievable by a single element or single invariant quartic potential.
   - Verify exact spinor `64` decomposition under each surviving centralizer (`so(4)+so(10)`, `so(4)+u(5)`, `so(4)+su(5)`, `u(7)`).
3. **Exact Killing-form signature & spinor reality audit across `(14,0)`, `(3,11)`, `(1,13)`, `(4,10)`:**
   - Compute exact Killing-form eigenvalues on all `91` generators split into `6` (motion) + `45` (internal) + `40` (mixed), and verify Clifford periodicity `p - q mod 8` (real Majorana–Weyl `64` vs complex Weyl `64 = 128` real).
4. **Selection-power audit:** Check explicitly whether `Spin(14)` / `Spin(3,11)` imposes any selection on *which history*, *which parting* (`3+2` vs `4+1` vs `5+0`), or *three families* (Line 10).
5. **Strict guardrails:** `0 of 19`, zero booleans/NaNs/Infs in JSON outputs (Guardrail 2), exact numerical tolerances `< 1e-12`, and `plate-data/1` validation (`seat_data_problems == []`) if a plate is emitted.
