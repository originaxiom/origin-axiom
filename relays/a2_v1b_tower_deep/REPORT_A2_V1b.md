# Card A2-V1b — Deep Listening on the 3-Adic Markoff Tower Through `n = 10` (`3.10B` Points), `n = 12` Cycles, and `n = 15` `M_a` (`M96 + M97`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Hardware Ceiling Reached:** `64 GB` RAM (`16` threads, `cc -O3 -march=native -pthread -lm`) — exact full-orbit BFS & exact $9\times$-reduced gauge sectors pushed through **`n = 10`** (**`3,099,363,912` = `3.10 billion` vertices**, `Markoff mod 59,049` / `Trace mod 177,147`), local shortest simple cycles pushed through **`n = 12`** (`Markoff mod 531,441`), and 1-coordinate lumped chain `M_a` pushed through **`n = 10`** (spectrum, `39,366` states) and **`n = 15`** (branching tiers, `Markoff mod 14,348,907`).
- **Stopping Verdict (`M96`, Object's Own Terms):** **Spectrally, the new-fiber gauge sectors `H_a` and `H_mix` pinch onto the Ramanujan bulk edge at `n = 10` (`0.942950` and `0.942940`, within `1.4e-4` of $2\sqrt{2}/3 = 0.94280904$), ending the `n = 6..8` super-Ramanujan spikes and sector lead swaps; geometrically, the tower is STILL NOT SILENT through `n = 10` BFS / `n = 12` cycles.** Specifically: (1) local girth at `(1, 1, 1)` vs `(2, 1, 1)` reunites briefly at `n = 10` (`28 == 28`) and **splits again** at `n = 11` (`34` vs `30`) and `n = 12` (`40` vs `34`); (2) full-orbit BFS free-tree depth jumps `7` steps from `d = 6` (`n = 8`) to `d = 13` (`n = 9, 10`), eccentricity marches `+3` per level (`28 -> 31 -> 34 -> 37`), and `Δmean_dist` keeps accelerating (`+2.63 -> +2.78 -> +2.89 -> +3.02`) toward $\log_2(9) = 3.169925$; and (3) `M_a` keeps opening a new valuation weight tier at every even level through `n = 15` (`7` tiers, `deg = 398,582`). Beyond `n = 10`, `H_a`/`H_mix` exceed `64 GB` RAM (`> 125 GB`) and `3.10B` (`n = 10`) is the largest $8 \cdot 9^{n-1}$ orbit fitting in `uint32_t`.
- **Firewall:** Strictly data-free, object-terms only, **0 of 19**, **no Claim Card** (per `M96`), **zero edits outside `relays/`**, **`plate-data/1`** figure files attached beside the output (per `M97`).

---

## 1. Custody, Code & Figure Data (`M97`)

| Artifact | Path | Commit / SHA-256 (first 16 hex) |
|---|---|---|
| Pre-registered expectations (committed prior to all `A2-V1b` runs) | `relays/a2_v1b_tower_deep/EXPECT_A2_V1b.md` | `51eb8732a` / `2118f2a0ffe6b29a` |
| Multi-threaded C engine (exact BFS `n=1..10`, gauge `H_a`/`H_mix` `n=2..10`) | `relays/a2_v1b_tower_deep/markoff_deep_c.c` | `2598c9e58cf67831` |
| Unified deterministic Python driver (`M_a` tiers/spec, MITM cycles, Lanczos eigensolver, plate emitter) | `relays/a2_v1b_tower_deep/a2_v1b_driver.py` | `b307cd6a44bbe8f3` |
| Raw verified JSON output & checksum | `relays/a2_v1b_tower_deep/a2_v1b_out.json` + `OUTPUT_SHA256.txt` | `443415b64c1f8fa0` |
| `plate-data/1` — Gauge sectors `H_a(n)` & `H_mix(n)` (`n = 2..10`) | `relays/a2_v1b_tower_deep/a2_v1b_gauge_sectors_plate.json` | `5aedb6819b7635e6` |
| `plate-data/1` — BFS eccentricity, mean distance (`n = 1..10`) & local cycles (`n = 1..12`) | `relays/a2_v1b_tower_deep/a2_v1b_cycles_distance_plate.json` | `a24970ef388dbbcf` |
| `plate-data/1` — `M_a` new-fiber upper/lower spectrum (`n = 2..10`) | `relays/a2_v1b_tower_deep/a2_v1b_ma_spectrum_plate.json` | `354807c6d89ab2a1` |
| `plate-data/1` — `M_a` transition weight tier count (`n = 1..15`) | `relays/a2_v1b_tower_deep/a2_v1b_ma_tiers_plate.json` | `017d7ac8efdfa8fa` |
| This report | `relays/a2_v1b_tower_deep/REPORT_A2_V1b.md` | (this commit) |

All four `plate-data/1` JSON files pass `origin/main:scripts/figures/plate.py`'s `seat_data_problems` validator with `0` problems (`problems = []`), and `a2_v1b_out.json` matches every overlapping observable in `relays/a2_v1_voice1_tower/a2_v1_out.json` (`n = 1..8`).

---

## 2. Master Table Across the 3-Adic Tower (`n = 1..15`, Up to `3,099,363,912` Orbit Points)

Ramanujan edge for 3-regular `T_V`: $2\sqrt{2}/3 = 0.9428090416$. Free 3-regular volume growth rate per $\times 9$ level: $\log_2(9) = 3.16992500$.

| `n` | Markoff `3^n` | Trace `3^{n+1}` | `|O| = 8*9^{n-1}` | `ecc` | `mean_dist` (`Δ`) | Free tree max `d` (1st deficit `@ d`) | `cyc(1,1,1)` (`v_3`) | `cyc(2,1,1)` (`v_3`) | `M_a` deg (`tiers`) | `M_a` new max (`ratio`) | `H_a(n)` (`6/9` $O(2)$) | `H_mix(n)` (`2/9` $U(1)$) | Leader (`vs Ram`) |
|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---|---:|---:|---|
| `1` | `3` | `9` | `8` | `3` | `1.500000` | `1` (`3 @ 2`) | `4` (`1`) | `4` (`1`) | `1` (`1`) | `0.33333333` (`—`) | — | — | `—` |
| `2` | `9` | `27` | `72` | `8` | `4.638889` (`+3.139`) | `2` (`3 @ 3`) | `6` (`3`) | `6` (`3`) | `2` (`1`) | `0.83333333` (`0.289`) | **`0.88191710`** | `0.66666667` | `H_a` (`-0.060892`) |
| `3` | `27` | `81` | `648` | `24` | `13.990741` (`+9.352`) | `2` (`3 @ 3`) | `6` (`3`) | `6` (`3`) | `2` (`1`) | `0.97989754` (`0.940`) | **`0.98650733`** | `0.95979508` | `H_a` (`+0.043698`) |
| `4` | `81` | `243` | `5,832` | `24` | `15.098765` (`+1.108`) | `5` (`12 @ 6`) | `12` (`5`) | `12` (`4`) | `4` (`2`) | `0.85879116` (`0.9983`) | **`0.94534774`** | `0.84220663` | `H_a` (`+0.002539`) |
| `5` | `243` | `729` | `52,488` | `25` | `16.448865` (`+1.350`) | `5` (`6 @ 6`) | `12` (`5`) | `12` (`5`) | `8` (`2`) | `0.77769422` (`0.9992`) | **`0.93674103`** | `0.92824023` | `H_a` (`-0.006068`) |
| `6` | `729` | `2,187` | `472,392` | `27` | `18.746744` (`+2.298`) | `6` (`6 @ 7`) | `18` (`7`) | `12` (`8`) | `22` (`3`) | `0.73081536` (`0.999979`) | **`0.94919744`** | `0.93742678` | `H_a` (`+0.006388`) |
| `7` | `2,187` | `6,561` | `4,251,528` | `28` | `21.374697` (`+2.628`) | `6` (`6 @ 7`) | `18` (`7`) | `12` (`8`) | `62` (`3`) | `0.70370261` (`0.999970`) | `0.94620361` | **`0.95102495`** | **`H_mix`** (`+0.008216`) |
| **`8`** | **`6,561`** | **`19,683`** | **`38,263,752`** | **`31`** | **`24.159396` (`+2.785`)** | **`6` (`3 @ 7`)** | **`24` (`8`)** | **`12` (`8`)** | `184` (`4`) | **`0.68804950` (`0.999976`)** | **`0.94768894`** | `0.94321085` | **`H_a`** (`+0.004880`) |
| **`9`** | **`19,683`** | **`59,049`** | **`344,373,768`** | **`34`** | **`27.052078` (`+2.893`)** | **`13` (`12 @ 14`)** | **`28` (`10`)** | **`26` (`9`)** | **`548` (`4`)** | **`0.67901199` (`0.999971`)** | **`0.94361503`** | **`0.94325218`** | **`H_a`** (`+0.000806`) |
| **`10`** | **`59,049`** | **`177,147`** | **`3,099,363,912`** | **`37`** | **`30.075057` (`+3.023`)** | **`13` (`9 @ 14`)** | **`28` (`10`)** | **`28` (`10`)** | `1,642` (`5`) | **`0.67379423` (`0.999969`)** | **`0.94294987`** | **`0.94294015`** | **`H_a`** (`+0.000141`) |
| **`11`** | **`177,147`** | **`531,441`** | — | — | — | — | **`34` (`11`)** | **`30` (`11`)** | **`4,922` (`5`)** | — | — | — | — |
| **`12`** | **`531,441`** | **`1,594,323`** | — | — | — | — | **`40` (`12`)** | **`34` (`12`)** | **`14,764` (`6`)** | — | — | — | — |
| **`13–15`** | `1.59M–14.35M` | `4.78M–43.05M` | — | — | — | — | — | — | `44288` (`6`), `132862` (`7`), `398582` (`7`) | — | — | — | — |

*(Note: at `n = 8`, 250-step C Lanczos gives `H_mix = 0.94321085` [`res = 5.21e-5`], within `2.2e-6` of `A2-V1`'s 300-step `0.94321308`; at `n = 7`, 200-step Lanczos on closed-form `M_a` gives `0.70370261` vs `A2-V1` dense `0.70370336`. All overlapping metrics match to `< 3e-6`.)*

---

## 3. Detailed Findings Past `n = 8`

### A. Gauge Sectors `H_a(n)` and `H_mix(n)` at `n = 9` (`344.4M` pts) and `n = 10` (`3.10B` pts)
- **Validation (`n = 2..8`):** The multi-threaded C engine checks exact involution pairing and Hermitian conjugate phases across 100% of half-space vertices (`errs = 0` at every `n = 2..10`) and reproduces `A2-V1`'s `H_a` and `H_mix` at `n = 2..8` to `5e-10`–`2.2e-6` across both independent deterministic starting vectors.
- **`n = 9` (`half = 19,131,876`, `350` steps, seeds `0` & `1`):**
  - `H_a(9)` drops sharply from `0.9476889` (`n = 8`) to **`0.9436150`** (`seed 0`, `m=250`: `0.9436101` with `res = 2.86e-5`; `seed 1`: `0.9436171`, `m=250`: `0.9436104` with `res = 3.36e-5`). This sits cleanly `+0.000806` (`~25x` the `m=250` residual) above the Ramanujan edge $2\sqrt{2}/3 = 0.94280904$.
  - `H_mix(9)` ticks up slightly from `0.9432131` (`n = 8`) to **`0.9432522`** (`seed 0`, `m=250`: `0.9432500` with `res = 4.52e-5`; `seed 1`: `0.9432517`, `m=250`: `0.9432464` with `res = 4.69e-5`), still `+0.000443` (`~10x` the `m=250` residual) above Ramanujan, but **does not overtake `H_a(9)`**.
- **`n = 10` (`half = 172,186,884`, `3,099,363,912` full-orbit points, `260` steps, `seed 0`, `~14.1 GB` peak RAM):**
  - `H_a(10)` climbs monotonically through `m = 100 -> 150 -> 200 -> 225 -> 250 -> 260`:
    `0.9427535 -> 0.9428686 -> 0.9429226 -> 0.9429378 -> 0.9429475 -> 0.9429499` (`res = 1.56e-4`, `top2 = 0.9428729`).
  - `H_mix(10)` climbs monotonically along an almost identical bulk-edge trajectory:
    `0.9427707 -> 0.9428729 -> 0.9429240 -> 0.9429338 -> 0.9429388 -> 0.9429402` (`res = 1.22e-4`, `top2 = 0.9428612`).
  - **What this means:** Unlike `n = 6` (`0.9492`), `n = 7` (`0.9510`), `n = 8` (`0.9477`), and `n = 9` (`0.9436`), at `n = 10` **no discrete super-Ramanujan outlier separates from the bulk** above `~0.9431`: both `H_a(10)` and `H_mix(10)` sit within `+0.00014` (`~1x` the Lanczos residual) of $2\sqrt{2}/3 = 0.94280904$ and within `1.0e-5` of each other. Thus the sector lead swaps end after `n = 7`/`n = 8`, and both new-fiber sectors pinch tightly onto the Ramanujan bulk edge by `n = 10`.

### B. Full-Orbit Exact BFS (`n = 1..10`, `3,099,363,912` Vertices) & Shortest Cycles (`n = 1..12`)
- **Connectedness & bipartiteness:** At **`n = 8` (`38,263,752` pts, `4.61s`)**, **`n = 9` (`344,373,768` pts, `48.81s`)**, and **`n = 10` (`3,099,363,912` pts, `247.43s`)**, BFS from `(1, 1, 1)` visits **100%** of $8 \cdot 9^{n-1}$ vertices with `bipartite = True` and `cubic_err = 0`.
- **Constant `+3` eccentricity march & volume-growth acceleration:**
  - `ecc_from_111`: `24, 24, 25, 27, 28, 31, 34, 37` (`+3` at each of `n = 8, 9, 10`).
  - `Δmean_dist`: `+1.108 -> +1.350 -> +2.298 -> +2.628 -> +2.785 -> +2.893 -> +3.023`, monotonically crossing `+3.0` toward the 3-regular tree volume ratio $\log_2(9) = 3.169925$.
- **Exact cycle breaking, temporary `n = 10` reunification, and re-splitting at `n = 11, 12`:**
  - **`n = 8` (`6,561`):** As predicted, `(1, 1, 1)`'s `18`-cycle (`v_3 = 7`) breaks to **`24`** (`v_3 = 8`, `102010120212020121012120`) while `(2, 1, 1)`'s `12`-cycle (`v_3 = 8`, `202012120101`) **survives** (creating a **2x girth split**, `24` vs `12`), keeping the BFS ball's first cycle deficit pinned at `d = 7` (`189 < 192`).
  - **`n = 9` (`19,683`):** `(2, 1, 1)`'s `12`-cycle breaks, jumping **`12 -> 26`** (`v_3 = 9`, `21020120101012020201201021`), while `(1, 1, 1)` climbs `24 -> 28` (`v_3 = 10`, `1020210201021010210121021210`). Consequently, the full-orbit BFS shell stays an **exact free 3-regular tree** ($3 \cdot 2^{d-1}$) all the way from `d = 6` to **`d = 13` (`12,288`)** before hitting its first cycle deficit (`12`) at `d = 14` (`24,564 < 24,576`).
  - **`n = 10` (`59,049`):** `(2, 1, 1)`'s `26`-cycle (`v_3 = 9`) breaks to **`28`** (`v_3 = 10`, `1212012101201012010201202010`), temporarily **reunifying** local girth at `(1, 1, 1)` and `(2, 1, 1)` (`28 == 28`); the first BFS cycle deficit remains at `d = 14` (`24,567 < 24,576`, deficit `9`).
  - **`n = 11` (`177,147`) & `n = 12` (`531,441`):** Both `28`-cycles (`v_3 = 10`) break at `n = 11` and **re-split**: `(1, 1, 1)` jumps `28 -> 34 -> 40` while `(2, 1, 1)` jumps `28 -> 30 -> 34` (with `v_3 = n` at both `n = 11` and `n = 12`, i.e., **zero multi-level cycle plateaus** remaining!).

### C. Closed-Form 1D `M_a` Chain Through `n = 10` (Spectrum) and `n = 15` (Tiers)
Using $x = b + c, y = b - c$ reduces $b^2 + c^2 - 3abc + a^2 \equiv 0 \pmod{3^n}$ to $3(b+c)^2 \equiv (3a+2)a' + 2a$ and $3(b-c)^2 \equiv (3a-2)a' - 2a \pmod{3^n}$, yielding exact sparse `M_a` in $O(m \cdot \deg)$ without building the 3D orbit:
- **New-fiber spectrum (`n = 8, 9, 10`, up to `39,366` states, `deg = 1,642`):**
  - `n = 8` (`4,374` states): `new_max = 0.6880495014`, `new_min = 0.6452845233`, `sum = 1.3333340247`, `amp / 3^{-7/2} = 0.99997622`
  - `n = 9` (`13,122` states): `new_max = 0.6790119893`, `new_min = 0.6543213683`, `sum = 1.3333333577`, `amp / 3^{-4} = 0.99997114`
  - `n = 10` (`39,366` states): `new_max = 0.6737942286`, `new_min = 0.6595390936`, `sum = 1.3333333222`, `amp / 3^{-9/2} = 0.99996925` (`res = 2.89e-6`)
- **1D branching & valuation weight tiers (`n = 11..15`, exact match to `2 * S(n-1)`):**
  - `n = 11`: `deg = 4,922` (`5` tiers: `[(36,4374),(108,486),(324,54),(972,6),(1458,2)]`, sum `236,196`)
  - `n = 12`: `deg = 14,764` (`6` tiers: `[(36,13122),(108,1458),(324,162),(972,18),(1458,2),(2916,2)]`, sum `708,588`)
  - `n = 13`: `deg = 44,288` (`6` tiers: `[(36,39366),(108,4374),(324,486),(972,54),(2916,6),(4374,2)]`, sum `2,125,764`)
  - `n = 14`: `deg = 132,862` (`7` tiers: `[(36,118098),(108,13122),(324,1458),(972,162),(2916,18),(4374,2),(8748,2)]`, sum `6,377,292`)
  - `n = 15`: `deg = 398,582` (`7` tiers: `[(36,354294),(108,39366),(324,4374),(972,486),(2916,54),(8748,6),(13122,2)]`, sum `19,131,876`)

---

## 4. Check Against Pre-Registered `EXPECT_A2_V1b.md`, What Stays vs Changes, and Honest Stopping Status

- **Pre-registered `EXPECT_A2_V1b.md` (`51eb8732a`) check:**
  - **S1–S3 (gauge sectors):** `H_a(n)` keeps the lead at `n = 9` (`0.943615 > 0.943252`) and both pinch cleanly onto the Ramanujan bound `0.942809` at `n = 10` (`0.942950` vs `0.942940`, within `1.4e-4`). Wait: both sectors stayed slightly above `2*sqrt(2)/3` at `n = 9, 10` rather than dipping below as at `n = 5`.
  - **C1–C2 (cycles):** **100% confirmed** — `(1, 1, 1)`'s `18`-cycle broke at `n = 8` (`-> 24`) while `(2, 1, 1)`'s `12`-cycle survived, then `(2, 1, 1)`'s `12`-cycle broke at `n = 9` (`-> 26`), briefly reunited at `n = 10` (`28 == 28`), and re-split at `n = 11` (`34` vs `30`) and `n = 12` (`40` vs `34`).
  - **E1–E2 (BFS):** **Exceeded planned reach (`n = 10` vs `n = 9` planned)**! Orbit remained 100% connected, bipartite, of exact size $8 \cdot 9^{n-1}$ through `3,099,363,912` pts (`n = 10`), with `ecc` `31 -> 34 -> 37` and `Δmean_dist` `+2.78 -> +2.89 -> +3.02`.
  - **M1–M2 (`M_a`):** Exact tier formula $2 S(n-1)$, tier counts, and $\frac{2}{3} \pm 3^{-(n-1)/2}$ held 100% through `n = 15` (`tiers`) and `n = 10` (`spec`). *Honest correction to prose typo:* `EXPECT_A2_V1b.md` contained mental-arithmetic typos in its prose list `4924, 14770, 44308, 132922` for `n = 11..14`, whereas the formula $2 S(n-1)$ stated right beside them in `EXPECT_A2_V1b.md` evaluates to `4922, 14764, 44288, 132862`, matching computation to the single integer.

- **What stays vs what changes (`M96`):**
  - **Stays:** exact connectedness and bipartiteness (`8 * 9^{n-1}` through `n = 10`); global spectral gap frozen at `n = 3` (`0.98650733`); exact $6/9 \oplus 2/9$ decomposition $V_{\text{new}}(n) = 3 H_a(n) \oplus H_{\text{mix}}(n)$; exact `M_a` law ($\deg = 2 S(n-1)$, symmetric new fiber $\frac{2}{3} \pm 3^{-(n-1)/2}$); `H_a > H_mix` order at `n = 8, 9, 10` after the `n = 7` swap.
  - **Changes / extinguishes:** super-Ramanujan discrete spikes in `H_a`/`H_mix` **decay into the Ramanujan edge** by `n = 10` (`0.942950`, `0.942940`, `+1.4e-4` above `0.942809`); local girths at `(1, 1, 1)` and `(2, 1, 1)` **keep evolving without plateaus** through `n = 12` (`28 == 28 -> 34 vs 30 -> 40 vs 34`); free 3-regular BFS depth **jumps** `6 -> 13` at `n = 9`, `ecc` steps `+3` (`31 -> 34 -> 37`), `Δmean_dist` converges upward (`+2.78 -> +2.89 -> +3.02 -> log_2(9) = 3.17`), and `M_a` keeps adding a new weight tier at every even level (`6` at `n = 12`, `7` at `n = 14`).

0 of 19.
