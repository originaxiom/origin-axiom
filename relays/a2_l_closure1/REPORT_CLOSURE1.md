# Pure Listening Closure `A2-L-CLOSURE1` — Observed Results (`0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Pre-registered expectations:** [`EXPECT_CLOSURE1.md`](EXPECT_CLOSURE1.md) (committed at `b8ffc6d7c` prior to run)
- **Script / Output / SHA-256:** [`a2_l_closure1.py`](a2_l_closure1.py) -> [`closure1_out.json`](closure1_out.json) (`sha256: 14d96d628e20aa77f148bdb1f1708af4d55fb14c1c55c7a8c70261ce3440c290`, `29.49s`)
- **`plate-data/1` Figures (`0` validation issues in `plate.py:seat_data_problems`):**
  - [`l1_prime_markoff_new_eig_plate.json`](l1_prime_markoff_new_eig_plate.json)
  - [`l1_prime_markoff_global_lam2_plate.json`](l1_prime_markoff_global_lam2_plate.json)
- **Firewall:** Strictly `0 of 19`, zero Claim Cards, zero `Frame C`, pure mathematical invariants only.

---

## 1. Module L1 — Prime Markoff Towers $M_{p^n}$ Across $p \in \{2, 3, 5, 7, 11\}$

Computed the full smooth `(1,1,1)` orbit of $a^2 + b^2 + c^2 \equiv 3abc \pmod{p^n}$, global `T_V` spectral bound $\lambda_2$, Ramanujan-new fiber projection $\lambda_{\text{new}}$ against the Alon-Boppana / Ramanujan edge $2\sqrt{2}/3 \approx 0.94280904$, bipartiteness, eccentricity from `(1,1,1)`, mean graph distance, and shortest cycles through `(1,1,1)` and `(2,1,1)`.

| $p$ | $n$ | mod | $|O(p^n)|$ | Bipartite | $\operatorname{ecc}_{111}$ | $\operatorname{cyc}_{111}$ | $\operatorname{cyc}_{211}$ | $\lambda_2$ | $\lambda_{\text{new}}$ | $\lambda_{\text{new}} - \frac{2\sqrt{2}}{3}$ |
|---:|---:|---:|---:|:---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 2 | 4 | False | 1 | None | 1 | 0.66666667 | 0.66666667 | -0.27614237 |
| 2 | 2 | 4 | 4 | False | 1 | None | 1 | 0.66666667 | 0.66666667 | -0.27614237 |
| 2 | 3 | 8 | 16 | False | 3 | 6 | 4 | 0.66666667 | 0.52051760 | -0.42229144 |
| 2 | 4 | 16 | 64 | False | 7 | 7 | 7 | 0.91406094 | 0.91406094 | -0.02874810 |
| 2 | 5 | 32 | 256 | False | 9 | 10 | 10 | 0.92962232 | 0.92962232 | -0.01318672 |
| 2 | 6 | 64 | 1024 | False | 11 | 12 | 12 | 0.94207794 | 0.94207794 | -0.00073111 |
| 3 | 1 | 3 | 8 | True | 3 | 4 | 4 | 0.33333333 | 0.33333333 | -0.60947571 |
| 3 | 2 | 9 | 72 | True | 8 | 6 | 6 | 0.88191710 | 0.88191710 | -0.06089194 |
| 3 | 3 | 27 | 648 | True | 24 | 6 | 6 | 0.98650733 | 0.98650733 | +0.04369829 |
| 3 | 4 | 81 | 5832 | True | 24 | 12 | 12 | 0.98650733 | 0.94534774 | +0.00253869 |
| 3 | 5 | 243 | 52488 | True | 25 | 12 | 12 | 0.98650733 | 0.93674033 | -0.00606871 |
| 5 | 1 | 5 | 40 | False | 5 | 10 | 6 | 0.91068360 | 0.91068360 | -0.03212544 |
| 5 | 2 | 25 | 1000 | False | 12 | 15 | 9 | 0.95768498 | 0.95768498 | +0.01487594 |
| 5 | 3 | 125 | 25000 | False | 17 | 17 | 14 | 0.95896995 | 0.95896995 | +0.01616091 |
| 7 | 1 | 7 | 28 | False | 6 | 8 | 6 | 0.88595167 | 0.88595167 | -0.05685737 |
| 7 | 2 | 49 | 1372 | False | 13 | 13 | 13 | 0.95177133 | 0.95177133 | +0.00896229 |
| 7 | 3 | 343 | 67228 | False | 19 | 14 | 14 | 0.95177133 | 0.95089030 | +0.00808126 |
| 11 | 1 | 11 | 88 | False | 10 | 9 | 9 | 0.95767843 | 0.95767843 | +0.01486938 |
| 11 | 2 | 121 | 10648 | False | 16 | 14 | 14 | 0.95767843 | 0.95064443 | +0.00783539 |

**Key structural observations (`L1`):**
1. **Super-Ramanujan new fibers are NOT unique to `p = 3`:** Primes $p = 5$ (`+0.01487594` at `n = 2`, `+0.01616091` at `n = 3`), $p = 7$ (`+0.00896229` at `n = 2`, `+0.00808126` at `n = 3`), and $p = 11$ (`+0.01486938` ALREADY at `n = 1`, `+0.00783539` at `n = 2`) are all super-Ramanujan on new fibers as well.
2. **$p = 5$ splits local girth from `n = 1`:** $(\operatorname{cyc}_{111}, \operatorname{cyc}_{211}) = (10, 6) \to (15, 9) \to (17, 14)$, compared to `p = 3` (which matches through `n = 7` before splitting at `n = 8..12`) and `p = 7` (`(8, 6)` at `n = 1`, tying at `(13, 13)` and `(14, 14)`).
3. **What IS unique to `p = 3` vs `p = 2, 5, 7, 11`:**
   - $p = 2$ is non-bipartite, stabilizes at $|O| = 4$ for $n = 1, 2$ before growing $4 \cdot 4^{n-2}$, and remains strictly sub-Ramanujan across all $n = 1..6$.
   - $p = 3$ is the **only bipartite** prime (`bipartite = True` at every level because $a b c \equiv 1, 2 \pmod 3$), carries the highest low-$n$ new-fiber spike (`0.98650733` / `ecc = 24` at $n = 3$), and oscillates back sub-Ramanujan at $n = 5$ (`0.93674033`).

---

## 2. Module L2 — `PSL(2, 7)`'s Hidden $T$-System Invariant & `A_6` (`n = 2`)

### 2.1 `PSL(2, 7)` (`n_classes = 57`, components `[18, 16, 16, 7]`)
In `A2-L-B2-B3`, the two size-`16` components (`comp 1` and `comp 2`) shared commutator order `4` and the same commutator conjugacy class in `PSL(2, 7)` (`comm_conj_disjoint = False`). Lifting generating pairs `(a, b)` to the Schur universal cover `SL(2, 7)` and computing the commutator trace $\operatorname{tr}([A, B]) \pmod 7$ separates ALL four components cleanly, while inverse pairing `(a, b) -> (a^{-1}, b^{-1})` preserves each component:

- `comp 0` (`size = 18`): `sl2_7_commutator_traces_mod7 = [6]`, `inverse_pair_maps_to_comp = [0]`
- `comp 1` (`size = 16`): `sl2_7_commutator_traces_mod7 = [3]`, `inverse_pair_maps_to_comp = [1]`
- `comp 2` (`size = 16`): `sl2_7_commutator_traces_mod7 = [4]` (`-3 mod 7`), `inverse_pair_maps_to_comp = [2]`
- `comp 3` (`size = 7`): `sl2_7_commutator_traces_mod7 = [5]`, `inverse_pair_maps_to_comp = [3]`

Thus the hidden invariant separating the two `16`-node components of $\Gamma_2(\mathrm{PSL}(2, 7))$ is precisely the **central Schur sign in $\mathrm{SL}(2, 7)$**, distinguishing $\operatorname{tr}([A, B]) = +3 \pmod 7$ from $-3 \equiv 4 \pmod 7$.

### 2.2 Alternating Group `A_6` (`|G| = 360`, `|Aut(A_6)| = 1,440`, `0.98s`)
- `aut_classes = 53`
- `n_t_systems = 4`, `t_system_sizes = [16, 15, 12, 10]`
- `comm_orders_by_comp = [[4], [5], [2], [5]]`
- `comm_conj_disjoint = False` (again two components of sizes `15` and `10` share commutator order `5`).

---

## 3. Module L3 — Native Cuntz-Krieger / Pisot $C^*$-Algebras (`K_0`, `K_1`, KMS $\beta_c$)

Computed directly from canonical integer incidence/substitution matrices:
- $K_0 = \mathbb{Z}^m / (I - A^T)\mathbb{Z}^m$ via exact integer Smith Normal Form (`free_rank` and elementary divisors `K0_torsion`), `K1_rank = rank ker(I - A^T)`, critical KMS inverse temperature $\beta_c = \ln \lambda_{\text{PF}}$, and normalized spectral gap $1 - |\lambda_2| / \lambda_{\text{PF}}$.

| System | `dim` | $K_0$ Free Rank | $K_0$ Torsion | $K_1$ Rank | $\lambda_{\text{PF}}$ | $\beta_c = \ln \lambda_{\text{PF}}$ | Norm Gap |
|---|---:|---:|---|---:|---:|---:|---:|
| `Fib_shift` | 2 | 0 | `[]` | 0 | 1.61803399 | 0.48121183 | 1.38196601 |
| `Trib_shift` | 3 | 0 | `[2]` | 0 | 1.83928676 | 0.60937786 | 1.22815549 |
| `Narayana_shift` | 3 | 0 | `[]` | 0 | 1.46557123 | 0.38224509 | 1.15883610 |
| `EndF2_sq_2_1` | 2 | 1 | `[]` | 1 | 2.00000000 | 0.69314718 | 0.50000000 |
| `EndF2_pd_ab_aa` | 2 | 0 | `[2]` | 0 | 2.00000000 | 0.69314718 | 1.50000000 |
| `EndF2_sym_21_12` | 2 | 1 | `[]` | 1 | 3.00000000 | 1.09861229 | 0.66666667 |
| `EndF2_skew_aaab_b` | 2 | 1 | `[]` | 1 | 3.00000000 | 1.09861229 | 0.66666667 |
| `EndF2_det5_aab_abb2` | 2 | 0 | `[]` | 0 | 3.61803399 | 1.28593078 | 0.61803399 |
| `Markoff_Ma_n2_int` | 6 | 0 | `[493, 189805]` | 0 | 36.00000000 | 3.58351894 | 0.16666667 |
| `Markoff_Ma_n3_int` | 18 | 0 | `[393532800431509, 1473780337616001205]` | 0 | 108.00000000 | 4.68213123 | 0.02010246 |
| `Markoff_Ma_n4_int` | 54 | 0 | `[107, 1831854256334901867725465916657778162932544594336513811944189, 591688924796173303275325491080462346627211903970693961257973047]` | 0 | 324.00000000 | 5.78074352 | 0.02010246 |
| `Weave_Xgen_ext_69` | 69 | 0 | `[21, 336674184]` | 0 | 7.14538294 | 1.96646641 | 0.25225431 |

**Key structural observations (`L3`):**
1. **`Markoff_Ma_n2..n4` (`3 * 3^n * M_a` integer tower):** Exact $\lambda_{\text{PF}} = 4 \cdot 3^n$ (`36, 108, 324`), $\beta_c$ increments by exact $\ln 3 = 1.09861229$ per level, and the normalized spectral gap freezes at **`0.02010246`** from `n = 3` onward (`1 - 0.97989754 = 0.02010246`), while $K_0$ carries massive pure torsion without free rank.
2. **`Weave_Xgen_ext_69`:** The `69`-class coupled `X_gen` weave has exact $K_0 = \mathbb{Z}/21 \oplus \mathbb{Z}/336674184$, $K_1 = 0$, $\lambda_{\text{PF}} = 7.14538294$, $\beta_c = 1.96646641$, and normalized gap `0.25225431`.
3. **`End(F_2)` pairs:** `EndF2_sq_2_1` (`K_0 = \mathbb{Z}, K_1 = \mathbb{Z}`) vs `EndF2_pd_ab_aa` (`K_0 = \mathbb{Z}/2\mathbb{Z}, K_1 = 0`) share $\lambda_{\text{PF}} = 2$ and $\beta_c = \ln 2$ while carrying non-isomorphic Cuntz-Krieger $K$-theory (`K_0 = \mathbb{Z}` vs `\mathbb{Z}/2\mathbb{Z}`), whereas `EndF2_sym_21_12` and `EndF2_skew_aaab_b` share the exact abelianized incidence data (`K_0 = K_1 = \mathbb{Z}`, $\beta_c = \ln 3$).
