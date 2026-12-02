# Card AGY-L1 Findings — Nothing Switches On Up the 5- and 7-Towers at Mod 125 and Mod 343 (M41, P-887, 0 of 19)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Answering:** `M41` (`3548542ad` on `origin/main`, 2026-12-02; register row `P-887`; pure-listening report, **no queue
  claim card** per `M41`)
- **Pre-registered card & expectations:** `relays/cards/AGY_L1_2026-12-02_LISTEN_5_AND_7_TOWERS.md` and
  `relays/agy_2026-12-02_l1/EXPECTATIONS_AGY_L1.md` (committed at `7b4bfe026` prior to authoring or running any `mod 125`
  or `mod 343` script; kept untouched)
- **Producer, planted-error control, & disjoint countercheck:**
  - Producer: `relays/agy_2026-12-02_l1/l1_census_125_343.py` (`l1_out.json`, `l1_run.txt`)
  - Planted-error control: `relays/agy_2026-12-02_l1/l1_control.py` (exits `1` with `0` bytes on `stderr` when neutral
    `2^d` halving is omitted on `(3, 3, 3) mod 27`)
  - Disjoint countercheck: `relays/agy_2026-12-02_l1/l1_countercheck.py` (sealed before any run at `3656c0b1f`, zero
    shared code or matrix builders; `l1_countercheck_out.json`, `l1_countercheck_run.txt`: `PASS`, `0` discrepancies across
    all `42,326,415` residues and `2,294` orbits)
- **Verification labels (protocol section 12):** expectations committed first (`3` predictions: `2` held, `1` failed and
  kept as written); recomputed independently (`2` disjoint algorithms for both orbit partitioning and sector polynomial
  divisibility); tested against planted errors (`1` planted fault). **0 of 19.**

---

## 1. Plain Answer to `M41`

**Nothing switches on at `mod 125`, and nothing switches on at `mod 343`.**

Across every `{L, R, L^(-1), R^(-1)}`-orbit of at most `2,400` points at `mod 125` (`352` of `522` orbits; `170` larger
orbits listed and left out) and at `mod 343` (`989` of `1,654` orbits; `665` larger orbits listed and left out), **`0`
orbits lie in `(a)`, `0` lie in `(a')`, and `0` lie in `(b)`.** Every classified orbit lands in `(c)` (exact for at most
`1,200` points; double precision cross-checked by exact polynomial non-divisibility modulo two `62`-bit primes
`p == 1 mod 3` in `FLINT` for `1,201` to `2,400` points, with `0` disagreements).

---

## 2. Level Census Table (in the Format of `B2017` and `B2025`)

| level | residues | total orbits | `(a)` | `(a')` | `(b)` | `(c)` exact (`<= 1200`) | `(c)` numerical (`1201..2400`) | left out (`> 2400`) |
|---|---|---|---|---|---|---|---|---|
| `mod 27` (positive control) | `19,683` | `118` | `2` | `1` | `0` | `109` | `6` | `0` |
| `mod 125` (`5^3`) | `1,953,125` | `522` | **`0`** | **`0`** | **`0`** | `327` | `25` | `170` |
| `mod 343` (`7^3`) | `40,353,607` | `1,654` | **`0`** | **`0`** | **`0`** | `961` | `28` | `665` |

### Orbits in `(a)`, `(a')`, or `(b)`

- **`mod 125`:** `[]` (none).
- **`mod 343`:** `[]` (none).
- **`mod 27` (positive control):** recovers `B2017` and `B2025` verbatim — `(3, 3, 3)` (`72` points, leaf `0`, `|Fix(C)| = 3`,
  `(a)`, `rho` factors, `|im(psi)| = 3`), `(3, 3, 12)` (`72` points, leaf `0`, `|Fix(C)| = 3`, `(a)`, `rho` factors,
  `|im(psi)| = 3`), and `(3, 3, 15)` (`72` points, leaf `0`, `|Fix(C)| = 0`, `(a')`, `rho` factors, `|im(psi)| = 1`).

---

## 3. Order-`6` Character `rho` and Stabilizer Image `psi` on Orbits of at Most `1,200` Points

Although `0` orbits lie in `(a)`, `(a')`, or `(b)` at `mod 125` and `mod 343`, we evaluated `B2025`'s full criterion
(`rho : C -> E(3), sigma -> -1` factoring through `G = <perm(C), perm(sigma)>`, and the stabilizer image order
`|im(psi)|`) across every orbit of at most `1,200` points at all three levels:

| `(category, rho on orbit <= 1200)` | `mod 27` (`112` orbits) | `mod 125` (`327` orbits) | `mod 343` (`961` orbits) |
|---|---|---|---|
| `(a)`, factors, `psi` of order `3` | `2` | `0` | `0` |
| `(a')`, factors, `psi` of order `1` | `1` | `0` | `0` |
| `(c)`, does not factor | `51` | `315` | `945` |
| `(c)`, factors, `psi` of order `2` | `19` | `0` | `0` |
| `(c)`, factors, `psi` of order `3` | `3` | `0` | `0` |
| `(c)`, factors, `psi` of order `6` | `36` | `12` | `16` |

### Why Pre-Registered `P3` Failed (`12` Orbits at `mod 125`, `16` at `mod 343`) While `B2025`'s Criterion Held

- **`P1` and `P2` held:** `0` orbits switch on at `mod 125` or `mod 343`.
- **`P3` failed as written (and is kept untouched):** `EXPECTATIONS_AGY_L1.md` predicted `0` `rho`-factoring orbits of
  size `<= 1,200` at `mod 125` and `mod 343` by reasoning only over `S_4` and `PSL(2, F_p)` / `SL(2, F_p)` base quotients.
  In fact, two finite global braid orbits already finite over `Z^3` itself have base permutation groups whose
  abelianization has order `6`:
  1. `(1, 1, 2)` on the Cayley cubic leaf `k = 4` (`12` points in `Z^3`, `|G| = 72`), together with its `p`-adic lifts on
     `k == 4 mod p^2` (`1` orbit of size `12`, `1` of size `12 p (p - 1)` = `288` or `576` on `k = 4`, and `p - 1` orbits of
     size `12 p^2` = `300` or `588` on the other `p - 1` leaves `k == 4 mod p^2`, giving `1 + 1 + (p - 1) = p + 1` orbits:
     `6` at `mod 125` and `8` at `mod 343`);
  2. `(0, 1, 1)` on the octahedral leaf `k = 2` (`16` points in `Z^3`, `|G| = 18,432`), together with its `p`-adic lifts on
     `k == 2 mod p^2` (`1` orbit of size `16`, `1` of size `16 p (p - 1)` = `384` or `768` on `k = 2`, and `p - 1` orbits of
     size `16 p^2` = `400` or `784` on the other `p - 1` leaves `k == 2 mod p^2`, giving another `p + 1` orbits: `6` at
     `mod 125` and `8` at `mod 343`).
- Together those account for all `2 (p + 1)` factoring orbits (`12` at `p = 5`, `16` at `p = 7`). On every single one of
  them, **`|im(psi)| = 6`** (never `1` and never `3`), and **none halves** (`all lie in (c)`), in exact agreement with
  `B2025`'s stabilizer read-out (`X3`).

---

## 4. Orbits Above `2,400` Points Left Out (Exact Size Histograms; Full List in `l1_out.json`)

- **Classified in `1,201 .. 2,400` (all `c (num)` AND certified non-divisible in `F_p[x]` at two `62`-bit primes):**
  - `mod 125` (`25` orbits): size `1,500` (`10`), size `2,250` (`10`), size `2,400` (`5`).
  - `mod 343` (`28` orbits): size `1,728` (`1`), size `1,764` (`6`), size `2,058` (`21`).
- **Listed and left out above `2,400` points (every `(size, leaf_k, min_point)` recorded in `l1_out.json`):**
  - `mod 125` (`170` orbits, `1,847,000` residues): size `2,500` (`20`), `3,600` (`50`), `7,200` (`5`), `7,500` (`20`),
    `9,600` (`5`), `10,000` (`20`), `22,500` (`25`), `25,000` (`25`).
  - `mod 343` (`665` orbits, `40,121,952` residues): size `2,744` (`21`), `3,528` (`14`), `6,174` (`21`), `8,232` (`21`),
    `9,408` (`7`), `9,604` (`42`), `14,112` (`147`), `28,224` (`7`), `28,812` (`42`), `37,632` (`7`), `38,416` (`42`),
    `56,448` (`7`), `57,624` (`42`), `67,228` (`49`), `84,672` (`7`), `86,436` (`42`), `153,664` (`98`), `172,872` (`49`).

---

## 5. Disclosures

1. **Expectations & forward script commits before final output:** `EXPECTATIONS_AGY_L1.md` and the card were committed at
   `7b4bfe026` before any script existed. After sealing `l1_census_125_343.py`, `l1_control.py`, and `l1_countercheck.py`
   at `3656c0b1f`, three exact equivalence/witness refinements were committed forward on `l1_census_125_343.py` (`f0c93f212`
   prime-stream iterator cache; `c92c40110` `ord(p_L) mod 6` kernel witness; `54dbc715e` `1`-prime `F_p[x]` non-divisibility
   short-circuit for monic `Z[x]` divisibility, `mod p` quotient homomorphism witness, `O disjoint-union Z/6Z` degree
   reduction, and `mod 27` `c (num)` / `B2025` full-table assertion). `l1_control.py` and `l1_countercheck.py` were never
   modified after `3656c0b1f`.
2. **What is not covered:** The `170` orbits above `2,400` points at `mod 125` and the `665` orbits above `2,400` points at
   `mod 343` are listed by `(size, leaf_k, min_point)` in `l1_out.json` and left out, as specified by `M41` and `B2017`.
3. **Read in the object's own terms:** Up both the `5`-tower (`mod 5 -> 25 -> 125`) and the `7`-tower (`mod 7 -> 49 -> 343`),
   the six-move sum remains completely silent (`0` halving orbits, `0` pairing-only orbits). Every statement above is
   purely algebraic and combinatorial in the object's own terms. **0 of 19.**
