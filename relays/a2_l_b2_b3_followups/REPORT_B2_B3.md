# Pure Listening Follow-Up `A2-L-B2-B3` — Extended Report for `H16` (Product Replacement $\Gamma_n(G)$) and `H17` (Heisenberg Prime Tower) (`0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Custody:** Pre-registered expectations in [EXPECT_B2_B3.md](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_b2_b3_followups/EXPECT_B2_B3.md) committed prior (`f5e3243dc`); standalone driver [a2_l_b2_b3.py](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_b2_b3_followups/a2_l_b2_b3.py); raw JSON [b2_b3_out.json](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_b2_b3_followups/b2_b3_out.json) (`sha256: 2c9a9267117d506a...`, [OUTPUT_SHA256.txt](file:///Users/dri/.gemini/antigravity/scratch/origin-axiom-stage3-branch/relays/a2_l_b2_b3_followups/OUTPUT_SHA256.txt)); two `plate-data/1` files attached beside the output (`b2_spectral_gap_plate.json`, `b3_heisenberg_gap_plate.json`).
- **Firewall:** Strictly pure mathematics in the objects' own terms, **no Claim Card**, **0 of 19**.

---

## 1. Module B2 (`H16`) — Product Replacement Graphs $\Gamma_n(G) = \operatorname{Epi}(F_n, G) / \operatorname{Aut}(G)$

### Full Census Table (`n = 2, 3, 4`, Orders `6` to `168`)

| `n` | Group `G` | `|G|` | `|Aut(G)|` | `Aut`-classes | `T`-systems | Component sizes (diams) | Norm. gap $1-\lambda_2$ | `n=2` Commutator orders `[a,b]` (`conj_disj`) |
|---:|---|---:|---:|---:|---:|---|---:|---|
| `2` | `S_3, D_4, D_5, D_6` | `6..12` | `6..20` | `3` | `1` | `[3]` (`[1]`) | `1.500000` | `[3]` / `[2]` / `[5]` / `[3]` (`True`) |
| `2` | `Q_8` | `8` | `24` | `1` | `1` | `[1]` (`[0]`) | `—` | `[2]` (`True`) |
| `2` | `A_4` | `12` | `24` | `4` | `1` | `[4]` (`[1]`) | `1.333333` | `[2, 3]` (`True`) |
| `2` | `2T = SL(2,3)` | `24` | `24` | `16` | `1` | `[16]` (`[3]`) | `0.373805` | `[3, 4, 6]` (`True`) |
| `2` | `S_4` | `24` | `24` | `9` | `1` | `[9]` (`[2]`) | `0.729844` | `[2, 3, 4]` (`True`) |
| `2` | `A_5` | `60` | `120` | `19` | **`2`** | **`[10, 9]`** (`[2, 3]`) | `0.600000` | `[[5], [3]]` (`True`) |
| `2` | `2I = SL(2,5)` | `120` | `120` | `76` | **`2`** | **`[40, 36]`** (`[5, 6]`) | `0.188286` | `[[10], [6]]` (`True`) |
| `2` | `S_5` | `120` | `120` | `57` | **`3`** | **`[24, 18, 15]`** (`[4, 4, 3]`) | `0.197645` | `[[2], [3], [5]]` (`True`) |
| `2` | **`PSL(2, 7)`** | `168` | `336` | `57` | **`4`** | **`[18, 16, 16, 7]`** (`[4, 4, 3, 2]`) | `0.193025` | **`[[3], [4], [4], [7]]` (`False`!)** |
| `3` | `S_3, Q_8, D_4..D_6, A_4, 2T, S_4` | `6..24` | `6..24` | `14..520` | **`1`** | single component (`diam 2..6`) | `0.108..0.667` | — |
| `3` | **`A_5`** | `60` | `120` | **`1,668`** | **`1`** | **`[1,668]`** (`[7]`) | **`0.106316`** | **(`A_5`'s `[10, 9]` split heals at `n = 3`!)** |
| `4` | `S_3, Q_8, D_4, A_4` | `6..12` | `6..24` | `140..840` | **`1`** | single component (`diam 4..6`) | `0.158..0.286` | — |
| `4` | **`2T`** | `24` | `24` | **`13,440`** | **`1`** | **`[13,440]`** (`[7]`) | **`0.146807`** | — |

- **Three concrete structural behaviours heard in B2:**
  1. **Rank-3 stabilization (`n = 2 -> 3`):** `A_5`'s `2`-component split (`10 + 9` at `n = 2`) **heals completely into one connected $T$-system of `1,668` classes at `n = 3`** (`diam = 7`, spectral gap `0.106316`), and all tested groups at `n = 3` and `n = 4` (`2T`: `13,440` classes) remain connected.
  2. **Failure of commutator class separation at `PSL(2, 7)` (`n = 2`):** While commutator conjugacy class `[a, b]` cleanly separates `A_5` (`[5]` vs `[3]`), `2I` (`[10]` vs `[6]`), and `S_5` (`[2], [3], [5]`), in **`PSL(2, 7)` (`T_sys = 4`: `[18, 16, 16, 7]`)**, **both size-`16` components share commutator order `4` and the same commutator conjugacy class** (`comm_conj_disjoint = False`).
  3. **All `D_m` (`m >= 3`) collapse to `3` classes at `n = 2`**, while at `n = 3` dihedral gaps decay rapidly (`0.248 -> 0.214 -> 0.108`) whereas `2T` retains gap `0.215` (`n = 3`) and `0.147` (`n = 4`).

---

## 2. Module B3 (`H17`) — Heisenberg Prime Tower `H_g(p)` at `g = 1` (`p = 2..19`) and `g = 2` (`p = 2, 3, 5`)

| Rank `g` | Prime `p` | Directions `p^{2g}-1` | `[W_+, W_-] = 0` | `fix(C_3)` | $\lambda_2(T)$ | Gap `1 - \lambda_2` (`p * gap` at `g=1`) | `C_3` halving defects `(2m_2, 2m_4)` |
|---:|---:|---:|:---:|---:|---:|---|---|
| `1` | `2` | `3` | `True` | `0` | `0.000000` | `1.000000` (`2.00`) | `(36, 1296)` |
| `1` | **`3`** | `8` | `True` | **`2`** | `0.500000` | `0.500000` (`1.50`) | **`(0, 0)` (exact halving; also `2m_6 = 0`)** |
| `1` | `5` | `24` | `True` | `0` | `0.745356` | `0.254644` (`1.27`) | `(-96, -5760)` |
| `1` | `7` | `48` | `True` | `0` | `0.804738` | `0.195262` (`1.37`) | `(-288, -16704)` |
| `1` | `11` | `120` | `True` | `0` | `0.872678` | `0.127322` (`1.40`) | `(-720, -46080)` |
| `1` | `13` | `168` | `True` | `0` | `0.891710` | `0.108290` (`1.41`) | `(-1008, -63936)` |
| `1` | `17` | `288` | `True` | `0` | `0.903092` | `0.096908` (`1.65`) | `(-1728, -108288)` |
| `1` | `19` | `360` | `True` | `0` | `0.918202` | `0.081798` (`1.55`) | `(-2160, -134784)` |
| `2` | `2` | `15` | `True` | `0` | `0.777778` | `0.222222` | `(-732, -405936)` |
| `2` | **`3`** | `80` | `True` | **`8`** | `0.818736` | `0.181264` | **`(-2520, -1203552)` (halving BREAKS at `g=2`!)** |
| `2` | `5` | `624` | `True` | `0` | `0.888089` | `0.111911` | `(-11088, -2687808)` |

- **Two decisive behaviours heard in B3:**
  1. **Gap scaling of the parabolic `W_6` walk at `g = 1`:** Unlike full $\operatorname{SL}(2, \mathbb{Z})$ Cayley graphs (bounded spectral gap as $p \to \infty$), the `C_3`-symmetrized parabolic transvection walk `W_6` has **decaying gap `~ 1.5 / p`** across `p = 3..19`, while `[W_+, W_-] = 0` holds identically at every prime `p = 2..19` and every `g = 1, 2`.
  2. **Halving is strictly `(g = 1, p = 3)`:** Even though `fix(C_3) = 3^g - 1` (`2` at `g = 1`, `8` at `g = 2`, spanning the 1-eigenspace $\mathbb{F}_3^g \setminus \{0\}$) persists at `(g = 2, p = 3)`, the `C_3` even-moment halving defect `t_0 - 4^k t_1` is **non-zero** at `(g = 2, p = 3)` (`-2520`, `-1203552`), isolating exact moment halving specifically to `(g = 1, p = 3)`.

0 of 19.
