# Card AX-V3 — Cross-Leaf Move-Preserving Bijections Across the $3$-Adic Markoff Tower (`mod 27`, `mod 81`, `mod 243`)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `AX-V3` (`M80`, pure-listening follow-up to `Listening 37` lines `H69` and `H70`; data-free, `0 of 19`)
- **Check method:** expectations committed and pushed first (`EXPECTATIONS.md` at `36462c3fbe90`); recomputed independently across `mod 27`, `mod 81`, and `mod 243` (`ax_v3_cross_leaf_maps.py`, `ax_v3_run.json`).
- **Plate data (`plate-data/1`, validated with `plate.py`):**
  - `relays/ax_v3_cross_leaf_bijections/ax_v3_bijection_tiers_by_tower_level.plate-data.json`
  - `relays/ax_v3_cross_leaf_bijections/ax_v3_coordinatewise_share_by_orbit_size.plate-data.json`

---

## 1. Tower Summary (`mod 27`, `mod 81`, `mod 243`, Orbit Size $\le 1200$ + Large Orbits $\le 3600$)

Across all $N^3$ triples in $(\mathbb{Z}/N\mathbb{Z})^3$ for $N \in \{27, 81, 243\}$, the connected components of the four generators $(m_0, m_1, m_2, m_3) = (L, R, L^{-1}, R^{-1})$ coincide identically (`C0 == True`) with those of the six Markoff moves
$$m_0(x,y,z)=(x,z,xz-y),\quad m_1(x,y,z)=(z,y,yz-x),\quad m_2(x,y,z)=(x,xy-z,y),$$
$$m_3(x,y,z)=(xy-z,y,x),\quad m_4(x,y,z)=(y,yz-x,z),\quad m_5(x,y,z)=(xz-y,x,z)\pmod N.$$

| Quantity (`size <= 1200` census cutoff) | `mod 27` ($3^3$) | `mod 81` ($3^4$) | `mod 243` ($3^5$) |
|---|---:|---:|---:|
| Total orbits in $(\mathbb{Z}/N\mathbb{Z})^3$ | `118` | `489` | `1,971` |
| Orbits with `size <= 1200` (left out `> 1200`) | `112` (`6`) | `420` (`69`) | `1,299` (`672`) |
| Distinct $W$-spectra (`size <= 1200`) | `38` | `64` | `62` |
| Cross-leaf isospectral classes (`size <= 1200`) | `7` | `21` | `31` |
| Cross-leaf comparisons against class representative | `28` | `270` | `1,136` |
| **Move-coloured isomorphic pairs (`\phi \circ m_j = m_j \circ \phi`)** | **`28 / 28` (`100%`)** | **`270 / 270` (`100%`)** | **`1,136 / 1,136` (`100%`)** |
| Single-function coordinatewise pairs (`w_i = f(u_i)`) | `28 / 28` (`100%`) | `229 / 270` (`84.8%`) | `834 / 1,136` (`73.4%`) |
| — Tier 1: unit scaling on units, identity on non-units (`H70`) | `14` | `50` | `158` |
| — Tier 2a/2b/2e: fixed-point (`1`), signed-axis (`6`), nilpotent-$S_4$ (`24`) | `13` (`1+12+0`) | `52` (`1+39+12`) | `187` (`1+120+66`) |
| — Tier 2c/2d: residue-coset $3$-adic affine coordinatewise jets | `1` | `127` | `489` |
| Non-coordinatewise coupled move-preserving pairs (Tier 4) | `0` | `41` (`3` classes) | `302` (`6` classes) |

At `mod 27` and `mod 81`, all `7` and `21` class counts, orbit counts, coordinatewise counts (`229 / 270`), and unit-scaling counts (`50 / 270`) match `Listening 37` (`posthoc2_run.json`) identically.

---

## 2. What the Map Is Across All Coordinatewise Classes (`mod 81` and `mod 243`)

Every single-function coordinatewise cross-leaf bijection $\phi(x_0, x_1, x_2) = (f(x_0), f(x_1), f(x_2))$ across all `18` purely coordinatewise classes at `mod 81` and all `25` purely coordinatewise classes at `mod 243` (as well as all `9` cross-leaf move-isomorphism classes with `1200 < size <= 3600`: `1296`, `1944`, `2916`) obeys one exact rule:

1. **Fixed-point shift (`size 1`, `2` orbits on leaves `[0, 4]` at every level $3^n$):**
   $f(0) = 2$, sending $(0, 0, 0)$ to $(2, 2, 2)$.
2. **Signed single-axis maps (`size 6`, `(3^n - 1)/2` orbits: `13` at `mod 27`, `40` at `mod 81`, `121` at `mod 243`):**
   Every `6`-point orbit is $\{(0, 0, \pm a), (0, \pm a, 0), (\pm a, 0, 0)\}$ for $a \in \{1, \dots, (3^n - 1)/2\}$ on leaf $k \equiv a^2 \pmod{3^n}$. Because $x z = 0$ on every move in these orbits, $f(0) = 0, f(\pm a) = \pm b$ commutes with all six moves even when $v_3(a) \neq v_3(b)$ (jumping $3$-adic valuation across all quadratic-residue leaves).
3. **Residue-coset affine $3$-adic jets (`sizes 36, 48, 72, 108, 144, 216, 324, 432, 648, 972, 1152` and large classes `1296, 1944, 2916`):**
   Outside `size 24` (where $x z \equiv 0 \pmod N$ allows arbitrary odd permutations on $\{0, \pm a, \pm b\}$), **`100%` (`0` exceptions at `mod 27`, `mod 81`, or `mod 243`)** of single-function coordinatewise maps are **exact affine $3$-adic jets on residue cosets** $x \equiv r \pmod{3^a}$ ($1 \le a < n$):
   $$f(r + 3^a t) \equiv c_r + 3^a u_r t \pmod{3^n}.$$
   - **`H70` (`sizes 48, 432`):** Centered at $0$ on non-units ($f(x) = x$ for $3 \mid x$) and global unit scaling $f(x) = u x$ on units ($u \equiv 1 \pmod 3$ on `size 48`, covering all `27` leaves $k \equiv 1 \pmod 3$ at `mod 81` and all `81` leaves $k \equiv 1 \pmod 3$ at `mod 243`; $u \equiv 1 \pmod 9$ on the three `size 432` classes, `27` orbits each at `mod 243`).
   - **Global centered affine maps (`Tier 2c`, $f(x) \equiv u x + c \pmod{3^n}$ on the whole orbit domain):** Includes scaling centered at the conic singular point $(2, 2, 2)$, $f(x) \equiv 2 + u(x - 2) \pmod{81}$ with $u \equiv 1 \pmod 9$ (e.g. $f(x) \equiv 73 x + 18 \pmod{81}$ on `size 972` leaves `[13, 40, 67]`, where $(u x + c)(u z + c) - (u y + c) \equiv u(x z - y) + c \pmod{81}$ holds identically on $x, y, z \equiv 2 \pmod 3$), and linear scaling $f(3t) = 3 u t \pmod{3^n}$ on $3\mathbb{Z}/3^n\mathbb{Z}$ (`size 216` at `mod 81`, `8/8` global affine).
   - **Teichmüller-coset (`mod 3`) and higher-coset (`mod 9`, `mod 27`, `mod 81`) affine jets (`Tier 2d`):** On `sizes 144, 1152, 1296`, $f$ fixes each coordinate's mod-`3` Teichmüller center $\tau(x) \in \{0, +1, -1\}$ and scales the $3$-adic displacement $x - \tau(x)$ (`f(r + 3t) = r + 3 u_r t`); on `sizes 36, 72, 108, 324, 648, 972`, $f$ acts affinely on each occupied `mod 9`, `mod 27`, or `mod 81` coset.

| Orbit size (`mod 81` & `mod 243`, purely coordinatewise classes) | `mod 81` classes (`orbits`, dominant tier) | `mod 243` classes (`orbits`, dominant tier) |
|---|---|---|
| `1` | `1` class (`2` orbits, fixed-point shift `0 -> 2`) | `1` class (`2` orbits, fixed-point shift `0 -> 2`) |
| `6` | `1` class (`40` orbits, `31` leaves, signed-axis map) | `1` class (`121` orbits, `92` leaves, signed-axis map) |
| `36` | `1` class (`18` orbits, `[31, 58]`, global / `mod 9` affine) | `1` class (`18` orbits, `[85, 166]`, global / `mod 9` affine) |
| `48` | `1` class (`27` orbits, `27` leaves, Tier 1 unit scaling) | `1` class (`81` orbits, `81` leaves, Tier 1 unit scaling) |
| `72` | `1` class (`27` orbits, `[9, 36, 63]`, global / `mod 9` affine) | *(at `mod 243`, `size 72` merges into a `198`-orbit torsor-quotient class; §3.1)* |
| `108` (purely cw) | `2` classes (`9` orbits on `[4,31,58]`; `18` on `[31,58]`, `mod 3/9/27` affine) | `2` classes (`9` orbits on `[4,85,166]`; `18` on `[85,166]`, `mod 3/9/81` affine) |
| `144` | `1` class (`2` orbits, `[29, 56]`, `mod 3` Teichmüller affine) | `1` class (`2` orbits, `[110, 191]`, `mod 3` Teichmüller affine) |
| `216` (purely cw) | `1` class (`9` orbits, `[9, 36, 63]`, `8/8` global linear on $3\mathbb{Z}$) | *(lifts to `size 648` `81`-orbit class at `mod 243`; `size 216` at `mod 243` is `51`-orbit regular torsor; §3.1)* |
| `324` (purely cw) | `2` classes (`9` on `[4,31,58]`, `9` on `[18,45,72]`, `mod 3/9/27` affine) | `6` classes (`12, 12, 9, 18, 18, 18` orbits, `100%` global / `mod 3/9/27/81` affine) |
| `432` | `3` classes (`9` orbits each, `27` leaves, Tier 1 unit scaling) | `3` classes (`27` orbits each, `81` leaves, Tier 1 unit scaling) |
| `648` | `2` classes (`6` on `[0,54]`, `9` on `[18,45,72]`, global / `mod 9/27` affine) | `1` class (`81` orbits, `9` leaves, `80/80` global / `mod 9/27` affine) |
| `972` (purely cw) | `1` class (`9` orbits, `[13, 40, 67]`, centered `(2,2,2)` / `mod 9` affine) | `7` classes (`12, 12, 18, 18, 18, 18, 18` orbits, `100%` `mod 3/9/27/81` affine) |
| `1152` | `1` class (`2` orbits, `[29, 56]`, `mod 3` Teichmüller affine) | `1` class (`2` orbits, `[83, 164]`, `mod 3` Teichmüller affine) |

---

## 3. What the Map Is Where Coordinatewise Bijections Fail (`3` Classes at `mod 81`, `6` Classes at `mod 243`)

Across the entire census (`size <= 1200`), single-function coordinatewise maps fail **only** in `3 / 21` classes at `mod 81` and `6 / 31` classes at `mod 243` (plus `1` large class at `size 2916`). Furthermore, in **every** non-coordinatewise pair (`41` pairs at `mod 81`, `302` pairs at `mod 243`), slot-separated maps $(f_0(x_0), f_1(x_1), f_2(x_2))$ (`Tier 3a`) and global Klein-four sign-folded 1D maps (`Tier 3b`) **also** return `0`: whenever a pair fails single-function coordinatewise form, the bijection is genuinely a coupled `3`-variable map. Every such class belongs to one of **two exact algebraic families**:

### 3.1 Family I — Nilpotent-Quadratic Octahedral & $3$-Adic Extension Torsors Near $(0, 0, 0)$ ($k \equiv 0 \pmod 9$)

Where coordinates have high $3$-adic valuation so $x z \equiv 0 \pmod N$ (or $x z$ generates a small $3$-adic abelian normal kernel), the six moves reduce to the `24`-element chiral octahedral rotation group $\mathrm{SO}_3(\mathbb{Z}) \cong S_4$ (`m_0, m_1, m_4` acting as $90^\circ$ coordinate-axis rotations) or its `216`-element $3$-adic extension $(\mathbb{Z}/3\mathbb{Z})^2 \rtimes \mathrm{SO}_3(\mathbb{Z})$ (`216 = 9 * 24`):

| Modulus | Orbit size | Orbits | Leaves | Action group $|G|$ & $|\mathrm{Aut}|$ | Mutual coordinatewise blocks (`|D_orbit|` per block) | One-way cw pairs |
|---|---:|---:|---:|---|---|---:|
| `mod 81` | `24` | `44` | `4` (`[0,9,36,63]`) | $|G| = 24 = |\mathrm{Aut}|$ (free regular $S_4$-torsor) | **`[21, 15, 8]`** (`|D| = 4, 5, 6`; `14/43` from `15`-block rep `(0,9,18)`) | **`288`** ($= 8 \times (15 + 21)$) |
| `mod 243` | `24` | `260` | `11` | $|G| = 24 = |\mathrm{Aut}|$ (free regular $S_4$-torsor) | **`[116, 75, 69]`** (`|D| = 6, 4, 5`; `68/259` from `69`-block rep `(0,27,54)`) | non-zero (`|D|=6 -> 5,4`) |
| `mod 243` | `216` | `51` | `10` | $|G| = 216 = |\mathrm{Aut}|$ (free regular `216`-torsor) | **`[27, 18, 6]`** (`|D| = 8, 12, 18`; `44/50 = 17 + 27` from `18`-block rep `(9,9,18)`) | **`756`** ($= 6 \cdot 45 + 18 \cdot 27$) |
| `mod 243` | `72` | `198` | `10` | $|G| = 216$, $|\mathrm{Aut}| = 24$ (index-`3` quotient of `216`-group) | **`[117, 72, 9]`** (`|D| = 7, 10, 8`; `116/197` from `117`-block rep `(0,3,27)`) | non-zero (`|D|=10 -> 7`) |

**The map in Family I:** Every free orbit (`size 24` at `mod 81` and `243`, and `size 216` at `mod 243`) is a regular left $G$-torsor ($|G| = |O| = |\mathrm{Aut}(O)|$), so the `|G|` move-preserving bijections between $A = G \cdot a_0$ and $B = G \cdot b_0$ are the left-torsor transports $\phi_{b}(g \cdot a_0) = g \cdot b$ ($b \in B$). Such a map factors through $f : D_A \to D_B$ if and only if every coordinate equality $(g_1 \cdot a_0)_i = (g_2 \cdot a_0)_j$ on $A$ holds on $B$. Thus:
- Mutual (two-way) coordinatewise equivalence partitions the class strictly by coordinate-collision stratum (`|D_orbit| = 6` generic $(\pm a, \pm b, \pm c)$, `|D_orbit| = 5` zero-slot $(0, \pm a, \pm b)$ where $m_1^2(0, a, b) = (0, a, -b)$ fixes `0 = -0`, and `|D_orbit| = 4` repeated-magnitude $(\pm a, \pm a, \pm b)$);
- Directed **one-way** non-injective coordinatewise maps collapse larger-`|D_orbit|` strata onto smaller ones (`8 * (15 + 21) = 288` pairs on `mod 81` `size 24`, and `6 * (18 + 27) + 18 * 27 = 756` pairs on `mod 243` `size 216`), while the inverse torsor transports (`0 -> +-9` split by the other two coordinates' signs) are intrinsically `3`-variable maps.

### 3.2 Family II — Conic-Singularity Leaf-Stratum & Heisenberg-Deck Bundles Near $(2, 2, 2)$ ($k \equiv 4 \pmod{3^{n-1}}$)

The remaining non-coordinatewise classes (`2` at `mod 81`, `3` at `mod 243` up to `1200` plus `1` at `size 2916`) sit over the conic singularity $(2, 2, 2)$ ($F(2+\xi, 2+\eta, 2+\zeta) = 4 + (\xi^2 + \eta^2 + \zeta^2 - 2\xi\eta - 2\eta\zeta - 2\zeta\xi) - \xi\eta\zeta$) on leaves $k \equiv 4 \pmod{3^{n-1}}$:

| Modulus | Orbit size | Orbits | Leaves ($k \equiv 4 \pmod{3^{n-1}}$) | Base modulus $M_{\mathrm{base}}$ & common base size | Automorphism group $\mathrm{Aut}(O)$ | Mutual cw blocks & leaf split (`1way = 0` on all!) |
|---|---:|---:|---|---|---|---|
| `mod 81` | `108` | `12` | `[4, 31, 58]` | $M_{\mathrm{base}} = 9$, `|base| = 4` | **$\mathrm{Heis}_3(\mathbb{F}_3)$**, order `27` (`|Z| = 3`, exp `3`) | **`[6, 6]`**: `{4: 6}` (`|D|=10`) vs `{31: 3, 58: 3}` (`|D|=7`) |
| `mod 81` | `324` | `12` | `[4, 31, 58]` | $M_{\mathrm{base}} = 9$, `|base| = 12` | **$\mathrm{Heis}_3(\mathbb{F}_3)$**, order `27` (`|Z| = 3`, exp `3`) | **`[6, 6]`**: `{4: 6}` (`|D|=20`) vs `{31: 3, 58: 3}` (`|D|=14`) |
| `mod 243` | `108` | `12` | `[4, 85, 166]` | $M_{\mathrm{base}} = 27$, `|base| = 4` | **$\mathrm{Heis}_3(\mathbb{F}_3)$**, order `27` (`|Z| = 3`, exp `3`) | **`[6, 6]`**: `{4: 6}` (`|D|=10`) vs `{85: 3, 166: 3}` (`|D|=7`) |
| `mod 243` | `324` | `12` | `[4, 85, 166]` | $M_{\mathrm{base}} = 27$, `|base| = 12` | **$\mathrm{Heis}_3(\mathbb{F}_3)$**, order `27` (`|Z| = 3`, exp `3`) | **`[6, 6]`**: `{4: 6}` (`|D|=20`) vs `{85: 3, 166: 3}` (`|D|=14`) |
| `mod 243` | `972` | `18` | `[4, 85, 166]` | $M_{\mathrm{base}} = 27$, `|base| = 12` | **$3$-adic Heisenberg lift**, order `81` (`|Z| = 9`, orders `{1:1, 3:26, 9:54}`) | **`[6, 6, 6]`**: `{4: 6}` vs `{85: 3, 166: 3}` vs `{85: 3, 166: 3}` (`|D|=30` each) |

**The map in Family II:**
- Every orbit in each class projects modulo $M_{\mathrm{base}} \in \{9, 27\}$ onto **the exact same `4`- or `12`-point base orbit** $B_{\mathrm{base}}$ (`{(8,8,8), (2,8,8), (8,2,8), (8,8,2)} mod 9` for `size 108`, and its `3`-sheeted $(\pm 1, \pm 1, \pm 2) \bmod 9$ cover of size `12` for `size 324`), with fiber size $|O| / |B_{\mathrm{base}}| = |\mathrm{Aut}(O)| \in \{27, 81\}$ acted on freely by the non-abelian finite Heisenberg deck group $\mathrm{Heis}_3(\mathbb{F}_3)$ (order `27`, center order `3`, exponent `3`) or its `81`-element central $3$-adic lift (`size 972`).
- In **every** pair $(A, B)$ across the `[6, 6]` and `[6, 6, 6]` blocks, there exists a move-preserving bijection **lifting the identity on $B_{\mathrm{base}}$**:
  $$\phi(u) \equiv u \pmod{M_{\mathrm{base}}}, \qquad \phi(u) = u + M_{\mathrm{base}}\,\vec{\Delta}(u) \pmod{3^n},$$
  where the coupled $3$-adic fiber shift $M_{\mathrm{base}}\,\vec{\Delta}(u)$ deforms the singular cone leaf $k = 4 \pmod{3^n}$ (`6` orbits, all mutually coordinatewise via `mod 9/27/81` affine jets) onto the smooth Milnor-fiber leaves $k = 4 \pm 3^{n-1} \pmod{3^n}$ (`31, 58` at `mod 81`; `85, 166` at `mod 243`) with **zero** coordinatewise bijections (`1way = 0`) crossing between $k = 4$ and $k = 4 \pm 3^{n-1}$ in either direction.

---

## 4. Audit Against Pre-Registered `EXPECTATIONS.md`

| Expectation (`36462c3fbe90`) | Outcome | Exact numerical and structural verdict |
|---|---|---|
| **`E1`** (`100%` move-coloured isomorphism across leaves at `mod 243`) | **Confirmed (`1,136 / 1,136`)** | Every cross-leaf cospectral pair among all `1,299` orbits `<= 1200` (`31` classes, `1,136` pairs) is move-isomorphic (`0` exceptions). |
| **`E2`** (`size 6` has `121` orbits at `mod 243`; coordinatewise non-scaling maps are residue-coset affine $3$-adic jets) | **Confirmed (`121` orbits; `100%` affine jets outside `size 24`)** | `size 6` has exactly `121` orbits across `92` leaves at `mod 243`. Outside `size 24` ($x z \equiv 0$), `100%` of coordinatewise maps at `mod 27`, `81`, and `243` (including `LARGE <= 3600`) are exact global or `mod 3^a` residue-coset affine jets. |
| **`E3.1`** (`size 24` is free regular $\mathrm{SO}_3(\mathbb{Z}) \cong S_4$ torsor transport obstructed by coordinate-equality strata) | **Confirmed (`|G| = 24 = |Aut|`, blocks `[21, 15, 8]`, `1way = 288`)** | Confirmed at `mod 81` (`[21, 15, 8]`, `8 * (15 + 21) = 288` one-way folds) and extended at `mod 243` to both `size 24` (`[116, 75, 69]`) and the `216`-element regular torsor `size 216` (`|G| = 216 = |Aut|`, `[27, 18, 6]`, `756` one-way folds) plus its index-`3` quotient `size 72` (`[117, 72, 9]`). |
| **`E3.2`** (`size 108` & `324` `12`-orbit classes split `[6, 6]`; hypothesized Klein-four `(-1,-1,-1)` vs `(+1,+1,-1)` sign-sheet mechanism) | **Block split `[6, 6]` confirmed; mechanism refined (`Tier 3b = 0`)** | Both `12`-orbit classes split into equal `[6, 6]` mutual-coordinatewise blocks (`[6, 6, 6]` on `size 972` & `2916` at `mod 243`), **but** the Klein-four `(-1,-1,-1)` vs `(+1,+1,-1) mod 3` sign change is what triples `size 108` (`|base| = 4`) to `size 324` (`|base| = 12`), **not** what separates the two `6`-orbit blocks! Instead, the `[6, 6]` split separates the exact singular leaf `{4: 6}` ($k - 4 \equiv 0 \pmod{3^n}$) from the deformed leaves `{4 +- 3^(n-1): 3 + 3}` via non-abelian **$\mathrm{Heis}_3(\mathbb{F}_3)$ fiber-bundle transport** $\phi(u) \equiv u \pmod{M_{\mathrm{base}}}$ (`1way = 0`). |
| **`E4`** (persistence of the classification at `mod 243`) | **Confirmed (`31 / 31` classes)** | Every `mod 243` cross-leaf class falls into Tier 1 unit scaling (`48, 432`), Tier 2 signed-axis / fixed-point / residue-coset affine $3$-adic jets (`25 / 31` classes purely coordinatewise), or the two coupled mechanisms (Family I $S_4$ / `216`-group torsors on `24, 72, 216`; Family II Heisenberg-fiber conic deformations on `108, 324, 972`, and `2916`). |

---

## 5. Silence Assessment

At `mod 243` ($3^5$), no new family appears beyond those already visible at `mod 81`:
1. `H69` (`100%` move-coloured isomorphism of cross-leaf isospectral orbits) holds unchanged (`28/28` $\to$ `270/270` $\to$ `1,136/1,136`).
2. Coordinatewise bijections outside degenerate $x z \equiv 0$ orbits are `100%` residue-coset affine $3$-adic jets (`mod 3^a`, $a < n$), specializing to `H70` unit scaling on `48` and `432`.
3. Every failure of coordinatewise form across `mod 81` and `mod 243` comes strictly from (I) coordinate-collision strata on regular $\mathrm{SO}_3(\mathbb{Z}) \cong S_4$ / `216`-group torsors near $(0, 0, 0)$, or (II) non-abelian $\mathrm{Heis}_3(\mathbb{F}_3)$ (and `81`-element lift) fiber-bundle gauge transport $\phi(u) \equiv u \pmod{3^{n-2}}$ between the singular cone leaf $k = 4$ and its deformed leaves $k = 4 \pm 3^{n-1}$ near $(2, 2, 2)$.

`0 of 19`. Nothing compared with data.
