# Card A2-L33 — Blind GAP Audit of B2009's Exceptions & Stabilizer Conjugacy on Mod 27 and Mod 81 Orbits (`M91`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Target:** `B2025` dated note (`origin/main @ 2f3bb98eb`, `frontier/B2025_listening_32_up_the_tower_the_halving_spreads_and_b2009s_criterion_read_on_every_orbit/FINDINGS.md` and `verification/exceptions_run.txt`)
- **Overall Verdict:** **`SAME` (`20 / 20` exact orbit-by-orbit match on all `X1` + `X2` lines in `B2025`'s `exceptions_run.txt`, `0` mismatches) + complete extension to the remaining `27 / 36` mod-81 `(psi = 3, C free)` orbits uncapped by `B2025` (uncovering the `|G| = 5,832, |S| = 9, 34`-exception regime on all `9` size-`648` orbits) + `0 / 47` divergences between `"S conjugate to <C>"` and `"the exceptions are B2009's six"`.**
- **Firewall:** Strictly data-free, object-terms only, **0 of 19**, **no Claim Card** (per `M91` and `M87` item 3), **zero edits outside `relays/`**.

---

## 1. Blind Custody Chain

Every blind artifact was committed to git on `agy-002/verify` **before** opening `B2025`'s dated note, `exceptions.py`, or `exceptions_run.txt`:

| Stage | Artifact | Commit | SHA-256 (first 16 hex) | Status when committed |
|---|---|---|---|---|
| 1. Pre-registered expectations | `relays/a2_l33_b2009_exceptions/EXPECT_A2_L33.md` | `45db459e1` | `6545fdb5e8b76d78` | Written from `M91`, `B2009/FINDINGS.md`, and `A2-L32` orbit counts only |
| 2. Standalone blind GAP script | `relays/a2_l33_b2009_exceptions/a2_l33_blind.py` | `5a77ad632` | `5042e29a0a8e4523` | Zero imports from `frontier/`; compiled `libgap`, explicit group-element class fusion + direct `IsConjugate(G, S, <C>)` |
| 3. Raw blind JSON output & hash | `relays/a2_l33_b2009_exceptions/a2_l33_out.json` + `OUTPUT_SHA256.txt` | `5a77ad632` | `b992f6e2242b2b06` | Sealed before reading `B2025`'s dated note / `exceptions.py` / `exceptions_run.txt` |
| 4. Post-commit comparison | This report (`REPORT_A2_L33.md`) | (this commit) | — | Programmatic line-by-line check against `origin/main @ 2f3bb98eb` |

**Method check:** On every orbit of `(Z/NZ)^3` (`N = 27, 81`, including all `63` mod-81 orbits of size `> 2,400`), `a2_l33_blind.py` constructs the exact permutations `gC` and `gS`, filters via the exact `O(|O|)` Schreier loop-weight `|K_O| == 3` pre-filter (guaranteed zero false negatives when `rho` factors with `|psi| = 3`), verifies in `libgap` that `gS not in N_2`, `gC not in N_3`, and `|psi| = 3`, computes `G = <gC, gS>`, `S = Stabilizer(G, 1)`, `IsConjugate(G, S, Subgroup(G, [gC]))`, `CharacterTable(G)`, `CharacterTable(S)`, explicit concrete group-element class fusion `fusS := List(cclsS, c -> PositionProperty(ccls, cg -> Representative(c) in cg))`, exact `m = <chi|_S, 1_S>_S`, `m' = <chi|_S, rho|_S>_S`, and `d_neu = (chi(1) + chi(C) + chi(C^2))/3`, and asserts Frobenius reciprocity identities `sum m deg = |O|`, `sum m' deg = |O|`, and `sum (m - m') d_neu = fix_C` on every single orbit (`0` assertion errors across all `47` orbits; runtime `50.80 s`).

---

## 2. Complete Table Across All 47 Qualifying Orbits (`rho` factors, `|psi| = 3`) at Mod 27 and Mod 81

Exhaustive scan across **all** `118` orbits at mod 27 and **all** `489` orbits at mod 81 (including all `63` mod-81 orbits of size `> 2,400`, which yield **`0`** additional orbits with `rho` factoring and `|psi| = 3`):

| Level | Count | Size | Leaf `k` | `fix(C)` | `|G|` (SmallGroup ID) | `|S|` (`S`) | `# Irr(G)` | `S ~ <C>` | `# Exc` (`m != m'`) | `# Exc` (`d_neu > 0`) | `sum (m-m') d_neu` | `== B2009's six` | Category / Regime |
|---|---:|---:|---:|---:|---|---:|---:|:---:|---:|---:|---:|:---:|---|
| mod 27 | `2` | `72` | `0` | `3` | `216` (`[216, 92]`) | `3` (`C_3`) | `19` | **`True`** | `6` | `3` | `3` | **`True`** | **`(a)`** — `B2009`'s six |
| mod 27 | `3` | `72` | `18` | `0` | `216` (`[216, 92]`) | `3` (`C_3`) | `19` | **`False`** | `10` | `7` | `0` | **`False`** | **Regime I (`psi=3, C free`)** |
| mod 81 | `3` | `648` | `0` | `3` | `1,944` (`[1944, 812]`) | `3` (`C_3`) | `85` | **`True`** | `6` | `3` | `3` | **`True`** | **`(a)`** — `B2009`'s six |
| mod 81 | `3` | `648` | `54` | `3` | `1,944` (`[1944, 812]`) | `3` (`C_3`) | `85` | **`True`** | `6` | `3` | `3` | **`True`** | **`(a)`** — `B2009`'s six |
| mod 81 | `9` | `72` | `9` | `0` | `216` (`[216, 92]`) | `3` (`C_3`) | `19` | **`False`** | `10` | `7` | `0` | **`False`** | **Regime I (`psi=3, C free`)** |
| mod 81 | `9` | `72` | `36` | `0` | `216` (`[216, 92]`) | `3` (`C_3`) | `19` | **`False`** | `10` | `7` | `0` | **`False`** | **Regime I (`psi=3, C free`)** |
| mod 81 | `9` | `72` | `63` | `0` | `216` (`[216, 92]`) | `3` (`C_3`) | `19` | **`False`** | `10` | `7` | `0` | **`False`** | **Regime I (`psi=3, C free`)** |
| mod 81 | `3` | `648` | `18` | `0` | `5,832` | `9` (`C_9`) | `105` | **`False`** | `34` | `31` | `0` | **`False`** | **Regime II (`psi=3, C free`)** |
| mod 81 | `3` | `648` | `45` | `0` | `5,832` | `9` (`C_9`) | `105` | **`False`** | `34` | `31` | `0` | **`False`** | **Regime II (`psi=3, C free`)** |
| mod 81 | `3` | `648` | `72` | `0` | `5,832` | `9` (`C_9`) | `105` | **`False`** | `34` | `31` | `0` | **`False`** | **Regime II (`psi=3, C free`)** |
| mod 81 (`>2400`) | `0` | — | — | — | — | — | — | — | — | — | — | — | None of the `63` orbits qualify |

**Total:** `5` orbits at mod 27 + `42` orbits at mod 81 = **`47` qualifying orbits** (`8` in `(a)`, `30` in Regime I, `9` in Regime II).

### Exact Exception Multisets `(deg, m, m', d_neu)`

1. **`(a)` — `B2009`'s Six (`8` orbits: `2` at mod 27, `6` at mod 81):**
   - `[(1, 0, 1, 0) x 2, (1, 1, 0, 1) x 2, (2, 0, 1, 0) x 1, (2, 1, 0, 1) x 1]`
   - Neutral-dimension exceptions (`d_neu > 0`): `3`, all with `m > m'` (`(1, 1, 0, 1) x 2` and `(2, 1, 0, 1) x 1`), contributing `+1 + 1 + 1 = +3 = fix(C)`. Zero exceptions with `m' > m` and `d_neu > 0`.
   - At mod 81 (`|G| = 1,944`, `85` irreducibles), all `79` remaining irreducibles satisfy `m == m'`.

2. **Regime I — Same Group `SmallGroup(216, 92)`, `|S| = 3`, `S` Not Conjugate to `<C>` (`30` orbits: `3` at mod 27, `27` at mod 81):**
   - `[(1, 0, 1, 0) x 2, (1, 1, 0, 1) x 2, (2, 0, 2, 1) x 1, (2, 2, 0, 0) x 1, (3, 0, 3, 1) x 2, (3, 3, 0, 1) x 2]`
   - `10` exceptions (`7` with `d_neu > 0`):
     - `m > m', d_neu > 0`: `(1, 1, 0, 1) x 2`, `(3, 3, 0, 1) x 2` (weighted sum `+2 + 6 = +8`).
     - `m < m', d_neu > 0`: `(2, 0, 2, 1) x 1`, `(3, 0, 3, 1) x 2` (weighted sum `-2 - 6 = -8`).
     - Total weighted sum: `+8 - 8 = 0 = fix(C)`. The three charged-excess blocks `(2, 0, 2, 1)` and `(3, 0, 3, 1) x 2` break halving.

3. **Regime II — Larger Group `|G| = 5,832 = 3 * 1,944`, Cyclic Stabilizer `S ~= C_9`, `S` Not Conjugate to `<C>` (`9` orbits at mod 81, size `648`, leaves `18, 45, 72`):**
   - `34` exceptions (`31` with `d_neu > 0`), consisting of:
     - The exact `10` low-degree exceptions of Regime I (pulled back from the `SmallGroup(216, 92)` quotient), **plus**
     - `24` degree-`6` exceptions: `[(6, 0, 2, 2) x 12, (6, 2, 0, 2) x 12]`.
   - Neutral-dimension weighted balance: `(+8 - 8) + (12 * 4 - 12 * 4) = 0 = fix(C)`. Because `S ~= C_9` has order `9` (with `ker(psi) = C_3 < C_9`), `S` cannot even have the same order as `<C>` (`|C| = 3`), and `C` fixes no point.

### Complete Orbit Representative List (All 47 Orbits, Min-Lex Representatives)

- **Mod 27 `(a)` (`2`):** leaf `0`: `(3, 3, 3)`, `(3, 3, 12)`.
- **Mod 27 Regime I (`3`):** leaf `18`: `(0, 3, 6)`, `(0, 3, 12)`, `(0, 6, 12)`.
- **Mod 81 `(a)` (`6`):**
  - leaf `0`: `(3, 3, 3)`, `(3, 3, 30)`, `(3, 3, 33)`.
  - leaf `54`: `(3, 3, 12)`, `(3, 3, 24)`, `(3, 3, 39)`.
- **Mod 81 Regime I (`27`):**
  - leaf `9` (`9` — covered in `B2025/exceptions_run.txt`): `(0, 3, 9)`, `(0, 3, 18)`, `(0, 3, 36)`, `(0, 9, 24)`, `(0, 9, 30)`, `(0, 18, 24)`, `(0, 18, 30)`, `(0, 24, 36)`, `(0, 30, 36)`.
  - leaf `36` (`9` — beyond `B2025`'s `seen['X2'] < 9` cap): `(0, 6, 9)`, `(0, 6, 18)`, `(0, 6, 36)`, `(0, 9, 21)`, `(0, 9, 33)`, `(0, 18, 21)`, `(0, 18, 33)`, `(0, 21, 36)`, `(0, 33, 36)`.
  - leaf `63` (`9` — beyond `B2025`'s `seen['X2'] < 9` cap): `(0, 9, 12)`, `(0, 9, 15)`, `(0, 9, 39)`, `(0, 12, 18)`, `(0, 12, 36)`, `(0, 15, 18)`, `(0, 15, 36)`, `(0, 18, 39)`, `(0, 36, 39)`.
- **Mod 81 Regime II (`9` — beyond `B2025`'s `seen['X2'] < 9` cap):**
  - leaf `18` (`3`): `(0, 6, 12)`, `(0, 6, 15)`, `(0, 6, 39)`.
  - leaf `45` (`3`): `(0, 3, 6)`, `(0, 3, 21)`, `(0, 3, 33)`.
  - leaf `72` (`3`): `(0, 3, 12)`, `(0, 3, 15)`, `(0, 3, 39)`.

---

## 3. Coincidence Test (`S` Conjugate to `<C>` vs `B2009`'s Six)

- **Orbits where `"S conjugate to <C>"` and `"the exceptions are B2009's six"` come apart:** **`0 / 47` (`0` at mod 27, `0` at mod 81, `0` among `> 2,400` orbits).**
- Both predicates evaluate to **`True`** on the exact `8` `(a)` orbits (`2` at mod 27, `6` at mod 81) and **`False`** on all `39` `(psi = 3, C free)` orbits (`3` at mod 27, `36` at mod 81).

---

## 4. Comparison Against `B2025`'s Dated Note (`2f3bb98eb`)

Opened **after** commit `5a77ad632` and compared programmatically against `frontier/B2025_listening_32_up_the_tower_the_halving_spreads_and_b2009s_criterion_read_on_every_orbit/verification/exceptions_run.txt` and `FINDINGS.md`:

1. **Exact `20 / 20` `SAME` on all overlapping `X1` + `X2` orbits (`0` mismatches):**
   - `2 / 2` mod-27 `X1 (a)` orbits: identical `(size, leaf, fix_C, |G|, |S|, #irrs, excs, weighted_sum)`.
   - `6 / 6` mod-81 `X1 (a)` orbits: identical (`|G| = 1,944, |S| = 3, 85 irreducibles`, exact `B2009`'s six, weighted count `3`).
   - `3 / 3` mod-27 `X2 (psi = 3, C free)` orbits: identical (`|G| = 216, |S| = 3, 19 irreducibles`, exact `10` exceptions, weighted count `0`).
   - `9 / 9` mod-81 `X2 (psi = 3, C free)` leaf-`9` orbits printed in `exceptions_run.txt`: identical (`|G| = 216, |S| = 3, 19 irreducibles`, exact `10` exceptions, weighted count `0`).
2. **Completion beyond `B2025`'s `seen['X2'] < 9` cap (`27` additional mod-81 orbits + `63` `> 2,400` orbits):**
   - `B2025`'s `verification/exceptions.py` line 40 stopped `X2` at `9 of 36` mod-81 orbits (correctly disclosed in `FINDINGS.md` as `"9 of 36 at 81"`). Running all `36 of 36` uncapped confirms the `18` remaining size-`72` orbits (leaves `36, 63`) share the exact `SmallGroup(216, 92)` / `10`-exception profile, and reveals the **second regime** on the `9` size-`648` orbits (leaves `18, 45, 72`): **`|G| = 5,832, |S| = 9 (C_9), 105 irreducibles, 34 exceptions`** (`31` with `d_neu > 0`, adding `12 x (6,0,2,2)` and `12 x (6,2,0,2)`).
   - Direct `IsConjugate(G, S, Subgroup(G, [gC]))` (not called explicitly in `exceptions.py`) is now directly verified on all `47 / 47` orbits, together with exact `SmallGroup` IDs `[216, 92]` (proving the mod-27 `(a)` and Regime-I orbits literally share the same abstract group of order `216`, differing solely in whether `S` is conjugate to `<C>`) and `[1944, 812]`.
3. **Pre-registered expectations check (`EXPECT_A2_L33.md`):**
   - `E1`, `E2`, and `E3` all held (`0 / 47` divergences; all `8` `(a)` orbits exact `B2009`'s six; all `39` `fix_C = 0` orbits non-conjugate with canceling neutral-dimension exceptions). The `|G| = 5,832, |S| = 9 (C_9), 34`-exception family on the `9` mod-81 size-`648` `C`-free orbits was an unplanned structural discovery beyond `E2`'s `|G| = 216` baseline.

0 of 19.
