# Card M124 (Blind, P-931, 0 of 19): All That Can Stand, If All That Can Stand Does

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Pre-registered expectations commit:** `bdfcd8e84` ([EXPECTATIONS.md](EXPECTATIONS.md), committed & pushed before any code was written or run; untouched since)
- **Blind & scope discipline:** `0 of 19` (strictly data-free). Main's sealed answer (`91039678...`) was NOT read.
- **Verification script & outputs:**
  - [m124_all_that_can_stand.py](m124_all_that_can_stand.py)
  - [m124_all_that_can_stand_run.json](m124_all_that_can_stand_run.json)
  - [m124_B2085_spectrum_by_role.plate-data.json](m124_B2085_spectrum_by_role.plate-data.json) (`seat_data_problems == []`)
  - [m124_ND_comeback_regimes.plate-data.json](m124_ND_comeback_regimes.plate-data.json) (`seat_data_problems == []`)

---

## Executive Answers (All of It, Wanted or Not)

Taking `B2085`'s standing changes of $\Omega^\bullet(X_1) \otimes \Lambda^\bullet(\mathbb{C}^5)$ (law $d$ and measure $\mu$ kept, closed odd history $X_1$ with no axis, $N = 5$, $D = 4$) as a closed list (`225` total components: Q-even $\mathbf{24} \oplus \overline{\mathbf{40}}$ [`64`], Q-odd $\overline{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$ [`65`], I-even $3\times(\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})$ [`48`], I-odd $3\times(\mathbf{1} \oplus \mathbf{10} \oplus \overline{\mathbf{5}})$ [`48`]):

1. **Question 1 — Complete census by role (forces, half-spin matter, scalars), multiplicity, $\mathrm{SU}(5)$ irrep, and hand:**
   - **Forces (spin-1 gauge bosons):** Constructing the exact `112`-dimensional Lie algebra $\mathfrak{g}_{\text{even}} = (\mathbb{C}^3 \otimes \Lambda^{\text{odd}}(\mathbf{5})) \rtimes (\mathbf{24} \oplus \overline{\mathbf{40}})$ (`jacobi_err = 3.40e-15`):
     - Its `112 × 112` Killing form has **exact rank `24`**, nonzero strictly on $S_1 = \mathbf{24} = \mathfrak{su}(5)$ and identically **`0.00e+00`** on the `88`-dimensional radical $\mathfrak{r} = \overline{\mathbf{40}} \oplus \mathcal{I}_{\text{even}}$, which is **2-step nilpotent** (`max |[r,[r,r]]| = 2.78e-16`) and non-reductive — so $\overline{\mathbf{40}} \oplus 3\times(\mathbf{5} \oplus \overline{\mathbf{10}})$ **cannot** be Yang–Mills forces.
     - Its exact center $Z(\mathfrak{g}_{\text{even}})$ has **dimension `3`**, supported strictly on $3 \times \Lambda^5 = 3 \times \mathbf{1}$ (`err = 0.00e+00`). Thus the maximal reductive subalgebra is $\mathfrak{su}(5) \oplus \mathfrak{u}(1)^3$: **`1 × 24`** (the $\mathrm{SU}(5)$ gauge force, at $X_1$-degree `0`), plus at most **`3 × 1`** completely decoupled dark $\mathrm{U}(1)$ photons (acting with identically `0` charge on all matter $\mathcal{I}_{\text{odd}}$ — and living at $X_1$-degree $p = 1$, so geometrically 4D scalars rather than 4D gauge vectors $A_\mu$).
   - **Half-spin matter (spin-1/2 chiral Weyl fermions):**
     - **With `M122`'s $\mathfrak{g}_{\text{even}}$-closure + 4D anomaly cancellation:** **unique maximal** anomaly-free set = **`3 × (1_R ⊕ 10_R ⊕ 5bar_R)`** (`48` Right-handed Weyl fermions; all `65` Left-handed components of $S(0|5)_{\text{odd}}$ are killed by $A_3 \neq 0$).
     - **Without `M122` closure ($\mathrm{SU}(5)$ anomaly alone):** *"whatever can stand does stand"* is **ambiguous between two incompatible maximal sets** — `3 × (1_R ⊕ 10_R ⊕ 5bar_R)` (`48` Weyl states) vs `3×1_R ⊕ 2×10_R ⊕ 3×5bar_R ⊕ 1×5bar_L` (`43` Weyl states, trading one chiral generation for a vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ pair), while $\mathbf{45}_L$ and $\overline{\mathbf{15}}_L$ remain excluded.
   - **Scalars (spin-0):** Bosons carry zero perturbative anomaly, so **every standing even change** can stand as a 4D scalar (no hand):
     - From Q-even ($p = 0$): **`1 × 24`** (if allowed as a scalar beside the force) and **`1 × 40bar`**;
     - From I-even ($p = 1$): **`3 × 5`**, **`3 × 10bar`**, and **`3 × 1`**;
     - Total: **`112` scalar components** (`88` if $\mathbf{24}$ is force-only).

2. **Question 2 — Parting strong from weak by itself, giving mass, and couplings (by the volume vs in general):**
   - **Parting strong from weak by itself ($\mathrm{SU}(5) \to S(\mathrm{U}(3) \times \mathrm{U}(2))$):** Exact algorithmic $\mathrm{SU}(5) \to \mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y$ weight branching proves that **ONLY `1 × 24`** contains a nontrivial $(\mathbf{1}, \mathbf{1})_0$ singlet (capable of breaking $\mathrm{SU}(5)$ cleanly to $G_{\text{SM}}$ by itself!). Neither $\overline{\mathbf{40}}$, $\mathbf{5}$, $\overline{\mathbf{10}}$, nor $\mathbf{1}$ can break $\mathrm{SU}(5)$ to $G_{\text{SM}}$ (in particular, $\overline{\mathbf{40}}$ contains **zero** $(\mathbf{1}, \mathbf{1})_0$ AND **zero** $(\mathbf{1}, \mathbf{2})_{\pm 1/2}$ Higgs doublets!).
   - **Giving mass & couplings (exact Weyl-$S_5$ invariant counts on `3 × (1_R ⊕ 10_R ⊕ 5bar_R)`):**
     - **By the Berezin–de Rham volume ($\int_{X_1}\int d^5\theta$, letter degree sum $k_1 + k_2 + k_3 = 5$, form degree sum $p_1 + p_2 + p_3 = 3$, holomorphic without $\Phi^\dagger$):**
       - **`3 × 5` ($k = 1$):** couples ONLY to $\mathbf{10}_R \otimes_s \mathbf{10}_R$ (`u`-masses, `2+2+1=5`) and $\mathbf{1}_R \otimes \overline{\mathbf{5}}_R$ ($\nu$-Dirac masses, `0+4+1=5`). **It CANNOT couple to $\mathbf{10}_R \otimes \overline{\mathbf{5}}_R$ (`2+4=6 > 5`) — so $d$-quarks and charged leptons $e$ get ZERO mass by the volume alone!**
       - **`3 × 10bar` ($k = 3$):** couples ONLY to $\mathbf{1}_R \otimes \mathbf{10}_R$ (`0+2+3=5`).
       - **`3 × 1` ($k = 5$):** couples ONLY to $\mathbf{1}_R \otimes_s \mathbf{1}_R$ ($\nu^c$ Majorana masses, `0+0+5=5`).
       - **`24` and `40bar` ($p = 0$):** **ZERO** volume couplings to matter $\otimes$ matter.
       - *Sharp generation-index obstruction:* On flat `(LP)^3`, the raw exterior wedge $K_i \wedge K_j \wedge K_k \propto \varepsilon_{ijk}$ is antisymmetric in $(i, j)$ and **kills** both symmetric couplings $\mathbf{10}_{(i}\mathbf{10}_{j)}\mathbf{5}_k$ and $\mathbf{1}_{(i}\mathbf{1}_{j)}\mathbf{1}_k$ unless a metric contraction on $TX_1$ is used!
     - **In general (allowing $\Phi^\dagger$ and all $\mathrm{SU}(5)$-invariant renormalizable Yukawas):**
       - **`3 × (5, 5^†)`:** couples to $\mathbf{10}_R \mathbf{10}_R \mathbf{5}$ ($u$), $\mathbf{10}_R \overline{\mathbf{5}}_R \mathbf{5}^\dagger$ ($d, e$), and $\mathbf{1}_R \overline{\mathbf{5}}_R \mathbf{5}$ ($\nu$-Dirac) — gives **all SM Dirac masses** (with `3` Higgs doublets!).
       - **`3 × 1`:** gives $\nu^c$ Majorana masses via $\mathbf{1}_R \mathbf{1}_R \mathbf{1}$.
       - **`3 × (10bar, 10bar^†)`:** couples to $\mathbf{1}_R \mathbf{10}_R \overline{\mathbf{10}}$ and antisymmetric $\overline{\mathbf{5}}_{[i}\overline{\mathbf{5}}_{j]} \overline{\mathbf{10}}^\dagger$ ($B/L$-violating, no SM-neutral VEV).
       - **`24` and `40bar`:** **STILL ZERO** renormalizable Yukawa couplings to standing matter (`24, 40, 40bar` never appear in $\Lambda^{\text{even}} \otimes \Lambda^{\text{even}}$!). Both couple to scalars via $\Phi^\dagger \mathbf{24} \Phi$ (multiplicity `2` on $\mathbf{24}, \overline{\mathbf{40}}$ and `1` on $\mathbf{5}, \overline{\mathbf{10}}$), and via higher-dimensional operators $\mathbf{24}$ reproduces `B2086` §3 (splitting $\alpha_1, \alpha_2, \alpha_3$ and $d \neq e$ under every term!).

3. **Question 3 — What is there that nobody has seen, and whether anything keeps it light or heavy:**
   - **Unseen particles:**
     - *Forces:* **`12` $X, Y$ leptoquark bosons** in $\mathbf{24}$ (+ `3` dark $\mathrm{U}(1)$'s if $3 \times \mathbf{1}$ were gauged);
     - *Matter:* **`3` right-handed neutrinos** $3 \times \mathbf{1}_R$ (plus a vector-like $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ if `M122` closure is dropped);
     - *Scalars (`110` of `112` slots unseen!):* **`1 × 24`**, **`1 × 40bar`** (including colored sextets $(\overline{\mathbf{6}}, \mathbf{2})_{+1/6}$, octets $(\mathbf{8}, \mathbf{1})_{+1}$, and doubly charged states in $(\mathbf{1}, \mathbf{2})_{-3/2}$), **`3 × 10bar`** ($B/L$-violating!), **`3` color triplets $(\mathbf{3}, \mathbf{1})_{-1/3}$ + `2` extra Higgs doublets** in `3 × 5`, and **`3 × 1`**.
   - **Mass protection:**
     - **NOTHING keeps any scalar light** (exact bare $\mathrm{SU}(5)$-invariant mass term $\Phi^\dagger \Phi$ exists for **every** scalar irrep: `bare_mass = 1` for all 5) **and NOTHING forces them heavy** — the full gauge hierarchy and doublet–triplet splitting problems hit with `3` triplets, `3` doublets, `3` $\overline{\mathbf{10}}$'s, `1` $\overline{\mathbf{40}}$, and `1` $\mathbf{24}$ all having free masses!
     - **NOTHING keeps $3 \times \mathbf{1}_R$ ($\nu^c$) light** (bare Majorana mass `1_R * 1_R(sym) = 1`, allowed even in 7D by `B2083`!).
     - $M_{X,Y} \sim g_5 \langle \mathbf{24} \rangle$ is a free scale.
     - **ONLY the `45` chiral charged fermions `3 × (10_R ⊕ 5bar_R)`** have **`0`** bare $\mathrm{SU}(5)$-invariant masses and are strictly protected (kept light until EWSB)!

4. **Question 4 — Can the principle be used on an open list, in the plain theory, or for non-change fields?**
   - **NO — on any open (infinite) list, *"whatever can stand does stand"* diverges to infinity and loses all predictive power:**
     - **Plain 4D $\mathrm{SU}(5)$ theory:** Infinitely many scalars (every irrep in arbitrary multiplicity), infinitely many anomaly-free fermions ($n \times (\mathbf{10} \oplus \overline{\mathbf{5}})$ for all $n \to \infty$, plus all self-conjugate irreps and all vector-like pairs $R \oplus \overline{R}$), and infinitely many extra gauge groups!
     - **Non-change fields on $X_1$:** By `B2076` (`M112`), the infinite tower of first-order elliptic $\mathrm{O}(3)$ blocks $B_\ell^\pm$ ($\ell = 0, 1, 2, \dots \to \infty$, net hand $\pm(\ell+1)$), arbitrary flat bundles, arbitrary $\mathrm{SU}(5)$ representations, and arbitrary $p$-forms are all allowed — again diverging to infinity!
   - **Conclusion:** *"Whatever can stand does stand"* **cannot replace** `B2085`'s closed-list assumption; it produces a finite spectrum **only because** *"fields are the changes of the one algebra"* already restricts the candidate pool to a finite closed list!

5. **Question 5 — If nothing is shut out by hand, do other numbers of further dimensions $D$ or of letters $N$ come back?**
   - **YES — BOTH come back!**
     - **Other numbers of letters $N$:**
       - Every **even $N \ge 4$** stands with charged (self-conjugate/vector-like) ideal matter $3 \times \Lambda^{\text{even}}(\mathbf{N})_R$ in **all $D = 4, 8, 12, 16, \dots$**;
       - Every **odd $N \ge 5$** ($N = 5, 7, 9, \dots$) stands with **chiral charged** ideal matter in all $(N-3)/2$ dimensions **$D \in \{4, 8, \dots, 2N - 6\}$** ($N = 5 \to \{4\}$, $N = 7 \to \{4, 8\}$, $N = 9 \to \{4, 8, 12\}$, ...). Thus $N = 5$ is **not** forced — it is only the *smallest* $N$ with chiral charged anomaly-free matter!
     - **Other numbers of further dimensions $D$ (even at $N = 5$!):**
       - Dropping *"chiral charged matter must stand"* lets **every even $D = 2, 4, 6, 8, 10, 12, \dots$** stand: in $D = 8, 12, 16, \dots$, the $\mathrm{SU}(5)$ force + all scalars + `3 × 1_R` neutral fermions stand without anomaly (plus $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ if `M122` closure is dropped); in $D = 2, 6, 10, \dots$, the bosonic sector (plus $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ without `M122` closure) stands!
       - Dropping *"no further fields"* (allowing Green–Schwarz $p$-forms outside `B2085`'s changes) brings back **every $D = 12, 16, 20, \dots$** even WITH full chiral charged `3 × (10_R ⊕ 5bar_R)` (and **$D = 8$** too if the half-turn $h$ is used, `M109` / `B2075`)!
     - Thus $D = 4$ at $N = 5$ remains unique **only** if one keeps both *"fields are `B2085`'s changes only (no Green–Schwarz $p$-forms)"* AND *"chiral charged matter must stand"*.

---

## 1. Verified Tables ([m124_all_that_can_stand.py](m124_all_that_can_stand.py))

### 1.1 Exact SM branching, bare masses, and Yukawa couplings of all five even standing irreps ($N = 5, D = 4$)

| Even irrep (mult, origin) | $(\mathbf{1}, \mathbf{1})_0$? | $(\mathbf{1}, \mathbf{2})_{\pm 1/2}$? | Bare mass $\Phi^\dagger\Phi$ | $\Phi^\dagger\mathbf{24}\Phi$ | Volume Yukawas ($k_1+k_2+k_3=5$, holo) | General Yukawas (with $\Phi^\dagger$) | Exact SM decomposition |
|---|---|---|---:|---:|---|---|---|
| **`24`** (`×1`, Q-even $p=0$) | **YES** *(breaks $\mathrm{SU}(5)\to G_{\text{SM}}$)* | No | `1` | `2` | **none** | **none** | $(\mathbf{8},\mathbf{1})_0 \oplus (\mathbf{1},\mathbf{3})_0 \oplus (\mathbf{1},\mathbf{1})_0 \oplus (\mathbf{3},\mathbf{2})_{-5/6} \oplus (\overline{\mathbf{3}},\mathbf{2})_{+5/6}$ |
| **`40bar`** (`×1`, Q-even $p=0$) | No | No | `1` | `2` | **none** | **none** | $(\mathbf{1},\mathbf{2})_{-3/2} \oplus (\overline{\mathbf{3}},\mathbf{3})_{-2/3} \oplus (\overline{\mathbf{3}},\mathbf{1})_{-2/3} \oplus (\overline{\mathbf{6}},\mathbf{2})_{+1/6} \oplus (\mathbf{3},\mathbf{2})_{+1/6} \oplus (\mathbf{8},\mathbf{1})_{+1}$ |
| **`5`** (`×3`, I-even $p=1$) | No | **YES** *(gives mass!)* | `1` | `1` | $\mathbf{10}_R \mathbf{10}_R$ (sym; killed by raw $\varepsilon_{ijk}$), $\mathbf{1}_R \overline{\mathbf{5}}_R$ (**no $d, e$!**) | $+\,\mathbf{10}_R \overline{\mathbf{5}}_R \mathbf{5}^\dagger$ ($u, d, e, \nu$) | $(\mathbf{3},\mathbf{1})_{-1/3} \oplus (\mathbf{1},\mathbf{2})_{+1/2}$ |
| **`10bar`** (`×3`, I-even $p=1$) | No | No | `1` | `1` | $\mathbf{1}_R \mathbf{10}_R$ | $+\,\overline{\mathbf{5}}_{[i}\overline{\mathbf{5}}_{j]}\overline{\mathbf{10}}^\dagger$ ($B/L$-violating) | $(\mathbf{1},\mathbf{1})_{-1} \oplus (\overline{\mathbf{3}},\mathbf{2})_{-1/6} \oplus (\mathbf{3},\mathbf{1})_{+2/3}$ |
| **`1`** (`×3`, I-even $p=1$) | Trivial | No | `1` | `0` | $\mathbf{1}_R \mathbf{1}_R$ (sym; killed by raw $\varepsilon_{ijk}$) | $\mathbf{1}_R \mathbf{1}_R$ ($\nu^c$ Majorana) | $(\mathbf{1},\mathbf{1})_0$ |

### 1.2 Exact $(N, D)$ survival census (`N = 1..10`, even `D = 2..16`; see [m124_ND_comeback_regimes.plate-data.json](m124_ND_comeback_regimes.plate-data.json))

| $N$ | Nothing shut out (bosons / neutrals allowed) | Charged ideal matter (incl. self-conjugate, no GS) | **Chiral charged ideal matter (no GS)** | $N = 5$ chiral charged **with GS $p$-forms** |
|---:|---|---|---|---|
| `1, 2, 3` | `2, 4, 6, 8, 10, 12, 14, 16` | `[]` | `[]` | — |
| `4, 6, 8, 10` | `2, 4, 6, 8, 10, 12, 14, 16` | `4, 8, 12, 16` *(real / vector-like)* | `[]` | — |
| **`5`** | `2, 4, 6, 8, 10, 12, 14, 16` | **`[4]`** | **`[4]`** | **`4, 12, 16, ...`** *(+ `8` with $h$)* |
| `7` | `2, 4, 6, 8, 10, 12, 14, 16` | `4, 8` | **`4, 8`** | — |
| `9` | `2, 4, 6, 8, 10, 12, 14, 16` | `4, 8, 12` | **`4, 8, 12`** | — |

---

## 2. Pre-Registered Expectations Scorecard (`bdfcd8e84`)

| Expectation | Pre-registered prediction | Verified result | Verdict |
|---|---|---|---|
| **E1 (Q1)** | `112`-dim $\mathfrak{g}_{\text{even}}$ has `rank(Killing)=24` (`su(5)`), `88`-dim nilpotent radical, `3`-dim center $3\times\Lambda^5$; matter = `3×(1_R+10_R+5bar_R)` unique maximal under `M122` (two incompatible maximals without); all `112` (`88` w/o `24`) even components can stand as scalars | Verified directly (`jacobi_err=3.40e-15`, `rank=24`, `max_B_rad=0.00e+00`, `dim Z=3`, exact maximal sets `[48]` vs `[43, 48]`) | **PASS** |
| **E2 (Q2)** | Only `24` has `(1,1)_0`; only `5` has `(1,2)_{+1/2}`; volume kills $d, e$ masses (`2+4=6>5`) and raw $\varepsilon_{ijk}$ kills symmetric `10*10*5` & `1*1*1`; general allows $u,d,e,\nu$; `24, 40bar` have zero Yukawas to matter | Verified by algorithmic SM branching and exact Weyl-$S_5$ singlet counts | **PASS** |
| **E3 (Q3)** | Unseen: `12` $X/Y$, `3` $\nu^c$, `110` extra scalars; bare masses allowed for all scalars and $\nu^c$, none for `3×(10_R+5bar_R)` | Verified (`bare_mass=1` for all 5 scalars and `1_R*1_R`; `0` for `10_R, 5bar_R`) | **PASS** |
| **E4 (Q4)** | Principle diverges to $\infty$ on open lists (plain $\mathrm{SU}(5)$ and non-change fields $B_\ell^\pm$ on $X_1$); relies on `B2085`'s closed list | Confirmed explicitly | **PASS** |
| **E5 (Q5)** | Both other $N$ (all odd $N \ge 5$ chiral, all even $N \ge 4$ real) and other $D$ (bosons/neutrals in all even $D$; GS $p$-forms in $D = 12, 16, \dots$ at $N=5$) come back | Confirmed across $N = 1 \dots 10$, $D = 2 \dots 16$ | **PASS** |
| **E6 (Scope)** | Blind, `0 of 19`, zero data touched | Strictly data-free, blind maintained | **PASS** |
