# Card A2-V1 — Listening Further to Voice 1 on the 3-Adic Markoff Tower (`M95`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-02`
- **Stopping Verdict (Object's Own Terms):** **NOT YET SILENT through Markoff mod `6,561` (`n = 8`, Trace mod `19,683`, `38,263,752` points).** Every level pushed past Voice 1's mod `243` (`n = 5`) revealed genuinely new behaviour — most sharply: (1) the `n = 5` sub-Ramanujan dip (`0.936741 < 2*sqrt(2)/3 = 0.942809`) was a **one-level transient**, rebounding strictly **above** Ramanujan at `n = 6` (`0.949198`), `n = 7` (`0.951025`), and `n = 8` (`0.947689`); (2) an **exact $9\times$-reduced orthogonal gauge decomposition** $V_{\text{new}}(n) = 3 H_a(n) \oplus H_{\text{mix}}(n)$ over $M_{3^{n-1}}$ splits the new fiber into a `6/9` 1-trit $O(2)$ bundle and a `2/9` mixed-trit $U(1)$ magnetic Laplacian that **swap the spectral lead at `n = 7` (`H_mix` overtakes `H_a`) and again at `n = 8` (`H_a` reclaims the lead)**; (3) local girth breaks vertex homogeneity for the first time at `n = 6` (`(1,1,1)` jumps `12 -> 18` while `(2,1,1)` stays at `12` through `n = 8`); (4) eccentricity breaks out of `24–25` (`25 -> 27 -> 28`); and (5) `M_a` opens a new 3-adic valuation weight tier at every even `n` (`4 -> 8 -> 22 -> 62 -> 184 -> 548 -> 1,642`).
- **Firewall:** Strictly data-free, object-terms only, **0 of 19**, **no Claim Card** (per `M95`), **zero edits outside `relays/`**.

---

## 1. Custody & Artifacts

| Artifact | Path | Commit / SHA-256 (first 16 hex) |
|---|---|---|
| Pre-registered expectations (prior to all `n >= 6` runs) | `relays/a2_v1_voice1_tower/EXPECT_A2_V1.md` | `006ee6e30` / `5f6b6303405a5040` |
| Standalone deterministic script (`n = 1..7` full orbits, `n = 2..8` gauge sectors, `n = 4..10` `M_a`) | `relays/a2_v1_voice1_tower/a2_v1_tower.py` | `60e2b26e779efb45` |
| Raw JSON output & hash | `relays/a2_v1_voice1_tower/a2_v1_out.json` + `OUTPUT_SHA256.txt` | `756edd4e511df657` |
| This report | `relays/a2_v1_voice1_tower/REPORT_A2_V1.md` | (this commit) |

**Modulus convention (dual-labeled throughout):** Every point $(x, y, z) = (3a, 3b, 3c)$ on the trace orbit of $(3, 3, 3) \pmod{3^{n+1}}$ corresponds bijectively to $(a, b, c) \pmod{3^n}$ on $a^2 + b^2 + c^2 \equiv 3 a b c \pmod{3^n}$ starting at $(1, 1, 1)$. Voice 1 (`voice1_3adic_bridge.py`) ran `n = 1..5` (Markoff mod `3..243` = Trace mod `9..729`, sizes `8..52,488`). Here we extend through `n = 6` (Markoff `729` / Trace `2,187`, `472,392` pts), `n = 7` (Markoff `2,187` / Trace `6,561`, `4,251,528` pts), `n = 8` (Markoff `6,561` / Trace `19,683`, `38,263,752` pts, exact gauge sectors), and `n = 10` (Markoff `59,049`) for `M_a`.

---

## 2. Master Table Across the 3-Adic Tower (`n = 1..8`, `8` to `38,263,752` Points)

Ramanujan edge for 3-regular `T_V`: $2\sqrt{2}/3 = 0.9428090416$.

| `n` | Markoff `3^n` | Trace `3^{n+1}` | `|O| = 8*9^{n-1}` | `ecc` (`T_V = W_s`) | `mean_dist` (`Δ`) | `cyc(1,1,1)` (`v_3` life) | `ball min cyc` (`v_3` life) | `M_a` deg | `M_a` new max (`-2/3` / `3^{-(n-1)/2}`) | `H_a(n)` (`6/9` $O(2)$) | `H_mix(n)` (`2/9` $U(1)$) | **Full `λ_new(T_V)`** [lead] | `vs Ram` | `λ_new(W_sym)` (`gap_W/gap_V`) |
|---:|---:|---:|---:|---:|---|---:|---:|---:|---|---:|---:|---|---:|---|
| `1` | `3` | `9` | `8` | `3` | `1.5000` | `4` (`1`) | `4` (`1`) | `1` | `0.333333` | — | — | `0.33333333` | `-0.609476` | `0.50000000` (`0.75`) |
| `2` | `9` | `27` | `72` | `8` | `4.6389` (`+3.14`) | `6` (`3`) | `6` (`3`) | `2` | `0.833333` (`0.289`) | **`0.88191710`** | `0.66666667` | **`0.88191710`** [`H_a`] | `-0.060892` | `0.91143783` (`0.750000`) |
| `3` | `27` | `81` | `648` | `24` | `13.9907` (`+9.35`) | `6` (`3`) | `6` (`3`) | `2` | `0.979898` (`0.940`) | **`0.98650733`** | `0.95979508` | **`0.98650733`** [`H_a`] | `+0.043698` | `0.98988050` (`0.750000`) |
| `4` | `81` | `243` | `5,832` | `24` | `15.0988` (`+1.11`) | `12` (`5`) | `12` (`5`) | `4` | `0.858791` (`0.9983`) | **`0.94534774`** | `0.84220663` | **`0.94534774`** [`H_a`] | `+0.002539` | `0.95901080` (`0.750000`) |
| `5` | `243` | `729` | `52,488` | `25` | `16.4489` (`+1.35`) | `12` (`5`) | `12` (`5`) | `8` | `0.777694` (`0.9992`) | **`0.93674103`** | `0.92824023` | **`0.93674103`** [`H_a`] | **`-0.006068`** | `0.95255578` (`0.750000`) |
| **`6`** | **`729`** | **`2,187`** | **`472,392`** | **`27`** | **`18.7467` (`+2.30`)** | **`18` (`7`)** | **`12` (`8`)** | **`22`** | **`0.730815` (`0.99998`)** | **`0.94919752`** | `0.93742678` | **`0.94919752`** [`H_a`] | **`+0.006388`** | **`0.96189812` (`0.750000`)** |
| **`7`** | **`2,187`** | **`6,561`** | **`4,251,528`** | **`28`** | **`21.3747` (`+2.63`)** | **`18` (`7`)** | **`12` (`8`)** | **`62`** | **`0.703703` (`0.999991`)** | `0.94620361` | **`0.95102495`** | **`0.95102495`** [**`H_mix`**] | **`+0.008216`** | **`0.96326871` (`0.750000`)** |
| **`8`** | **`6,561`** | **`19,683`** | **`38,263,752`** | — | — | — | — | **`184`** | — | **`0.94768890`** | `0.94321308` | **`0.94768890`** [**`H_a`**] | **`+0.004880`** | — |

- Full-space Lanczos `full_new_T_V` matches `max(H_a, H_mix)` with **`0.0` discrepancy to all 8 digits** at every level `n = 2, 3, 4, 5, 6, 7` (certified Lanczos residuals `<= 1.37e-6` on full space through `4,251,528` points; `<= 5.3e-5` and dual-seed agreement `<= 7.3e-7` at `n = 8` on `38,263,752` points).

---

## 3. What Each Observable Does & the Exact Mechanisms Behind It

### A. New-Fiber Spectrum: Exact `6/9 (+) 2/9` Magnetic Gauge Splitting & Sector Crossovers (`n = 6, 7, 8`)
1. **Exact All-Level Orthogonal Decomposition (`n >= 2`):**
   Every point $p = (a_0, b_0, c_0) \in M_{3^{n-1}}$ lifts to a 9-point affine $\mathbb{F}_3^2$-fiber $a = a_0 + 3^{n-1} u$, $b = b_0 + 3^{n-1} v$, $c = c_0 + 3^{n-1} w$ constrained by $a_0 u + b_0 v + c_0 w \equiv q(p) \pmod 3$. The four lines of $\mathbb{P}^1(\mathbb{F}_3)$ split the 8D zero-sum fiber space into **four mutually orthogonal, $T_V$-invariant 2D real bundles** over $M_{3^{n-1}}$:
   $$V_{\text{new}}(n) = \underbrace{H_a(n) \oplus H_b(n) \oplus H_c(n)}_{3 \text{ isomorphic 1-trit } O(2) \text{ bundles } (6/9)} \;\oplus\; \underbrace{H_{\text{mix}}(n)}_{\text{1 pure } U(1) \text{ mixed-trit bundle } (2/9)}.$$
   - **On `H_a(n)` (`f(p, u, v, w) = Re(omega^u phi(p))`):** Because $3 b c \pmod{3^n}$ is independent of the top trits $(v, w)$, $V_1$ and $V_2$ fix $u$ identically (trivial transport), while $V_0$ reflects $u \mapsto \Delta_0(p) - u \pmod 3$ where $\Delta_0(p) = \lfloor ((3 b_0 c_0 - a_0) \bmod 3^n)/3^{n-1}\rfloor$ is the carry trit. Thus $H_a(n)$ is an exact real-symmetric $O(2)$ gauge operator on $M_{3^{n-1}}$ (with $V_1, V_2$ carrying zero magnetic flux along the pair cycles of length $4 \cdot 3^{n-2}$).
   - **On `H_mix(n)` (`f(p, u, v, w) = omega^{a_0 u - b_0 v} phi(p)`):** Every Vieta flip acts by a **pure complex linear $U(1)$ phase** (no conjugation!): $V_0 \phi(p) = \omega^{-a_0 \Delta_0(p)} \phi(V_0 p)$, $V_1 \phi(p) = \omega^{+b_0 \Delta_1(p)} \phi(V_1 p)$, $V_2 \phi(p) = \phi(V_2 p)$ (exact Hermitian since $a_0' \equiv -a_0$, $b_0' \equiv -b_0 \pmod 3$).
2. **What happens up the tower (`n = 5 -> 6 -> 7 -> 8`):**
   - The `n = 5` sub-Ramanujan dip (`0.93674103`) does **not** persist: `H_a(6)` rebounds above $2\sqrt{2}/3$ to **`0.94919752`** (`+0.006388`), while `H_mix(6) = 0.93742678` stays below.
   - At **`n = 7` (`4,251,528` pts)**, a **sector crossover** occurs for the first time: `H_a(7)` softens to `0.94620361`, while **`H_mix(7)` spikes to `0.95102495`** (`+0.008216` above Ramanujan, isolated gap above second mode `0.949633`). Eigenvector inspection (`exact_res = 2.50e-7`) shows a genuine mesoscopic wave (`eff_supp = 18.34%` of `M_{729}`'s half-space, `IPR = 2.31e-5`) concentrated **`8.3×` on the mod-27 locus `(19, 8, 8)`** and its symmetries.
   - At **`n = 8` (`38,263,752` pts)**, a **second crossover** reverses the lead: `H_mix(8)` drops to **`0.94321308`** (`+0.000404`, right on the Ramanujan edge), while **`H_a(8)` rises back to `0.94768890`** (`+0.004880` above Ramanujan).
3. **Exact All-Level `3/4` Spectral Map (`T_V` $\to$ `W_sym`):**
   For every $S_3$-symmetric eigenfunction $f$ of $T_V$ with eigenvalue $\lambda$, $g_\pm := f \pm V_2 f$ satisfy $4 W_{\text{sym}} g_\pm = (3\lambda \pm 1) g_\pm$ identically (4-line algebraic proof from $4 W_{\text{sym}} = V_1 S_{bc} + V_2 S_{bc} + V_0 S_{ac} + V_2 S_{ac}$), verified to `< 1e-14` across all `19` (`n=2`) and `127` (`n=3`) $S_3$-symmetric modes and explaining `gap(W_sym) / gap(T_V) = 0.750000` at every level `n = 1..7`.

### B. 1-Coordinate Lumped Chain `M_a`: Exact All-`n` Multi-Tier Law & $3^{-(n-1)/2}$ Contraction
- **100% Uniformity across all $2 \cdot 3^{n-1}$ states (proved for all $n$ and checked across all states through `n = 7`, `1,458` states):** Scaling $b = a \tilde{b}, c = a \tilde{c}$ puts $(\tilde{b} - \tilde{c})^2 = (3a-2)\tilde{t} - 1$ and $(\tilde{b} + \tilde{c})^2 = (3a+2)\tilde{t} - 1$ with $(3a - 2) \equiv 1$ and $(3a + 2) \equiv 2 \pmod 3$ independent of $a$.
- **Exact branching & weight tiers (matching Pre-Registered Prediction B1 to the single integer through `n = 10`):**
  $\deg(M_a; 3^n) = 2 S(n-1) = 2\big(1 + \sum_{k=1}^{\lfloor (n-2)/2 \rfloor} 3^{n-2-2k}\big)$:
  - `n = 4` (`mod 81`): `4` targets — `[(18, 2), (36, 2)]` (`2` tiers)
  - `n = 5` (`mod 243`): `8` targets — `[(36, 6), (54, 2)]` (`2` tiers)
  - `n = 6` (`mod 729`): **`22`** targets — `[(36, 18), (54, 2), (108, 2)]` (**`3` tiers**: new $v_3 = 4$ tier `108` outweighs ramified endpoints `54` by `2:1`!)
  - `n = 7` (`mod 2,187`): **`62`** targets — `[(36, 54), (108, 6), (162, 2)]` (`3` tiers)
  - `n = 8` (`mod 6,561`): **`184`** targets — `[(36, 162), (108, 18), (162, 2), (324, 2)]` (**`4` tiers**)
  - `n = 9` (`mod 19,683`): **`548`** targets — `[(36, 486), (108, 54), (324, 6), (486, 2)]` (`4` tiers)
  - `n = 10` (`mod 59,049`): **`1,642`** targets — `[(36, 1458), (108, 162), (324, 18), (486, 2), (972, 2)]` (**`5` tiers**)
- **New-fiber spectrum of `M_a`:** Global $\lambda_2(M_a) = 0.9798975403$ stays frozen at `C_{18}`, while the new-fiber spectrum is strictly symmetric around the lazy weight `2/3` ($\lambda_{\max} + \lambda_{\min} = 4/3$ to `10` digits at every `n = 2..7`) and contracts exponentially as $\lambda_{\text{new}}(M_a; 3^n) = \frac{2}{3} \pm 3^{-(n-1)/2}(1 - O(3^{-n}))$ (`ratio = 0.9983, 0.9992, 0.999979, 0.999991` at `n = 4..7`).

### C. Cycles, Local Girth Inhomogeneity, and Eccentricity Breakout
- **Pair-cycle `(V_0 V_1)` from `(1, 1, 1)`:** Exact $4 \cdot 3^{n-1}$ (`4, 12, 36, 108, 324, 972, 2,916`).
- **Shortest simple cycles & first local-girth symmetry breaking at `n = 6`:**
  - Through `(1, 1, 1)`: `4` (`1010`, Z-lift `v_3 = 1`) $\to$ `6` (`120120`, `v_3 = 3`, `n = 2, 3`) $\to$ `12` (`101202012120`, `v_3 = 5`, `n = 4, 5`) $\to$ **`18`** (`102102021021210210`, `v_3 = 7`, `n = 6, 7`), jumping at every even level.
  - Meanwhile, at its immediate neighbor `(2, 1, 1)`, the 12-cycle `202012120101` closes in $\mathbb{Z}$ with **`v_3 = 8`** (surviving through `n = 6, 7, 8` and breaking only at `n = 9`, Markoff mod `19,683`). Thus `n = 6` (`mod 729`) is the first level where `(1, 1, 1)` and `(2, 1, 1)` have different local girths (`18` vs `12`).
- **Eccentricity breakout:** `ecc_from_111(T_V)` does **not** freeze at `24–25`: it climbs `24 -> 24 -> 25 -> 27 -> 28` (`n = 3..7`), while `mean_dist` steps accelerate `+1.11 -> +1.35 -> +2.30 -> +2.63` toward $\log_2(9) = 3.17$ as the volume `8 * 9^{n-1}` overtakes the mod-27 radius-24 bottleneck. `W_sym` has **identically** the same BFS shells from `(1, 1, 1)` as `T_V` at every level `n = 1..7`.

---

## 4. Summary: What Stays, What Changes, and When to Stop

- **What stays invariant up the tower:**
  1. Single connected bipartite orbit of exact size $8 \cdot 9^{n-1}$ (`abc mod 3` bipartition);
  2. Global spectral bottleneck frozen at `n = 3` (Markoff `27`): $\lambda_2(T_V) = 0.98650733$, $\lambda_2(W_{\text{sym}}) = 0.98988050$, $\lambda_2(M_a) = 0.97989754$;
  3. Exact $S_3$-uniform `M_a` law ($\deg = 2 S(n-1)$, new-fiber $\frac{2}{3} \pm 3^{-(n-1)/2}$);
  4. Exact `V_new(n) = 3 H_a(n) (+) H_mix(n)` gauge decomposition, exact $(3\lambda \pm 1)/4$ `T_V -> W_sym` spectral map, identical `T_V`/`W_sym` BFS shells from `(1, 1, 1)`, and exact pair-cycle $4 \cdot 3^{n-1}$.
- **What keeps changing (so `"nothing new from mod N on"` is NOT reached through `n = 8`, Markoff `6,561` / Trace `19,683`):**
  1. The two competing new-fiber gauge sectors `H_a(n)` and `H_mix(n)` both sit **above** the Ramanujan bound at `n = 6, 7, 8` and **swap the spectral lead twice** (`H_a -> H_mix` at `n = 7`, `H_mix -> H_a` at `n = 8`);
  2. Local girth at `(1, 1, 1)` vs `(2, 1, 1)` diverges at `n = 6` (`18` vs `12`), with `(2, 1, 1)`'s `12`-cycle surviving through `n = 8` and breaking at `n = 9`;
  3. `M_a` adds a new valuation weight tier at every even `n` (`3` tiers at `n = 6`, `4` at `n = 8`, `5` at `n = 10`);
  4. Eccentricity and mean distance break out of the `24–25` bottleneck and accelerate upward (`25 -> 27 -> 28`).
- **Pre-registered expectations check (`EXPECT_A2_V1.md`):** `B1` (`M_a` branching `22, 62, 184, 548, 1642` and exact multi-tier weights) held to the single integer; `E1` and `S1` held; open listening questions `B2, B3, E2, E3, S2` uncovered the uniform `M_a` proof + $3^{-(n-1)/2}$ decay, eccentricity breakout, `(1,1,1)` vs `(2,1,1)` girth divergence, the exact `6/9 (+) 2/9` gauge decomposition, and the `n = 6` Ramanujan rebound + `n = 7/8` `H_mix`/`H_a` sector crossovers.

0 of 19.
