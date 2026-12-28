# Findings, part 3 — one hand-set input of modular flavour, derived or not (Claude Duet relay, 2026-12-20)

Pre-registered in PREREGISTRATION_3.md (commit 3992def2) before the script ran. No data read; no ledger touched;
THE FINAL ATTACK Step B and its held-out targets not touched.

## Bottom line

**One input derives, conditionally: the modular level is 4.** The matter triplet's multiplier has projective image S₄
(order 24, element orders 1, 2, 3, 4) and projective level 4, the same under every choice the record leaves open: the
hand, all eight identifications of the lifts, and the η-twists. It rests on the quaternion point, so on "two records"
(GM1, POSTULATED) — a postulate every OA result already carries. **The weights and the slope do not derive.** The record's
matter weight 3/2 is not the lowest weight with forms (that is 7/2); it is where the end-data unit makes three. The slope's
5 is invisible to a level-4 structure.

## Attempt 1 — the level: DERIVED (conditional)

Script `verification/l_level_weights_slope.py`, output `l_out.json`. It loads the record's own lifts through its
verification chain (B1632 → B1617 → B1616); scipy is absent here, so the one unused import (brentq) is stubbed.

| Case | Projective image | Element orders | Projective level |
|---|---|---|---|
| ρ_θ as the record writes it (B1634) | 24 | 1, 2, 3, 4 | 4 |
| its complex conjugate (the other hand) | 24 | 1, 2, 3, 4 | 4 |
| the record's lifts, all eight identifications S̃^{±1} × L^{±1}, R^{±1} | 24 each | 1, 2, 3, 4 | 4 each |

The image is S₄ = Γ₄, the finite modular group of level 4. The full level is not unique: ρ(T) has order 8 in the record's
normalisation (T-turns ⅛, ⅜, ⅞) and order 24 under four of the six flat η-twists. The record fixes the normalisation by the
topological lifts (B1634: the relations hold with no rescaling), but B1791 calls the η-power "a convention"; that conflict
in the record is unresolved here. What is robust is the projective level, which is what selects Γ₄ ≅ S₄ (or its covers
S₄′ and the metaplectic Γ̃₄ at half-integral weight; Liu, Yao, Qu, Ding, arXiv:2007.13706).

**Inputs counted.** GM1 two records (POSTULATED; the quaternion point and the triplet follow from it, T2); the ruled
branch, on which τ is the state and the whole modular group acts (the owner's ruling); B1634's identification of the lifts
with the theta multiplier (verified on main). Using the triplet as matter adds Λ (I-31, tagged).

**Look-elsewhere.** Level 4 is generic to squared theta constants (classically forms on Γ(4)), so OA reaches it the same
way any theta-built model does; what OA adds is a reason to use θ² for matter (the quaternion point and the topological
lifts). S₄ is one of the standard choices in modular flavour (N = 2, 3, 4, 5 give S₃, A₄, S₄, A₅). A September 2026
preprint (Barger, arXiv:2609.09262) argues for level 4 from quark and lepton mass patterns, with theta constants as
couplings. That is a data-based selection reached independently, not a check of OA.

**What it buys.** One discrete choice of the framework, N, of roughly five standard options (about 2 bits), at no new
postulate inside OA. It does not touch FR-FIB's chosen inputs; Attempt 3 shows why.

## Attempt 2 — the weights: NOT DERIVED

By the record's own dimension formula (B1632), the allowed weights for ρ_θ are 3/2 + 2j, with χ_k = 0, 0, 1, 1, 2, 2, 3, 3
at k = −1/2, 3/2, 7/2, …, 27/2. The least allowed weight with forms is **7/2**, a single vector form, not a triplet.
The record's matter weight 3/2 has no holomorphic forms; its three sections exist only given one unit of end data at the
cusp (FK10, a tagged working postulate; W46). So the weight is selected by the unit and the target three. The Higgs weight
is chosen from a menu (A04: the Serre derivative DR, weight 7/2, one of R, DR, D²R and their combinations).

## Attempt 3 — the slope α = 2/5: NOT DERIVED

Γ(4) maps onto SL(2, ℤ/5) (order 120, by the Chinese remainder theorem; computed) and acts transitively on the 24 nonzero
5-torsion points, the offset (2/5, 4/5) among them. Orders 3, 5, 7, 9 and 11 are all coprime to 4 and equally invisible to a
level-4 structure. So a level-4 structure neither prefers order 5 nor singles out one order-5 line. The 5 has to come from
outside: SU(5)'s centre (MAINS_PLAN's open item, ‖3α‖ = 1/5; the gauge group is a selection, B1606) or the measured 3 : 2
(B1788). FR-FIB's best rows sit on order-5 lines, so OA's derived level (4) and its best-fitting lines (order 5) are two
different structures, and the second is imported.

## What sealed prediction level 4 would allow — not made

The level alone does not allow a τ-only prediction. With N = 4 and matter in ρ_T fixed, a model still needs the matter and
Higgs weights and the Higgs representation. If those were derived, the Yukawa matrices would be fixed modular forms of Γ̃₄
up to one constant per sector, and the card would read: fit τ (two real numbers) and one scale per sector to a declared
subset of masses, then predict the rest of the masses and the mixing, under GENESIS v1.60's seven conditions. Today the
weights are the blocking input (Attempt 2). Step B stays unspent.
