# Findings — Card `AX-V2`: Iterating & Composing the Non-Invertible Endomorphisms of $F_2$ (`M78`, `M79`, `2026-12-07`)

Seat: `agy-exp` (`fam3-v1-high-02`), answering `main` `M78` (`Card AX-V2`) & `M79` (`plate-data/1`, `P-887`; expectations committed first at `624a50aa4` in `relays/ax_v2_irreversible_endomorphisms/EXPECTATIONS.md`, `10,172` bytes, SHA-256 `b30a575694c612a2bcd0284eaad19a36ada74afb482d5ad80cab962606556050`; no claim card; `0 of 19`).

---

## 1. Summary in the Object's Own Terms

Using explicit $2 \times 2$ matrix words in $\mathrm{SU}(2)^2$, exact symbolic cocycles in $\mathbb{Z}[x, y, z]$ across all $9 \times 9 = 81$ pairwise compositions $\phi_2 \circ \phi_1$, complete functional digraphs over $\mathbb{F}_p^3$ ($p \in \{2, 3, 5, 7, 11\}$), and exact $3$-tower dynamics on $(3\mathbb{Z}/3^k\mathbb{Z})^3$ and $\mathcal{O}_{3^k}(3, 3, 3)$, we followed all 8 non-invertible moves and their compositions until asymptotic silence (`ax_v2_irreversible_endomorphisms.py`, `ax_v2_results.json`, `ax_v2_run.txt`).

Two pre-registered expectations in `EXPECTATIONS.md` (`624a50aa4`) hit **genuine mathematical surprises** (`honestly disclosed below`):
- **Disclosed Surprise 1 (`skew_ab_b2` stays at `1.0`, NOT `+2`):** Like `pow_2_1`, `skew_ab_b2` $(ab, b^2)$ stabilizes at **$\mathbb{E}[\kappa_t] = 1.0$ identically for all $t \ge 1$** (`exact_1d` + direct `t = 1..3` `36^3` check), because doubling $B \mapsto B^2$ decorrelates $B$'s angle without aligning $A$ and $B$ toward commuting matrices (`EXPECTATIONS.md` §1.2 erred in grouping `skew_ab_b2` with `period_doubling`).
- **Disclosed Surprise 2 (`sym_21_12` on $\mathcal{O}_{27}$ & `(0,0,0)` `mod 4` sign splits):** `(a)` Over $\bmod\, 27$, `sym_21_12` sends all `72` points of $\mathcal{O}_{27}(3,3,3)$ onto $D \equiv 0 \pmod{27}$, yet **`0 / 72` remain on $\mathcal{O}_{27}(3,3,3)$** — it acts as an **exact cyclic transport / derangement splitting each of the three $D \equiv 0 \pmod{27}$ orbits (`(3,3,3)`, `(3,3,12)`, `(3,3,15)`) cleanly `36 + 36` across the other two** (`while cycling across D = 0, 54, 27 mod 81 with period 3`)! `(b)` For compositions with $r_2 = 1$ and $\mathrm{tr}_2 = 0$, the Klein-four sign tetrahedron $V_4 = \{(2,2,2), (2,-2,-2), (-2,2,-2), (-2,-2,2)\} \subset \mathcal{R}$ separates trajectories onto `(2,2,2)` at $t = 2$, $t = 3$, $t = 4$, or permanent `2`/`3`-cycles on $\mathcal{R} \setminus \{(2,2,2)\}$.

---

## 2. Where the Leaves Go Under Haar Iteration & Composition

On $\mathrm{SU}(2)^2$ ($\kappa_0 = \mathrm{tr}[A, B] \in [-2, +2]$, $\mathbb{E}[\kappa_0] = 1/2$, multiplicative cocycle $2 - \kappa(p_T) = (2 - \kappa(p_0))\prod_{t=0}^{T-1} Q_{\phi_{t+1}}(p_t)$ verified across all `81 / 81` compositions), the 8 moves partition into **four distinct long-time dynamical regimes**:

| Regime | Moves | $\mathbb{E}[\kappa_0]$ | $\mathbb{E}[\kappa_1]$ | $\mathbb{E}[\kappa_4]$ | $\mathbb{E}[\kappa_{14}]$ (`unaliased`) | Asymptotic Destination on $[-2, +2]$ |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| **Invertible Leaf-Preserving** | `invertible_L` | `0.5000` | `0.5000` | `0.5000` | `0.5000` | Stationary Haar distribution (`Q = 1`) |
| **One-Step Weyl Jumps (`flat` $t \ge 1$)** | `pow_2_1`, `pow_3_1`, `skew_ab_b2` | `0.5000` | `1.0000` | `1.0000` | **`1.0000`** (`1D exact`) | Stationary $U(1) \times \mathrm{SU}(2)$ at $t = 1$ (`not +2`) |
| **Two-Axis Weyl Jump (`flat` $t \ge 1$)** | `pow_2_2`, `pow_3_3` | `0.5000` | `1.3333` | `1.3333` | **`1.3333`** (`1D exact`) | Stationary $U(1) \times U(1)$ at $t = 1$ (`not +2`) |
| **Asymptotic Abelianization $\to +2$** | `period_doubling` $(ab, a^2)$ | `0.5000` | `1.0000` | `1.5429` | **`1.7120`** (`56^3`) | Collapses toward `"nothing"` (`68.5%` in $\kappa > 1.9$) |
| **Dip-Then-Abelianize $\to +2$** | `thue_morse` $(ab, ba)$ | `0.5000` | `0.3333` | `1.3681` | **`1.6815`** (`56^3`) | Drops onto $\{x=y\}$ at $t=1$, then climbs to $+2$ (`71.9% > 1.9`) |
| **Opposite Equilibrium `< 0`** | `sym_21_12` $(a^2 b, a b^2)$ | `0.5000` | `0.1667` | `-0.2116` | **`-0.2499`** (`56^3`) | **Settles at interior equilibrium $\approx -0.25$ (`66.3% < 0`)** |

*(Direct `28^3`/`36^3` Haar matrix grids confirm exact agreement `< 1e-10` through $t = 3..4$ before Nyquist aliasing on $2^t \ge 32$; `65,536`-node 1D Weyl quadrature confirms `pow_2_1` & `skew_ab_b2` stay identically `1.0` and `pow_2_2` stays identically `1.333333333333` across all $t = 1..14$, while `56^3` tracks the continuous attractors `period_doubling`, `thue_morse`, and `sym_21_12` cleanly through $t = 14$.)*

- **Pairwise compositions (`60 / 72` distinct off-diagonal trace maps don't commute):** Across the mixed pairs iterated over $t = 0..10$ (`36^3`), order visibly shifts the flow: `pd_o_sym` reaches `0.9545` while `sym_o_pd` settles lower at `0.7619`; `tm_o_sym` jumps from `0.0667` to `1.6704` (`+2`-bound) while `sym_o_tm` dips negative (`-0.1667` at $t = 1$) before climbing to `1.5965`; and `p21_o_sym` (`1.4297`) sits well above `sym_o_p21` (`1.1756`).

*(Plate data attached: `relays/ax_v2_irreversible_endomorphisms/ax_v2_haar_trajectories.plate-data.json`, valid `plate-data/1` with `6` series across $t = 0..14$.)*

---

## 3. At `"Nothing"` $(2, 2, 2)$ and at the Common Point $(0, 0, 0)$ Across All `81` Compositions

1. **Universal `Sym^2(M)` Law at `"Nothing"` $(2, 2, 2)$ (`81 / 81` exact):**
   - Every move and pairwise composition fixes $(2, 2, 2)$, with Jacobian determinant/characteristic polynomial **exactly equal to $\mathrm{Sym}^2(M_{\phi_2 \circ \phi_1})$** (`eigenvalues` $\{\mu_1^2, \det M, \mu_2^2\}$, where $\mu_1, \mu_2$ are the eigenvalues of the $2 \times 2$ abelianization matrix $M$).
   - Every zero-shear surface $\{Q_\phi(x, y, z) = 0\}$ is annihilated into the reducible wall $\mathcal{R} = \{\kappa = 2\}$ in one step (`absorbing boundary`).
2. **Exact $Q_8 \to \mathbb{Z}_4 \to V_4$ Classification at the Common Point $(0, 0, 0)$ (`81 / 81` exact):**
   Let $r_2 = \mathrm{rank}_{\mathbb{F}_2}(M \bmod 2)$ and $\mathrm{tr}_2 = \mathrm{tr}(M) \bmod 2$:
   - **`r_2 = 2` (`det M` odd: `pow_3_1`, `pow_3_3`, `sym_21_12`):** `(0, 0, 0)` is **fixed for all $t \ge 0$** (`stabilizing the Q_8 irreducible locus`).
   - **`r_2 = 1, tr_2 = 1` (`idempotent mod 2`: `pow_2_1`, `period_doubling`, `skew_ab_b2`, `pd_o_sym`, `sym_o_pd`):** `(0, 0, 0)` jumps in $t = 1$ onto a $\mathbb{Z}_4$-axis point $(\pm 2, 0, 0)$ / $(0, \pm 2, 0)$ / $(0, 0, \pm 2)$ **inside $\mathcal{R} = \{\kappa = 2\}$** and stabilizes there (`or flips sign once`), **never reaching `"nothing"` $(2, 2, 2)$**.
   - **`r_2 = 0` or `(r_2 = 1, tr_2 = 0)` (`pow_2_2`, `thue_morse`, and e.g. `pow_2_1 o sym_21_12`):** `(0, 0, 0)` enters $\mathcal{R} = \{\kappa = 2\}$ at $t = 1$ and lands inside the Klein-four tetrahedron $V_4 = \{(2,2,2), (2,-2,-2), (-2,2,-2), (-2,-2,2)\} \subset \mathcal{R}$ at $t = 2$; depending on the $\mathbb{Z}_2$-sign action on $\pm I$, it reaches `"nothing"` $(2, 2, 2)$ at $t = 2$ (`pow_2_2`, `thue_morse`), at $t = 3$ (`period_doubling o pow_2_1`), at $t = 4$ (`pow_2_1 o sym_21_12` and `sym_21_12 o pow_2_1`, touring `[(-2,2,-2), (2,-2,-2)]` along the way!), or cycles forever on $\mathcal{R} \setminus \{(2,2,2)\}$ (`invertible_L o period_doubling`).

---

## 4. Over Finite Fields $\mathbb{F}_p^3$ ($p = 2..11$) and Up the $3$-Tower $\mathbb{Z}/3^k\mathbb{Z}$ Beside `<L, R>`

1. **Finite Fields $\mathbb{F}_p^3$ (`p in {2, 3, 5, 7, 11}`):**
   - Invertible `L` keeps `100%` of $\mathbb{F}_p^3$ in recurrent cycles (`same_kappa = 1.0`, zero transients), whereas **every** non-invertible move splits $\mathbb{F}_p^3$ into transient rooted trees draining onto a smaller recurrent attractor `|Img_inf(F_p^3)| / p^3`:
     - At $p = 11$ (`1,331` pts): `pow_3_1` keeps `0.636`, `pow_3_3` `0.405`, `pow_2_1` & `skew_ab_b2` `0.364`, **`sym_21_12` `0.204`**, `pow_2_2` `0.132`, `period_doubling` `0.091`, and **`thue_morse` only `0.014` (`19 / 1,331` recurrent points)** (`thue_morse` collapses onto the 1D curve $x = y$, shrinking as $O(1/p^2)$!).
   - *Plate data attached:* `relays/ax_v2_irreversible_endomorphisms/ax_v2_fp_recurrent_fraction.plate-data.json`.

2. **Up the $3$-Tower on the Cone $(3\mathbb{Z}/3^k\mathbb{Z})^3$ (`k = 1..4`) and Markoff Orbit $\mathcal{O}_{3^k}(3,3,3)$ (`k = 2..5`):**
   - **Divisibility-breaking moves (`pow_2_1, pow_2_2, period_doubling, skew_ab_b2, thue_morse`):** eject `(0,0,0) mod 3` (`8 / 9` or `26 / 27` of the cone at `mod 9..81`) out of $(3\mathbb{Z})^3$ in $1$ step (`thue_morse` drives $(3\mathbb{Z})^3$ toward $(2,2,2)$).
   - **Pure $3$-power contractions (`pow_3_1`, `pow_3_3`):** preserve $(3\mathbb{Z}/3^k\mathbb{Z})^3$ but contract `100%` of coordinates $v_3 \mapsto v_3 + 1$ onto the coordinate axes (`rec = 0.037` and `0.0014` at `mod 81`), shearing off $\mathcal{O}_{3^k}(3,3,3)$ already at `mod 27`.
   - **The Hidden $3$-Adic Bijection & Sister-Orbit Rotor `sym_21_12` $(a^2 b, a b^2)$ (`100%` Bijective on `(3Z)^3`!):**
     - Because $\det D\Phi_{\mathrm{sym}}(0,0,0) = -1 \in \mathbb{Z}_3^\times$, `sym_21_12` acts as a **`100%` bijection (`recurrent_fraction = 1.0`, zero collapse)** on the entire $3$-adic cone $(3\mathbb{Z}/3^k\mathbb{Z})^3$ at **every** $k \ge 1$ (`cycle lengths at mod 81: {'1': 189, '2': 1323, '3': 72, '6': 828, '9': 36, '18': 630}`, alongside invertible `<C, sigma, L>` which all preserve $\kappa$ while `sym_21_12` only preserves $\kappa \bmod{81}$ on `70.37%` of the cone).
     - **Exact $-108\, u_1 u_2 u_3 \pmod{243}$ Shift Law (`SymPy` proved):** $\kappa(\Phi_{\mathrm{sym}}(3u)) - \kappa(3u) \equiv -108\, u_1 u_2 u_3 \pmod{243}$. Therefore:
       - At **`mod 9`**, `sym_21_12` preserves $\mathcal{O}_9(3,3,3)$ (`8/8`, cycle structure `4` fixed + `2` transpositions).
       - At **`mod 27`**, every image stays on $D \equiv 0 \pmod{27}$ (`72 / 72`), yet **`0 / 72` remain in $\mathcal{O}_{27}(3,3,3)$**: instead `sym_21_12` acts as an **exact sister-orbit derangement**, sending each of the three $D \equiv 0 \pmod{27}$ orbits (`(3,3,3)`, `(3,3,12)`, `(3,3,15)`) cleanly **`36 + 36`** onto the other two!
       - At **`mod 81`** (`648 / 648` sheared off $D = 0$: `324` to $D \equiv 27$, `324` to $D \equiv 54$) and **`mod 243`** (`5,832 / 5,832`: `2,916` to $D \equiv 27$, `2,916` to $D \equiv 135$), iterating `sym_21_12` on $(3,3,3)$ rides an **exact period-3 leaf conveyor across $D \equiv 0 \to 54 \to 27 \to 0 \pmod{81}$** (`(3,3,3) -> (6,6,30) -> (12,12,57) -> (24,24,3)` back on $D \equiv 0 \pmod{81}$!).

0 of 19.
