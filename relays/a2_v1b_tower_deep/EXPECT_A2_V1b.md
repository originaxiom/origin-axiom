# Card A2-V1b — Pre-Registered Expectations: Pushing Voice 1 Past `n = 8` on the 3-Adic Markoff Tower (`M96`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Protocol:** Expectations committed **prior** to running any computation at `n = 8` BFS/cycles, `n = 9` (`344,373,768` pts), `n = 10` (`3,099,363,912` pts), or `M_a` beyond `n = 10`. Strictly data-free, object-terms only, **no Claim Card**, **0 of 19** (per `M96` and the author's pure-listening rule).

---

## 1. Machine Ceiling & Planned Reach (`64 GB RAM`, `16` Threads, `clang -O3 -pthread`)

| Observable | Previous reach (`A2-V1`) | Planned reach (`A2-V1b`) | Max orbit size |
|---|---|---|---|
| Exact gauge sectors `H_a(n)` & `H_mix(n)` | `n = 2..8` (`38.26M` pts) | **`n = 2..10`** (`172.19M` half-space at `n = 10`) | **`3,099,363,912` (3.10B pts)** |
| Full-orbit BFS eccentricity, mean distance, shells, bipartiteness | `n = 1..7` (`4.25M` pts) | **`n = 1..9`** (C multi-threaded on-the-fly/table BFS) | **`344,373,768` (344.4M pts)** |
| Shortest simple cycles at `(1, 1, 1)` & `(2, 1, 1)` + $\mathbb{Z}$-lift `v_3` lifetimes | `n = 1..7` | **`n = 1..10`** (checking exact breaking of `18`-cycle at `n = 8` & `12`-cycle at `n = 9`) | `3.10B` pts |
| 1-coord lumped chain `M_a` branching & weight tiers | `n = 1..10` | **`n = 1..14`** (Markoff mod `4,782,969`) | `M_a` states to `3,188,646` |
| 1-coord lumped chain `M_a` new-fiber spectrum | `n = 2..7` | **`n = 2..9`** (`13,122` states at `n = 9`) | — |

---

## 2. Pre-Registered Predictions & Open Listening Questions

### A. Competing New-Fiber Gauge Sectors `H_a(n)` (`6/9`, $O(2)$) vs `H_mix(n)` (`2/9`, $U(1)$) at `n = 9` and `n = 10`
- **Baseline (`n = 2..8`, vs Ramanujan edge $2\sqrt{2}/3 = 0.94280904$):**
  - `H_a`: `0.8819 -> 0.9865 -> 0.9453 -> 0.9367 (dip) -> 0.9492 -> 0.9462 -> 0.9477`
  - `H_mix`: `0.6667 -> 0.9598 -> 0.8422 -> 0.9282 -> 0.9374 -> 0.9510 (leads!) -> 0.9432`
- **Open listening questions S1–S3 (no forced thesis):**
  - **(S1)** Do `H_a(n)` and `H_mix(n)` trade the lead again at `n = 9` or `n = 10`, or does `H_a` hold the lead through `n = 9, 10` (e.g. if `H_mix` peaks only at $n \equiv 3 \pmod 4$)?
  - **(S2)** Do both sectors stay above the Ramanujan bound $2\sqrt{2}/3 = 0.94280904$ at `n = 9` and `n = 10`, or does either dip below it again, or drift monotonically down toward $2\sqrt{2}/3$?
  - **(S3)** We will verify our C implementation bit-for-bit against `A2-V1`'s Python values at `n = 2..8` (`< 1e-6`), and run two independent deterministic starting vectors at `n = 9` (and certified Lanczos residuals at `n = 9` and `n = 10`).

### B. Shortest Simple Cycles at `(1, 1, 1)` and `(2, 1, 1)` (`n = 8, 9, 10`)
- **Falsifiable Prediction C1 (from `A2-V1`'s exact $\mathbb{Z}$-lift `v_3` valuations):**
  - At **`n = 8`** (Markoff `6,561`): `(1, 1, 1)`'s `18`-cycle `102102021021210210` (`v_3 = 7`) **breaks**, jumping to a strictly longer shortest cycle through `(1, 1, 1)`, while `(2, 1, 1)`'s `12`-cycle `202012120101` (`v_3 = 8`) **survives**.
  - At **`n = 9`** (Markoff `19,683`): `(2, 1, 1)`'s `12`-cycle `202012120101` **breaks**, jumping to a strictly longer shortest cycle through `(2, 1, 1)`.
- **Open listening question C2:** What are the exact new shortest cycle lengths, words, and $\mathbb{Z}$-lift `v_3` lifetimes at `(1, 1, 1)` and `(2, 1, 1)` for `n = 8, 9, 10`? Does the even-`n` stepping law (`4, 6, 12, 18, ...`) continue at `(1, 1, 1)` (e.g. `24` at `n = 8, 9`, or another length)? Do `(1, 1, 1)` and `(2, 1, 1)` stay different in local girth, or reunite?

### C. Full-Orbit BFS Eccentricity & Distance Profile at `n = 8` (`38.26M` pts) and `n = 9` (`344.37M` pts)
- **Prediction E1:** Full orbit stays a single connected bipartite component of exact size $8 \cdot 9^{n-1}$ at `n = 8` (`38,263,752`) and `n = 9` (`344,373,768`).
- **Open listening question E2:** Following `ecc = 24, 24, 25, 27, 28` and `Δmean_dist = +1.11, +1.35, +2.30, +2.63`, we expect `ecc` to keep rising at `n = 8` and `n = 9` (around `30–32` at `n = 8`, `33–35` at `n = 9`) and `Δmean_dist` to approach the 3-regular volume growth rate $\log_2(9) = 3.169925$.

### D. 1-Coordinate Lumped Chain `M_a` (`n = 8..14`)
- **Falsifiable Prediction M1 (Exact tier law):** Branching degree from $a = 1$ continues as $\deg = 2 S(n - 1)$ (`n = 8..14`: `184, 548, 1642, 4924, 14770, 44308, 132922`), opening one new 3-adic valuation weight tier at every even level (`4` tiers at `n = 8, 9`; `5` at `n = 10, 11`; `6` at `n = 12, 13`; `7` at `n = 14`).
- **Falsifiable Prediction M2 (New-fiber contraction):** `M_a` new-fiber top/bottom eigenvalues at `n = 8` (`4,374` states) and `n = 9` (`13,122` states) remain symmetric around `2/3` (`sum = 4/3`) and follow $\frac{2}{3} \pm 3^{-(n-1)/2}(1 - O(3^{-n}))$ (`~0.6880499` at `n = 8`, `~0.6790123` at `n = 9`).

### E. Stopping Criterion (`M96`)
- Name explicitly everything that changes and everything that stays at `n = 8, 9, 10`, and state honestly whether `"nothing new from level N on"` is reached or whether the tower is still showing new behaviour at our machine's ceiling.

0 of 19.
