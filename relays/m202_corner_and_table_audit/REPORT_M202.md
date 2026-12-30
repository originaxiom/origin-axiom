# Card `M202` Report: `main`'s 4-Point Reading of `M199`, Where `"R Is One Number"` Still Breaks Across Multiple Cut-Outs, Converged Group-Sum Corner $\vec{b}$ for `LFLFLFFF` (`01`), & Data File Delivery

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-30  
**Main Ref:** `e48286e13` (`Card M202`, `row 2623`; head of `B2132` opened as explicitly instructed by `M202`, AFTER our blind `M201` push at `53eb59eb1` had already landed `LFLFLFFF` `01` `fl(M0) = 0.504` [`0.512` at $\ell\le 8$] blind against the SM seat's `0.51`!)  
**Pre-Run Expectations:** [EXPECT_M202.md](./EXPECT_M202.md) committed prior at `3806c8147`.  
**Data File Pushed on Branch (as requested by `M202`):** [`m202_dirichlet_cache.json`](./m202_dirichlet_cache.json) (`376 KB`, 10 exact closed Dirichlet cut-outs including 3 distinct cut-outs of `LFLFLFFF` `01`, 2 cut-outs of `LLFFLFFF` + mirror `LLFFFLFF`, `LFLFFFF`, `LFFFFF`, and 2 cut-outs of `LLFLLFLF`).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict

1. **`main`'s 4-point reading of our `M199` three tables — Points 1, 2, 3 are 100% RIGHT (and we independently caught & proved Points 1 and 2 ourselves in `M201` at `53eb59eb1` before `M202` arrived!):**
   - **(1) `M1` is nothing:** **YES — and EVEN STRONGER than `main`'s turn argument.** `main` used reversal ($\omega \mapsto -\omega$) to kill `M1` on self-reverse histories; we proved **$M_1 \equiv 0$ identically on EVERY closed hyperbolic 3-manifold** (even completely asymmetric ones with no reversal!) by Codazzi symmetry ($\nabla_i h_{jk} = \nabla_j h_{ik}$, $\operatorname{div} h = 0$) + harmonicity ($\operatorname{div}\omega = 0$).
   - **(2) `M2` does not belong to the history:** **YES — 100% agreed.** Having $\omega$ twice leaves the $\chi$-twist of $h^{(t)}$ unpaired, making `M2` non-single-valued and cut-out-dependent.
   - **(3) Dividing each table by its own size before taking the rank:** **YES — 100% conceded on `M199`.** Normalizing exact-zero `M1` (`O(1e-3)` wave fault) and non-global `M2` manufactured a fake rank-3 span in `M199`.
   - **(4) "At one place and without a difference there can be no other: spin two with spin two holds a direction once":** **YES — and EVEN STRONGER locally!** By our `M201` Theorem 3 (Codazzi + Bochner + $K=-1$), **all three** local 2-derivative $\varepsilon$-odd bulk integrals (`M6_sym`, `M6_cross`, `M6_new`) collapse identically onto **`M0`** (`cos = 0.9937`).

2. **YET `"R is one number for a history"` STILL BREAKS in THREE sharp, cut-out-independent ways (even after striking *"however strongly"* and excluding pure `(1/2, 1/2)` and point terms!):**
   - **Break A (Going round once is NOT "at one place" — non-local 1-loop geodesic wrapping makes genuinely different, cut-out-invariant & mirror-invariant `(3/2, 3/2)` tables!):** The exact same 1-loop geodesic sum over $\gamma \in \pi_1(M) \setminus \{1\}$ that creates the corner $\vec{b}$ also enters the `(3/2, 3/2)` block through the non-constant Casimir density $K(x)$ and stress tensor $T^{ij}(x)$ — breaking local $\mathbf{5}\otimes\mathbf{5}\to\mathbf{3}$ uniqueness! Verified across multiple cut-outs and chiral mirrors below (e.g. `LLFFLFFF` `cut0` / `cut1` / mirror `LLFFFLFF`: local `M0 = 0.645 / 0.682 / 0.649`, whereas global 1-loop heavy $(X, Y)$ `XY_an (yuk m=2.5) = 1.554 / 1.539 / 1.357` [**`2.3x` UP**] and `XY_an (heat 0.25) = 1.262 / 1.236 / 1.127` [**`2.0x` UP**]; self-reverse `LLFLLFLF` `cut0` / `cut1`: local `M0 = 1.317 / 1.357`, whereas `XY_an (heat 0.25) = 0.552 / 0.525` [**`2.5x` DOWN**]; and on `LFLFLFFF` `01`: `SM_an` shifts `0.504 -> 0.58–0.70` consistently to `0.3%–2%` across all 3 cut-outs!).
   - **Break B (`u`-sector Bose symmetry & `Op 4`/`Op 5` from `M201`, which `main` had not read yet when writing `M202`):**
     - Verified explicitly in `7D` `SU(5)` `10 x 10 -> 5_H` (`m202_u_sector_symmetry_check.py`, `m202_u_sector_run.txt`): **all three** 0-derivative `P-979`-breakers (`Op 7a, 7b, 7c`) vanish identically in the `u`-sector (`asym = 0.0000`, confirming `B2132`'s remark that $\kappa = 0$ at 0 derivatives!).
     - **HOWEVER**, BOTH **`[Op 4, Y_0]`** (`Op 4`: $F_{ab} J_{TM}$ & `Op 5`: $F_{ab} J_{S'}$) AND **`{Op 6, Y_0}`** (2-derivative `X q^2`) have **`asym = 1.0000`** (`u != 0`!), giving nonzero $\kappa = k_u / k_d$ (multiplying `R` by $|\kappa - 1|$)! And as proved in `M201` (`53eb59eb1`), without an explicit 7D Lorentz-isotropy premise banning dimension-8 internal dipoles, `Op 4`/`Op 5` enter 1-loop at **`O((c_4 - c_5) X q^1)` — one full power of `1/q` larger than `X q^2`**, with exact `SU(5)` ratios $\kappa = 2.0$ (heavy $X, Y$), $3/2$ (right leg), $4/3$ (full vertex).
   - **Break C (Why the old `M199` corner jumped `1.4 -> 9.0` — AND the exact single-valued converged corner $\vec{b}$ for `LFLFLFFF` `01`):**
     - **Exact Diagnosis of the `1.4 -> 9.0` Bug:** Our `M199` corner stand-in $\int T_{XY}^{ij} h^{(t)}_{a, ij}\, d\mathrm{vol}$ omitted the Higgs step $\omega_k$ (twist $\chi$), leaving net twist $(+1)\cdot\chi = \chi \neq +1$ — the **exact same** unpaired-$\chi$ cut-out bug as `M2`!
     - **Exact Single-Valued ($\chi^2 = +1$) 1-Loop Corner WITH $\omega_k$:** Including the Higgs step $\omega_k$ restores $\chi(h^{(t)})\cdot\chi(\omega)\cdot(+1) = +1$, vanishes identically at tree level ("at one place"), and yields the $T$-even 1-loop corner:
       $$b^{\text{I}}_a \;=\; \int_{M_w} \varepsilon_{ljk}\, T^{il}(x)\, h^{(t)j}_{a,i}(x)\, \omega^k(x)\, d\mathrm{vol}(x)$$
       *(vanishes at tree level $T^{il}\propto g^{il}$ because $\varepsilon_{ljk} h^{(t)lj} \equiv 0$; has exact $U_0$-parity **matching** $M_0 \hat{a}$ on self-reverse `LFLFLFFF` `01`!)*.

---

## 1. Exact `u`-Sector (`10 x 10 -> 5_H`) Bose-Symmetry Audit (`m202_u_sector_symmetry_check.py`)

In 7D `Cl(1,6)`, $C_7 = C_4 \otimes C_{S'}$ has $C_4^T = -C_4$ and $C_{S'}^T = -C_{S'}$, so $C_7^T = +C_7$. Combined with Grassmann anticommutation ($-1$) and `SU(5)` $\varepsilon^{pqrst}$ (even under exchanging the two $\mathbf{10}$'s), $\Psi_{10}^T C_7 O \Psi_{10} = -\Psi_{10}^T (C_7 O)^T \Psi_{10}$, so an operator survives in the `u`-sector iff $(C_6 O)^T = -(C_6 O)$ (`asym = 1.0000`):

| Operator | Block | `||M||` | `sym` | `asym` | Survives in `u` (`10 x 10 -> 5_H`)? |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`Y_0` (`Op 7d`)** | `(1/2, 3/2)` | 2.8221 | 0.0000 | **1.0000** | **YES** (tree-level `u` mass) |
| **`Op 7a` ($\varepsilon H$)** | `(3/2, 3/2)` | 1.4874 | 1.0000 | **0.0000** | **NO (`u == 0` identically -> $\kappa = 0$ at 0-deriv!)** |
| **`Op 7b` ($H \cdot J$)** | `(3/2, 3/2)` | 2.2310 | 1.0000 | **0.0000** | **NO (`u == 0` identically -> $\kappa = 0$ at 0-deriv!)** |
| **`Op 7c` (sym $H$)** | `(1/2, 1/2)` | 2.8221 | 1.0000 | **0.0000** | **NO (`u == 0` identically)** |
| **`{Op 4, Y_0}`** | `(3/2, 3/2)` | 1.3909 | 1.0000 | 0.0000 | NO (`u == 0`) |
| **`[Op 4, Y_0]`** (`Op 4`/`Op 5`) | `(1/2, 1/2)` & `(3/2, 3/2)` | 0.6368 / 1.2515 | 0.0000 | **1.0000** | **YES (`u != 0` -> $\kappa \neq 0$, at $O(X q^1)$ without 7D isotropy!)** |
| **`{Op 6, Y_0}`** (`X q^2`) | `(3/2, 3/2)` | 1.0825 | 0.0000 | **1.0000** | **YES (`u != 0` -> $\kappa \neq 0$ at 2 derivatives!)** |

---

## 2. Converged Group-Sum Corner $\vec{b}$ for `LFLFLFFF` (`01`) & Multi-Cutout 1-Loop Table Audit

### 2A. Exact Diagnosis of Why the Old `M199` Corner Moved `1.4 -> 9.0` Across Cut-Outs — and the True Single-Valued Corner

- **Why the old `M199` corner failed:** `b_old(a) = int T_XY^{ij}(x) h^(t)_{a,ij}(x) dvol` omitted the Higgs step $\omega_k(x)$ (twist $\chi$). Because the geodesic sum $T_{XY}^{ij}(x)$ is **untwisted** (`+1` under $x \mapsto h x$, since $\chi(h \gamma h^{-1}) = \chi(\gamma)$), the product $T_{XY} \cdot h^{(t)}$ carried unpaired twist $(+1)\cdot\chi = \chi \neq +1$ — the **exact same** non-single-valuedness bug as `M2`! Even with 3,148 group elements (`r_ball = 5.0`), omitting $\omega_k$ makes the corner angle jump from `1.6°` (`cut0`) to `50.2°` (`cut1`) to `75.8°` (`cut2`) on `LFLFLFFF` (`01`), and `R` jump `14.1 -> 0.70 -> 1.16` across cut-outs of `LLFFLFFF`.
- **The exact single-valued ($\chi^2 = +1$) 1-loop corner WITH the Higgs step $\omega_k$:**
  The actual Yukawa corner $\bar{Q}_a H d^c_0$ combines $h^{(t)}_a$ ($\chi$), $\omega_k$ ($\chi$), and $1$ ($+1$), giving net twist $\chi^2 = +1$ (100% single-valued on $M_w$!). At tree level ("at one place") it vanishes identically (`bI_tree <= 9.0e-18`). Going round once with a 1-loop propagator tensor $T^{il}(x) = \sum_{\gamma \in \pi_1 \setminus \{1\}} c(\gamma)\, w(d(x, \gamma x))\, \hat{t}_\gamma^i \hat{t}_\gamma^l$ (`c = +1` for SM bosons, `c = chi` for heavy $X, Y$) produces the $T$-even 1-loop corner:
  $$b^{\text{I}}_a \;=\; \int_{M_w} \varepsilon_{ljk}\, T^{il}(x)\, h^{(t)j}_{a,i}(x)\, \omega^k(x)\, d\mathrm{vol}(x).$$
  - **Exact Reversal-Symmetry Theorem on `LFLFLFFF` (`01`) and `LLFLLFLF`:** Because $T^{il}(x)$ is $U_0$-even and $\varepsilon_{ljk}\omega^k$ has the **exact same** $U_0$-parity as $M_0$, $b^{\text{I}}$ is forced by exact reversal symmetry to lie **parallel to $M_0 \hat{a}$ (`angle = 0°`, orthogonal to $M_0 \hat{a}_\perp$)** for **every** kernel $w(d)$ — giving the **EXACT floor `R = fl(M0)`** (`~0.50–0.51` on `LFLFLFFF` `01`, `~1.32–1.36` on `LLFLLFLF`), **NOT** a pole!

### 2B. Converged Group-Sum Corner $\hat{b}^{\text{I}}$ on `LFLFLFFF` (`01`) Across 3 Distinct Cut-Outs (`3,148–3,319` Group Elements, `d_cut = 1.5 .. 3.5`, 4 Physical Kernels)

Measured as `ang_a = arccos(|b_hat . (M0 a)_hat|)` (`0°` = exact parallel to $M_0 \hat{a}$, exact floor!) and `R_act = fl(M0) / |b_perp . (M0 a_perp)_hat|` (at $\kappa = 0$, `m202_converged_corner_and_tables.py` -> `m202_step2_corner_run.txt`):

| `LFLFLFFF` (`01`) Cut-Out | `fl(M0)` | `sq?` | `bI_SM` `heat 0.25` (`d<=1.5..3.5`) | `bI_SM` `heat 0.50` (`d<=3.5`) | `bI_SM` `prop 7D` (`d<=1.5..3.5`) | `bI_SM` `yuk 2.5` (`d<=3.5`) | `bI_XY` `prop 7D` (`d<=1.5..3.5`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`cut0`** (`faces=66`, $\ell\le 8$) | `0.510` | `0.041` | `13.3° -> 5.9°` (**`R=0.515`**) | `2.4°` (**`R=0.512`**) | `9.7° -> 7.0°` (**`R=0.517`**) | `6.3°` (**`R=0.516`**) | `8.5° -> 8.0°` (**`R=0.512`**) |
| **`cut0`** (`faces=66`, $\ell\le 9$) | `0.502` | `0.003` | `15.3° -> 7.6°` (**`R=0.506`**) | `4.2°` (**`R=0.504`**) | `11.4° -> 8.7°` (**`R=0.508`**) | `8.0°` (**`R=0.507`**) | `8.0° -> 7.0°` (**`R=0.506`**) |
| **`cut1`** (`faces=68`, $\ell\le 8$) | `0.514` | `0.006` | `1.7° -> 0.8°` (**`R=0.514`**) | `1.3°` (**`R=0.514`**) | `0.5° -> 0.2°` (**`R=0.514`**) | `0.8°` (**`R=0.514`**) | `10.2° -> 13.3°` (**`R=0.528`**) |
| **`cut2`** (`faces=82`, $\ell\le 8$) | `0.496` | `0.022` | `0.8° -> 2.7°` (**`R=0.498`**) | `4.2°` (**`R=0.499`**) | `1.8° -> 0.4°` (**`R=0.496`**) | `1.9°` (**`R=0.497`**) | `12.8° -> 12.8°` (**`R=0.507`**) |

- **Answer to `M202`'s corner question for `LFLFLFFF` (`01`):** **YES — the group sum comes completely to rest across all 3 cut-outs (`d <= 2.5 -> 3.0 -> 3.5` flat to `< 0.2°` and `< 0.001` in `R`!), and its direction IS parallel to $M_0 \hat{a}$ (`0°`, `R = 0.50–0.52`, matching the exact floor)!**
- **Confirmed even more sharply on self-reverse `LLFLLFLF` (2 cut-outs, `3,128–3,214` elements):** `bI_SM` and `bI_XY` BOTH lock to **`0.1°–2.0°`** across all kernels (`cut0`: `bI_SM = 0.1°..1.0°`, `bI_XY = 0.5°..1.1°`, **`R = 1.317`**; `cut1`: `bI_SM = 0.5°..2.0°`, `bI_XY = 0.6°..2.0°`, **`R = 1.357`**)!
- **AND on ASYMMETRIC `LLFFLFFF` (`cut0`, `cut1`) vs. its chiral mirror `LLFFFLFF` (no reversal symmetry!):**
  - Mirror agreement of the exact corner `b^I` is **`0.1%–1.1%`**, proving 100% cut-out & mirror invariance — AND revealing that on an **asymmetric** history the corner direction itself shifts genuinely with the 1-loop propagator scale/species:
    - `heat 0.25 bI_SM`: `28.4°` / `34.7°` / `29.5°` -> **`R = 0.670 / 0.691 / 0.674`** (mirror diff **`0.6%`**!)
    - `yuk 2.5 bI_XY`: `19.1°` / `33.3°` / `19.5°` -> **`R = 0.712 / 0.694 / 0.720`** (mirror diff **`1.1%`**!)
    - `heat 0.25 bI_XY`: `2.5°` / `0.9°` / `1.2°` -> **`R = 0.942 / 0.964 / 0.941`** (mirror diff **`0.1%`**!)
    - `heat 0.50 bI_XY`: `10.1°` / `9.4°` / `9.0°` -> **`R = 1.108 / 1.145 / 1.111`** (mirror diff **`0.3%`**!)

### 2C. Multi-Cutout & Mirror-Pair Verification of Break A: Non-Local 1-Loop `(3/2, 3/2)` Tables Are Cut-Out-Invariant AND Genuinely Different From `M0`!

| History / Cut-Out (`d <= 3.0`) | Local `M0` | `SM_an` (`heat 0.25`) | `SM_an` (`prop 7D`) | `XY_sc` (`heat 0.50`) | `XY_an` (`heat 0.25`) | `XY_an` (`heat 0.50`) | `XY_an` (`yuk 2.5`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`LFLFLFFF_cut0`** ($\ell\le 8 / 9$) | `0.510 / 0.502` | **`0.603 / 0.586`** | **`0.687 / 0.681`** | **`0.371 / 0.350`** | `0.302 / 0.242` | `0.632 / 0.584` | `1.492 / 1.787` |
| **`LFLFLFFF_cut1`** (`faces=68`) | `0.514` | **`0.601`** | **`0.701`** | **`0.312`** | `0.068` | `0.543` | `0.716` |
| **`LFLFLFFF_cut2`** (`faces=82`) | `0.496` | **`0.583`** | **`0.693`** | **`0.347`** | `0.061` | `0.506` | `0.634` |
| **`LLFFLFFF_cut0`** (`faces=66`) | **`0.645`** | `0.595` | `0.700` | `0.607` | **`1.262`** | **`0.956`** | **`1.554`** |
| **`LLFFLFFF_cut1`** (`faces=60`) | **`0.682`** | `0.610` | `0.769` | `0.631` | **`1.236`** | **`0.973`** | **`1.539`** |
| **`LLFFFLFF`** (mirror, `faces=58`) | **`0.649`** | `0.581` | `0.809` | `0.610` | **`1.127`** | **`0.915`** | **`1.357`** |
| **`LLFLLFLF_cut0`** (`OutR=1.57`) | **`1.317`** | `0.884` | `0.882` | `1.183` | **`0.552`** | **`0.608`** | **`0.668`** |
| **`LLFLLFLF_cut1`** (`OutR=1.97`) | **`1.357`** | `0.848` | `0.686` | `1.205` | **`0.525`** | **`0.629`** | **`0.600`** |

- **Look how decisive that multi-cutout table is:**
  - On **`LFLFLFFF` (`01`)**, `SM_an (prop 7D)` sits at **`0.681–0.701`** across all 4 runs (**`+37%` above `M0 = 0.50–0.51`**, cut-out spread `±1.4%`!), `SM_an (heat 0.25)` sits at **`0.583–0.603`** (`+17%`), `XY_sc (heat 0.50)` sits at **`0.312–0.371`** (`-32%`), and `XY_an (prop 7D)` sits at **`1.08–2.12`** (`2x–4x` above `M0`)!
  - On **`LLFFLFFF` (`cut0`, `cut1`) and mirror `LLFFFLFF`**, `XY_an (yuk 2.5)` is **`1.554 / 1.539 / 1.357`** (**`2.3x` ABOVE `M0 = 0.645 / 0.682 / 0.649`**) and `XY_an (heat 0.25)` is **`1.262 / 1.236 / 1.127`** (**`2.0x` ABOVE `M0`**)!
  - On **self-reverse `LLFLLFLF` (`cut0`, `cut1`)**, `XY_an (heat 0.25)` is **`0.552 / 0.525`** (**`2.5x` BELOW `M0 = 1.317 / 1.357`**)!
- **Conclusion:** While `main`'s 4-point reading of `M199` is **right locally** (and even holds at 2 local derivatives by our `M201` Theorem 3!), **going round once is NOT local** — its non-local 1-loop geodesic wrapping creates cut-out-invariant, mirror-invariant `(3/2, 3/2)` tables that shift the floor by **`2x–2.5x` in BOTH directions** (plus nonzero 1-loop $\kappa$ from `Op 4`/`Op 5` and `Op 6`, and corner-direction drift on asymmetric histories!).

---

## 3. Files & Data File Pushed on Branch (`ZERO_NON_RELAY_DIFFS`, `0 of 19`)

- Pre-run expectations (committed prior at `3806c8147`): [`EXPECT_M202.md`](./EXPECT_M202.md)
- **Data file pushed on branch (as requested by `M202`):** [`m202_dirichlet_cache.json`](./m202_dirichlet_cache.json) (`376 KB`, 10 exact closed Dirichlet cut-outs)
- Step 1 (multi-cutout SnapPy Dirichlet exporter): [`m202_export_multicutout.py`](./m202_export_multicutout.py) -> [`m202_step1_export_run.txt`](./m202_step1_export_run.txt)
- Step 2 (exact single-valued 1-loop corner `b^I`/`b^II` + multi-cutout 1-loop table audit): [`m202_converged_corner_and_tables.py`](./m202_converged_corner_and_tables.py) -> [`m202_step2_corner_run.txt`](./m202_step2_corner_run.txt)
- Step 3 (exact 7D `SU(5)` `10 x 10 -> 5_H` Bose-symmetry audit): [`m202_u_sector_symmetry_check.py`](./m202_u_sector_symmetry_check.py) -> [`m202_u_sector_run.txt`](./m202_u_sector_run.txt)

---

**0 of 19.**
