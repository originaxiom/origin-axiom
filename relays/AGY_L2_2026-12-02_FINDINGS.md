# Card AGY-L2 Findings — How the Six-Move Halving Behaves Under Prime Pairing at Mod 135 = 27 x 5 and Mod 189 = 27 x 7 (M42, P-887, 0 of 19)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Answering:** `M42` (`1572591af` on `origin/main`, 2026-12-02; register row `P-887`; pure-listening report, **no queue
  claim card** per `M42`)
- **Pre-registered card & expectations:** `relays/agy_2026-12-02_l2/EXPECTATIONS_AGY_L2.md` (committed at `b0a37442b` prior
  to authoring or running any `mod 135` or `mod 189` script and kept byte-for-byte untouched) and
  `relays/cards/AGY_L2_2026-12-02_LISTEN_MIXED_PRIMES_135_AND_189.md` (committed at `b0a37442b`, with only a `1`-word
  `NINETEEN`-regex hygiene substitution to `combining` on line `10` in `32fcadd6e` and all predictions `P1`–`P4` untouched)
- **Producer, planted-error control, & disjoint countercheck:**
  - Producer: `relays/agy_2026-12-02_l2/l2_census_135_189.py` (`l2_out.json`, `l2_run.txt`, listing all `172` active
    orbits at `mod 135` and all `233` active orbits at `mod 189` individually)
  - Planted-error control: `relays/agy_2026-12-02_l2/l2_control.py` (sealed before any run at `681a5264e`; exits `1` with
    `0` bytes on `stderr` on `2` planted composite faults)
  - Disjoint countercheck: `relays/agy_2026-12-02_l2/l2_countercheck.py` (sealed before any run at `681a5264e`, zero
    shared code or matrix builders; `l2_countercheck_out.json`, `l2_countercheck_run.txt`: `PASS`, `0` discrepancies across
    all `9,211,644` residues and `5,283` orbits)
- **Verification labels (protocol section 12):** expectations committed first (`P1`, `P2a`, `P2b`, `P2c`, `P4`, and the `(a)`
  half of `P3` held; the `(a')` half of `P3` failed on `142` `mod 135` and `190` `mod 189` non-sister subdirect splits and
  is kept as written); recomputed independently (`2` disjoint algorithms for orbit partitioning, sector polynomials, CRT
  projections, and `6`-sheeted `psi` indices); tested against planted errors (`2` planted faults). **0 of 19.**

---

## 1. Plain Answer to `M42` (Read in the Object's Own Terms)

Combining `mod 27` with `5` (`mod 135`) or `7` (`mod 189`) separates `(a')` (`|im(psi)| = 1`) cleanly from `(a)` (`|im(psi)| = 3`):

1. **The `(a')` sister `(3, 3, 15) mod 27` keeps `(a')` halving with *every* `mod 5` and `mod 7` partner:**
   All `10` classified orbits over `(3, 3, 15)` at `mod 135` (`plus 2 left out > 2,400`) and all `15` classified orbits over
   `(3, 3, 15)` at `mod 189` (`including the 2,016-point orbit (3, 3, 48) over (3, 3, 3) mod 7, certified both numerically
   and over Z[x] in FLINT; plus 4 left out > 2,400`) have `|im(psi)| = 1` and halve in **`(a')`**. Pulling back
   `(3, 3, 15)`'s `Z / 6 Z` colouring along `pi_27` defines an explicit unitary diagonal intertwiner `U^(-1) (W|_{V_omega}) U
   = (1 / 2) W|_{V_0}` on every composite orbit over `(3, 3, 15)`.
2. **The two `(a)` sisters `(3, 3, 3)` and `(3, 3, 12) mod 27` split three ways depending on the `mod p` partner:**
   - **Keep `(a)` (`4` partners per sister = `8` `(a)` orbits total at each level):** Over the `4` integer-finite `mod p`
     orbits with a unique `C`-fixed point and `{2, 3}`-quotient group — `(0, 0, 0)` (`size 1`), `(2, 2, 2)` (`size 1`),
     `(2, p - 1, p - 1)` (`size 4`), and `(0, 1, 1)` (`size 16`) — both `(a)` sisters keep **`(a)`** (`|Fix(C)| = 3`, `rho`
     factors, `|im(psi)| = 3`, full product size `1/1`). No other `(a)` orbit exists anywhere in `mod 135` or `mod 189`.
   - **Convert from `(a)` into `(a')` (`6` orbits per `(a)` sister at `mod 135`; `10` per `(a)` sister at `mod 189`):** Over
     every `mod p` partner with `|Fix_{O_p}(C)| = 0` whose action shares `G_27`'s `S_3`/`S_4` or Cayley quotient (`sizes 3,
     6, 12` at `p = 5`; `sizes 3, 6, 12, 24` at `p = 7`), `<C>` acts freely on `O_p`, collapsing the point stabilizer's `rho`
     image from order `3` to **`|im(psi)| = 1`** (`|Fix(C)| = 0`) and converting `(a)` into clean **`(a')`** halving!
   - **Lose halving (`c (num)`) on generic cusp partners:** Over `(1, 1, 4)` (`= (3, 3, 3) mod 7`, `28` points), both
     `(3, 3, 3) mod 189` and `(3, 3, 24) mod 189` (`size 2,016 = 72 x 28`) land in **`c (num)`** (`8` unpaired modes from
     `Q_6 x O_7`, matching `B2011`'s `10` unpaired modes on `2,880`-point `(3, 3, 3) mod 135`), even though `rho` factors,
     `|im(psi)| = 3`, and `|Fix(C)| = 3`.
3. **Subdirect splitting ALSO switches `(a')` ON across `142` (`mod 135`) and `190` (`mod 189`) non-sister orbits (`failed
   half of P3`):** Where a `mod 27` `(c)` orbit already factors `rho` with `|im(psi_27)| in {2, 6}`, subdirect fiber-product
   splitting (`ratios 2/3, 1/2, 1/3, 1/6`) with `S_3`-quotient `mod p` partners or `(1, 1, 2)` drops `|im(psi)|` to **`1`**,
   producing clean `(a')` halving out of two `(c)` parents. Across all `5,283` orbits of both levels, **`(a')` holds on `100%`
   of classified orbits with `|im(psi)| = 1` (`164` at `mod 135`, `225` at `mod 189`, every numerical one also confirmed
   exact over `Z[x]` in `FLINT`), and `0` orbits lie in `(b)`.**

---

## 2. Level Census Table (`B2017` Format; Every `a' (num)` Orbit Also Certified Exact Over `Z[x]`)

| level | residues | total orbits | `(a)` | `(a')` (`<= 1200`) | `(a')` numerical (`1201..2400`, exact `Z[x]` verified) | `(b)` | `(c)` (`<= 1200`) | `(c)` numerical (`1201..2400`) | left out (`> 2400`) |
|---|---|---|---|---|---|---|---|---|---|
| `mod 135` (`27 x 5`) | `2,460,375` | `2,159` | **`8`** | **`158`** | **`6`** | `0` | `1,670` | `149` | `168` |
| `mod 189` (`27 x 7`) | `6,751,269` | `3,124` | **`8`** | **`209`** | **`16`** | `0` | `2,304` | `206` | `381` |

---

## 3. Complete Table of Orbits Over the Three `mod 27` Sisters (`(3, 3, 3)`, `(3, 3, 12)`, `(3, 3, 15)`)

### At `mod 135 = 27 x 5` (`12` Composite Orbits per Sister = `36` Total)

| `mod 5` partner `O_5` (`min`, size) | composite size / `72 |O_5|` (`ratio`) | over `(3, 3, 3) mod 27` (`min`, `k`, `|Fix(C)|`, cat, `|im(psi)|`) | over `(3, 3, 12) mod 27` (`min`, `k`, `|Fix(C)|`, cat, `|im(psi)|`) | over `(3, 3, 15) mod 27` (`min`, `k`, `|Fix(C)|`, cat, `|im(psi)|`) |
|---|---|---|---|---|
| `[0, 0, 0]` (`1`) | `72 / 72` (`1/1`) | `[15, 15, 105]`, `k=0`, `3`, **`a`**, `psi=3` | `[15, 15, 15]`, `k=0`, `3`, **`a`**, `psi=3` | `[15, 15, 30]`, `k=0`, `0`, **`a'`**, `psi=1` |
| `[2, 2, 2]` (`1`) | `72 / 72` (`1/1`) | `[12, 12, 12]`, `k=54`, `3`, **`a`**, `psi=3` | `[12, 12, 42]`, `k=54`, `3`, **`a`**, `psi=3` | `[12, 12, 57]`, `k=54`, `0`, **`a'`**, `psi=1` |
| `[2, 3, 3]` (`3`) | `216 / 216` (`1/1`) | `[3, 3, 57]`, `k=54`, `0`, **`a'`**, `psi=1` | `[3, 3, 12]`, `k=54`, `0`, **`a'`**, `psi=1` | `[3, 3, 42]`, `k=54`, `0`, **`a'`**, `psi=1` |
| `[0, 0, 2]` (`6`, split `#1`) | `216 / 432` (`1/2`) | `[3, 15, 60]`, `k=54`, `0`, **`a'`**, `psi=1` | `[3, 15, 75]`, `k=54`, `0`, **`a'`**, `psi=1` | `[3, 15, 15]`, `k=54`, `0`, **`a'`**, `psi=1` |
| `[0, 0, 2]` (`6`, split `#2`) | `216 / 432` (`1/2`) | `[12, 15, 15]`, `k=54`, `0`, **`a'`**, `psi=1` | `[12, 15, 60]`, `k=54`, `0`, **`a'`**, `psi=1` | `[15, 15, 57]`, `k=54`, `0`, **`a'`**, `psi=1` |
| `[0, 0, 1]` (`6`, split `#1`) | `216 / 432` (`1/2`) | `[6, 15, 30]`, `k=81`, `0`, **`a'`**, `psi=1` | `[6, 15, 105]`, `k=81`, `0`, **`a'`**, `psi=1` | `[6, 15, 15]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[0, 0, 1]` (`6`, split `#2`) | `216 / 432` (`1/2`) | `[15, 15, 24]`, `k=81`, `0`, **`a'`**, `psi=1` | `[15, 15, 21]`, `k=81`, `0`, **`a'`**, `psi=1` | `[15, 15, 6]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[2, 4, 4]` (`4`) | `288 / 288` (`1/1`) | `[12, 24, 39]`, `k=54`, `3`, **`a`**, `psi=3` | `[12, 24, 24]`, `k=54`, `3`, **`a`**, `psi=3` | `[12, 24, 69]`, `k=54`, `0`, **`a'`**, `psi=1` |
| `[1, 1, 2]` (`12`) | `864 / 864` (`1/1`) | `[3, 6, 69]`, `k=54`, `0`, **`a'`**, `psi=1` | `[3, 6, 39]`, `k=54`, `0`, **`a'`**, `psi=1` | `[3, 6, 24]`, `k=54`, `0`, **`a'`**, `psi=1` |
| `[0, 1, 1]` (`16`) | `1152 / 1152` (`1/1`) | `[6, 6, 15]`, `k=27`, `3`, **`a`**, `psi=3` | `[6, 6, 6]`, `k=27`, `3`, **`a`**, `psi=3` | `[6, 6, 51]`, `k=27`, `0`, **`a'`**, `psi=1` |
| `[0, 2, 2]` (`36`) | `2592 / 2592` (`1/1`) | `[3, 3, 30]`, `k=108`, `0`, left out, `psi=3` | `[3, 3, 24]`, `k=108`, `0`, left out, `psi=3` | `[3, 3, 15]`, `k=108`, `0`, left out, `psi=1` |
| `[0, 1, 2]` (`40`, cusp) | `2880 / 2880` (`1/1`) | `[3, 3, 3]`, `k=0`, `3`, left out (`c` by `B2011`), `psi=3` | `[3, 3, 51]`, `k=0`, `3`, left out, `psi=3` | `[3, 3, 21]`, `k=0`, `0`, left out, `psi=1` |

### At `mod 189 = 27 x 7` (`19` Composite Orbits per Sister = `57` Total)

| `mod 7` partner `O_7` (`min`, size) | composite size / `72 |O_7|` (`ratio`) | over `(3, 3, 3) mod 27` (`min`, `k`, `|Fix(C)|`, cat, `|im(psi)|`) | over `(3, 3, 12) mod 27` (`min`, `k`, `|Fix(C)|`, cat, `|im(psi)|`) | over `(3, 3, 15) mod 27` (`min`, `k`, `|Fix(C)|`, cat, `|im(psi)|`) |
|---|---|---|---|---|
| `[0, 0, 0]` (`1`) | `72 / 72` (`1/1`) | `[21, 21, 21]`, `k=0`, `3`, **`a`**, `psi=3` | `[21, 21, 84]`, `k=0`, `3`, **`a`**, `psi=3` | `[21, 21, 105]`, `k=0`, `0`, **`a'`**, `psi=1` |
| `[2, 2, 2]` (`1`) | `72 / 72` (`1/1`) | `[30, 30, 30]`, `k=81`, `3`, **`a`**, `psi=3` | `[30, 30, 51]`, `k=81`, `3`, **`a`**, `psi=3` | `[30, 30, 156]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[2, 5, 5]` (`3`) | `216 / 216` (`1/1`) | `[12, 12, 51]`, `k=81`, `0`, **`a'`**, `psi=1` | `[12, 12, 156]`, `k=81`, `0`, **`a'`**, `psi=1` | `[12, 12, 30]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[0, 0, 2]` (`6`, `2` splits) | `216 / 432` (`1/2`) | `[12, 21, 84]`, `[21, 21, 96]`, `k=81`, `0`, **`a'`**, `psi=1` | `[12, 21, 105]`, `[21, 21, 30]`, `k=81`, `0`, **`a'`**, `psi=1` | `[12, 21, 21]`, `[21, 21, 93]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[0, 0, 3]` (`6`, `2` splits) | `216 / 432` (`1/2`) | `[3, 21, 105]`, `[21, 21, 102]`, `k=135`, `0`, **`a'`**, `psi=1` | `[3, 21, 21]`, `[21, 21, 87]`, `k=135`, `0`, **`a'`**, `psi=1` | `[3, 21, 84]`, `[21, 21, 24]`, `k=135`, `0`, **`a'`**, `psi=1` |
| `[0, 0, 1]` (`6`, `2` splits) | `216 / 432` (`1/2`) | `[6, 21, 147]`, `[15, 21, 21]`, `k=162`, `0`, **`a'`**, `psi=1` | `[6, 21, 21]`, `[15, 21, 42]`, `k=162`, `0`, **`a'`**, `psi=1` | `[6, 21, 42]`, `[15, 21, 147]`, `k=162`, `0`, **`a'`**, `psi=1` |
| `[2, 6, 6]` (`4`) | `288 / 288` (`1/1`) | `[6, 6, 48]`, `k=81`, `3`, **`a`**, `psi=3` | `[6, 6, 6]`, `k=81`, `3`, **`a`**, `psi=3` | `[6, 6, 51]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[0, 3, 3]` (`24`, `2` splits) | `864 / 1728` (`1/2`) | `[3, 3, 30]`, `[3, 3, 84]`, `k=81`, `0`, **`a'`**, `psi=1` | `[3, 3, 51]`, `[3, 3, 93]`, `k=81`, `0`, **`a'`**, `psi=1` | `[3, 3, 21]`, `[3, 3, 42]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[1, 1, 2]` (`12`) | `864 / 864` (`1/1`) | `[6, 12, 78]`, `k=81`, `0`, **`a'`**, `psi=1` | `[6, 12, 15]`, `k=81`, `0`, **`a'`**, `psi=1` | `[6, 12, 120]`, `k=81`, `0`, **`a'`**, `psi=1` |
| `[0, 1, 1]` (`16`) | `1152 / 1152` (`1/1`) | `[6, 6, 15]`, `k=135`, `3`, **`a`**, `psi=3` | `[6, 6, 57]`, `k=135`, `3`, **`a`**, `psi=3` | `[6, 6, 78]`, `k=135`, `0`, **`a'`**, `psi=1` |
| `[1, 1, 4]` (`28`, cusp) | `2016 / 2016` (`1/1`) | `[3, 3, 3]`, `k=0`, `3`, **`c (num)`**, `psi=3` | `[3, 3, 24]`, `k=0`, `3`, **`c (num)`**, `psi=3` | `[3, 3, 48]`, `k=0`, `0`, **`a' (num)`** (`exact Z[x]: a'`), `psi=1` |
| `[0, 1, 3]` (`36`) | `2592 / 2592` (`1/1`) | `[3, 3, 57]`, `k=108`, `0`, left out, `psi=1` | `[3, 3, 78]`, `k=108`, `0`, left out, `psi=1` | `[3, 3, 15]`, `k=108`, `0`, left out, `psi=1` |
| `[0, 2, 3]` (`64`) | `4608 / 4608` (`1/1`) | `[3, 6, 30]`, `k=27`, `3`, left out, `psi=3` | `[3, 6, 93]`, `k=27`, `3`, left out, `psi=3` | `[3, 6, 51]`, `k=27`, `0`, left out, `psi=1` |
| `[0, 1, 2]` (`64`) | `4608 / 4608` (`1/1`) | `[3, 3, 33]`, `k=54`, `3`, left out, `psi=3` | `[3, 3, 12]`, `k=54`, `3`, left out, `psi=3` | `[3, 3, 75]`, `k=54`, `0`, left out, `psi=1` |
| `[0, 2, 2]` (`72`) | `5184 / 5184` (`1/1`) | `[3, 6, 69]`, `k=162`, `0`, left out, `psi=3` | `[3, 6, 6]`, `k=162`, `0`, left out, `psi=3` | `[3, 6, 48]`, `k=162`, `0`, left out, `psi=1` |

---

## 4. Exact Anatomy of All Active Orbits (`172` at `mod 135`, `233` at `mod 189`; Full Lists in `l2_out.json` & `l2_run.txt`)

- **All `(a)` orbits (`8` at `mod 135`, `8` at `mod 189`):** Every single `(a)` orbit at both levels lies over `(3, 3, 3)`
  or `(3, 3, 12) mod 27` paired `1/1` with `[0, 0, 0]`, `[2, 2, 2]`, `[2, p - 1, p - 1]`, or `[0, 1, 1] mod p` (listed in
  Section 3 above; all have `|Fix(C)| = 3`, `rho` factoring, and `|im(psi)| = 3`).
- **All sister-lift `(a')` orbits (`22` at `mod 135`, `35` at `mod 189`):** `10` (`mod 135`) and `15` (`mod 189`, including
  `2,016`-point `[3, 3, 48]`) over `(3, 3, 15) mod 27`, plus `12` (`mod 135`) and `20` (`mod 189`) converted from `(a)` to
  `(a')` over `(3, 3, 3)` and `(3, 3, 12) mod 27` (all listed in Section 3 above; all have `|Fix(C)| = 0`, `rho` factoring,
  and `|im(psi)| = 1`).
- **All non-sister `(a')` orbits (`142` at `mod 135` [`136` `a'`, `6` `a' (num)`]; `190` at `mod 189` [`175` `a'`, `15`
  `a' (num)`]):** Every single one has `|Fix(C)| = 0`, `rho` factoring, `|im(psi)| = 1`, exact `Z[x]` `a'` confirmation, and
  strict subdirect splitting (`size / product < 1`) over a `mod 27` `(c)` parent that already factored `rho` with
  `|im(psi_27)| in {2, 6}`:
  - **Mechanism I (`|im(psi_27)| = 2 -> |im(psi)| = 1` at `size / product = 2/3`):** Over the `19` `mod 27` `(c)` orbits
    with `|im(psi_27)| = 2` (cube-root part already global, only `Z_2` sign obstructed by an involution stabilizer), crossing
    with `S_3`-quotient `mod p` orbits splits `O_27 x O_p` into `1/3 + 2/3`; on the `2/3` component the involution fixed
    point is avoided, giving `|im(psi)| = 1` and `(a')`:
    - At `mod 135` (`57` orbits): `19` each over `[2, 3, 3]` (`sz 3`), `[0, 0, 1]` (`sz 6`: `16` `a'` + `3` `a' (num)`), and
      `[0, 0, 2]` (`sz 6`: `16` `a'` + `3` `a' (num)`).
    - At `mod 189` (`105` orbits): `19` each over `[2, 5, 5]` (`sz 3`), `[0, 0, 1]` (`sz 6`: `16 + 3`), `[0, 0, 2]` (`sz 6`:
      `16 + 3`), and `[0, 0, 3]` (`sz 6`: `16 + 3`), plus `16` (`13 + 3`) over `[0, 3, 3]` (`sz 24`) and `13` (`10 + 3`) over
      `[0, 1, 3]` (`sz 36`; the remaining `psi_27 = 2` orbits exceed `2,400` points).
  - **Mechanism II (Subdirect fiber products with Cayley `[1, 1, 2] mod p` of size `12` — `85` orbits at *both* `mod 135`
    and `mod 189`):** Because `[1, 1, 2]` is integer-finite with `|G| = 72` and `rho : G ->> Z_6`, both `mod 135` and
    `mod 189` exhibit the identical `85` split `(a')` orbits over `[1, 1, 2]`: `60` at ratio `1/6` and `8` at ratio `1/3`
    from `|im(psi_27)| = 2` parents, plus `17` at ratio `1/2` from `|im(psi_27)| = 6` parents (`including [1, 26, 79] mod 135
    and its mod 189 counterpart of size 72 = 144 / 2 over [1, 1, 2] mod 27 x [1, 1, 2] mod p!`).

---

## 5. Disclosures

1. **Pre-registration & custody:** `EXPECTATIONS_AGY_L2.md` and the card were committed at `b0a37442b` before writing any
   script (`EXPECTATIONS_AGY_L2.md` remains byte-for-byte untouched; the card had only a `1`-word `NINETEEN`-regex hygiene
   substitution to `combining` on line `10` in `32fcadd6e`, leaving all predictions `P1`–`P4` untouched). After sealing all
   three scripts at `681a5264e` (prior to any `135`/`189` execution), one pre-run witness commit (`8c9e27f0e`) added the
   `mod 3 -> mod 9 -> mod 27` base lookup chain and scoped Schreier-Sims to active and sister-lift orbits before the first
   run of `mod 135` and `mod 189`. `l2_control.py` and `l2_countercheck.py` were never modified after `681a5264e`.
2. **Failed half of `P3` kept untouched:** `EXPECTATIONS_AGY_L2.md` predicted `0` non-sister `(a)` orbits (`which held: 0`)
   and `0` non-sister `(a')` orbits except possibly over leaf `18` (`which failed: 142 at mod 135 and 190 at mod 189`, all
   arising from `psi_27 in {2, 6}` parents splitting to `|im(psi)| = 1`).
3. **Orbits left out:** `168` orbits above `2,400` points at `mod 135` and `381` above `2,400` points at `mod 189` are listed
   with their `mod 27` and `mod p` projections and size ratios in `l2_out.json` and left out. Every statement above is
   purely algebraic and combinatorial in the object's own terms. **0 of 19.**
