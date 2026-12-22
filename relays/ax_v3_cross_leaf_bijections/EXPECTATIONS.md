# Card AX-V3 — Pre-Registered Expectations (Committed and Pushed Before Any Run)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `AX-V3` (`M80`, pure-listening follow-up to `Listening 37` heard lines `H69` and `H70`; data-free, `0 of 19`)
- **Date:** `2026-12-23`

## 1. Context From `Listening 37` (`H69`, `H70`)

On `main`'s census of orbits under the six Markoff moves
$$m_0(x, y, z) = (x, z, x z - y), \quad m_1(x, y, z) = (z, y, y z - x), \quad m_2(x, y, z) = (x, x y - z, y),$$
$$m_3(x, y, z) = (x y - z, y, x), \quad m_4(x, y, z) = (y, y z - x, z), \quad m_5(x, y, z) = (x z - y, x, z) \pmod N$$
across leaves $k \equiv x^2 + y^2 + z^2 - x y z \pmod N$ (`N in {27, 81}`, orbit size `<= 1200`):
- **`H69`:** Every cross-leaf isospectral class of the six-move adjacency sum $W = \sum_{j=0}^5 P_{m_j}$ (`7` classes at `mod 27`, `21` classes at `mod 81`) consists of orbits isomorphic as move-coloured actions (`\phi \circ m_j = m_j \circ \phi` for all `j = 0..5`).
- **`H70`:** In the `48`-point and `432`-point classes, the move-preserving bijection is coordinatewise unit scaling $f(x) = u x$ on units ($u \equiv 1 \pmod{N/g}$) and $f(x) = x$ on non-units. In the remaining cross-leaf classes at `mod 81`, `PH4` (`unit on units, identity on non-units`) fails everywhere, and in three `mod 81` classes (`size 24`: `14/43`, `size 108` with `12` orbits: `5/11`, `size 324` with `12` orbits: `5/11`) single-function coordinatewise maps $w_i = f(u_i)$ from the class's first orbit (`PH3`) also fail on part of the class.

## 2. Pre-Registered Expectations (`E1`–`E4`)

These expectations are written, committed, and pushed before creating or running any `AX-V3` computation script.

### `E1` — Move-coloured action isomorphism across leaves at `mod 243`
At $N = 243 = 3^5$, every cross-leaf isospectral class of the six-move sum $W$ among census orbits up to `1200` points (and tested further across larger tractable classes) consists `100%` of pairwise move-isomorphic orbits (`\phi \circ m_j = m_j \circ \phi` for each `j in {0..5}`). Any cross-leaf cospectral pair that is not move-isomorphic falsifies `E1`.

### `E2` — Exact law in the single-function coordinatewise non-scaling classes (`mod 27`, `mod 81`, `mod 243`)
Whenever two cross-leaf orbits $A, B \subset (\mathbb{Z}/3^n\mathbb{Z})^3$ admit a single-function coordinatewise move-preserving bijection $\phi(x_0, x_1, x_2) = (f(x_0), f(x_1), f(x_2))$, `f` falls into one of three algebraic families:
1. **Fixed-point constant shift (`size 1`, `2` orbits on leaves `0` and `4`):** $f(0) = 2$, mapping $(0, 0, 0)$ to $(2, 2, 2)$.
2. **Signed single-axis valuation-jumping maps (`size 6`):** Every `6`-point orbit is a signed coordinate-axis orbit $\{(0, 0, \pm a), (0, \pm a, 0), (\pm a, 0, 0)\}$ for $a \in \{1, \dots, (3^n - 1)/2\}$ on leaf $k \equiv a^2 \pmod{3^n}$, where $x z = 0$ on every move. Hence there are $(3^n - 1)/2$ such orbits (`13` at `mod 27`, `40` at `mod 81`, and predicted **`121` orbits** in a single cross-leaf class at `mod 243`), all move-isomorphic via $f(0) = 0$, $f(\pm a) = \pm b$ even when $v_3(a) \neq v_3(b)$.
3. **Residue-coset affine $3$-adic jet maps (`sizes 36, 48, 72, 108, 144, 216, 324, 432, 648, 972, 1152` where coordinatewise maps exist):** On the occupied domain $D_A \subset \mathbb{Z}/3^n\mathbb{Z}$, $f$ preserves $3$-adic valuation on non-axis orbits and acts on each occupied residue coset $x \equiv c_r \pmod{3^a}$ ($1 \le a < n$) by an affine $3$-adic jet
   $$f(c_r + 3^a t) \equiv c'_r + 3^a (u_r t + \delta_r) \pmod{3^n}, \qquad \gcd(u_r, 3) = 1.$$
   In particular:
   - Centered scaling around `(0, 0, 0)` on non-units gives `H70`'s unit-on-units / identity-on-non-units law (`sizes 48, 432`);
   - Centered scaling around the singular point `(2, 2, 2)` gives $f(x) \equiv 2 + u(x - 2) \pmod{3^n}$ (`u = 1 mod 9` on `size 972`, and analogous mod-$3^a$ centers on `9`-orbit classes of `sizes 108, 324`);
   - Teichmüller-centered scaling around $\{0, +1, -1\}$ gives $f(\tau(x) + 3^a t) \equiv \tau(x) + 3^a u t \pmod{3^n}$ (`sizes 144, 1152`);
   - Valuation-cone affine maps on $3\mathbb{Z}/3^n\mathbb{Z}$ govern `k = 0 mod 9` classes (`sizes 72, 216, 324` on `[18, 45, 72]`, and `648`).

### `E3` — Two distinct mechanisms where single-function coordinatewise maps fail (`sizes 24, 108 [12-orbit], 324 [12-orbit]` at `mod 81`)
Single-function coordinatewise bijections fail in the three `mod 81` classes for two distinct structural reasons:
1. **Free finite-quotient torsor transport (`size 24`, `44` orbits at `mod 81`, `14/43` coordinatewise from the first orbit):** Where the quadratic term $x z$ vanishes (or acts trivially on a free `24`-point quotient), the six moves generate the `24`-element chiral octahedral rotation group $\mathrm{SO}_3(\mathbb{Z}) \cong S_4$ (`m_0, m_1, m_4` acting as $90^\circ$ coordinate-plane rotations). Every free `24`-point orbit is a regular $S_4$-torsor, so any two are move-isomorphic via left-torsor transport $\phi(g \cdot a_0) = g \cdot b_0$. Such a bijection is coordinatewise (even allowing three distinct slot functions $(f_0, f_1, f_2)$) **if and only if** the slot-wise coordinate-equality / axis-rotation stabilizer partition of $A$ refines that of $B$ (for instance, orbits containing a `0` coordinate fixed by a $180^\circ$ rotation $m_j^2$ cannot map coordinatewise to orbits with three nonzero coordinates not fixed by `-1`). Between incompatible coordinate-stabilizer types, every move-preserving bijection is an intrinsically coupled `3`-variable map.
2. **Klein-four pair-sign / $3$-adic coset deck split (`size 108` with `12` orbits and `size 324` with `12` orbits, both `5/11` coordinatewise from the first orbit):** Under any move $m_j$, a pair-sign vector $\vec{\epsilon} \in V_4 = \{(+1, +1, +1), (+1, -1, -1), (-1, +1, -1), (-1, -1, +1)\}$ ($\epsilon_0 \epsilon_1 \epsilon_2 = +1$) satisfies $m_j(\epsilon_0 x_0, \epsilon_1 x_1, \epsilon_2 x_2) = (\epsilon_{\pi_j(0)} y_0, \epsilon_{\pi_j(1)} y_1, \epsilon_{\pi_j(2)} y_2)$ where $\pi_j \in S_3$ is the move's slot transposition. Each `12`-orbit class partitions into two equal `6`-orbit coordinatewise equivalence blocks (`6 + 6`, explaining `5/11` coordinatewise and `6/11` non-coordinatewise relative to the first orbit): within each `6`-orbit block, pairwise bijections are single-function coordinatewise affine jets, while between the two `6`-orbit blocks the move-preserving map intertwines the `(-1, -1, -1) mod 3` and `(+1, +1, -1) mod 3` (or mod-`9` coset-asymmetric) sign sheets via $S_3$-covariant pair-sign / $3$-adic deck transport depending jointly on the triple $(x_0, x_1, x_2)$ (with non-injective coordinatewise folding in at most one direction when one block separates the sheets mod `3` and the other folds them).

### `E4` — Persistence and refinement of the classification at `mod 243`
At $N = 243$:
- Defining the relation "$A \sim_{\mathrm{cw}} B$ if there exists a move-preserving bijection in both directions given by a single coordinatewise function" partitions every cross-leaf move-isomorphism class into equal-sized coordinatewise blocks (a single block for pure affine-jet classes, $k$-way equal splits such as `2`-way Klein-four sign-sheet splits on mixed-sign singular classes, and coordinate-stabilizer strata on `24`-point octahedral torsor classes and their $3$-adic lifts).
- Every cross-leaf move-preserving bijection at `mod 81` and `mod 243` is completely accounted for by this three-level hierarchy: (I) unit scaling on units + identity on non-units, (II) residue-coset affine/polynomial $3$-adic coordinatewise maps (plus axis valuation jumps on `size 6` and constant shift on `size 1`), and (III) coupled `3`-variable maps generated by Klein-four sign-sheet transport and regular finite-quotient ($S_4$ / $3$-adic extension) torsor transport.
