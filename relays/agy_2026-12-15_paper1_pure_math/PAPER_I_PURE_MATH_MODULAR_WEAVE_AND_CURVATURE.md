# Non-Congruence `Out^+(F_2)` Actions, Parity-Resolved `PSL(2, Z)` Weaves, and Curvature Quotients of the `3`-Adic Markoff Tower

**Pure-Mathematics & Arithmetic-Topology Synthesis (`0 of 19`, Strictly Data-Free)**

---

## Abstract

We establish five exact computational and algebraic theorems governing the free group `F_2 = <L, R>`, its
orientation-preserving outer automorphism group `Out^+(F_2) = SL(2, Z)`, its finite quotients across the
polyhedral and binary polyhedral hierarchy `{S_3, A_4, 2T, S_4, 2O, A_5, 2I}`, and its action on the `3`-adic
Markoff character variety `x^2 + y^2 + z^2 = x y z (mod 3^k)`. First, we locate the exact congruence boundary
of the `Out^+(F_2)` action on Nielsen `T`-systems strictly between `A_4` (congruence, width `3`, order `24`)
and `S_4` (non-congruence, order `648`), and prove zero proper-subgroup fiber leaks for `2I` across all `24`
`(LR)^k` punctured-torus bundles (`k = 1..12`). Second, we resolve the `PSL(2, Z)` geodesic weave (`4,186`
primitive classes, trace `<= 200`) by orientation-reversal parity `P: L <-> R`, proving exact cancellation of
`2,082` `P`-pairs in `det(1 - L_s) / det(1 + L_s)`, exact bijection between primitive `det = -1` classes
(`|tr| <= 50`) and `P`-self-dual `PSL(2, Z)` squares, and the exact onset of palindromic reciprocity breaking
at trace `t = 12` (`T = 146`, `Delta = 148 = 4 x 37`, `Cl(Z[sqrt(37)]) = Z / 3Z`). Third, we certify the
`3`-adic Kempner congruence tower order `|G_11| = 24 * 3^68` through `mod 3^11`, the `216`-vertex normal
curvature quotient `Q_216 = O_243 / K_27`, and the open-book vs closed-torus relative gluing homology of `P =
T_w T_v T_u = S^(-9)` (`3` vs `9` kernel planes). Fourth, we prove that because `-1 = 2^2` in `F_5`,
orientation reversal `P` lifts to an inner element `P_sl = L^2 R^2 L^2` of `SL(2, F_5)`, giving an exact
linear unitary intertwiner `P_lin = qP tensor W_r(P_sl)` mapping the coupled directed operator `Y_join(r)` on
`Q_216 x Weil(5, r)` and its `15 x 15` `Fix(C)` Schur complement to their adjoints at fixed `r in {1, 2, 3,
4}` (forcing `Tr(H_skew(r)^3) = 0`), while keeping exact `Fix(C)` Schur condition ratios strictly below `11 /
10` across `O_27, O_81, Q_216` for all tested integer spectral parameters `z in {6, 7, 8, 9, 10, 12}`. Fifth,
we compute the exact orbit quotient of the `1,152`-state joint finite switch carrier under its `480`-element
native automorphism group `PSL(2, F_5) x (Z/2Z)^3` (`24` unanchored equivalence classes, `5` certified
countermodel axes; `192` classes and `7` axes under anchored `L`). Every theorem is backed by standalone,
deterministic, exact-arithmetic verification scripts and disjoint counterchecks.

---

## 1. Setup and Notation

Let `F_2 = <L, R>` be the rank-`2` free group with standard shear matrices `L = [[1, 1], [0, 1]]` and `R =
[[1, 0], [1, 1]]` in `SL(2, Z)`, cyclic element `C = R^-1 L`, commutator `K_c = R^-1 L^-1 R L`, and
orientation-reversing involution `P: (L, R) <-> (R, L)` induced by `P_gl = [[0, 1], [1, 0]]` (`det = -1`). For
any finite group `G`, let `Epi(F_2, G) / Inn(G)` denote the Nielsen `T`-systems on which `Out^+(F_2)` acts.
For `N = 3^k`, let `O_N` denote the orbit of `(3, 3, 3)` modulo `N` under the four signed Vieta-Hurwitz moves
`m_L(x, y, z) = (x, z, x z - y)`, `m_R(x, y, z) = (z, y, y z - x)`, and their inverses, with cyclic shift
`m_C(x, y, z) = (y, z, x)` and mirror involution `m_P(x, y, z) = (y, x, z)` satisfying `m_P o m_L o m_P =
m_R`.

---

## 2. Theorem 1: Non-Congruence Threshold of `Out^+(F_2)` and `2I` Fiber Rigidity

**Theorem 1.** *Consider the finite quotient family `{S_3, A_4, 2T, S_4, 2O, A_5, 2I}` acted upon by `Out^+(F_2)` via `T`-systems:*
1. *Exact congruence boundary:* `S_3` (Wohlfahrt cusp width `w = 2`, image order `|G_T| = 6`) and `A_4` (`w =
3`, `|G_T| = 24`) factor cleanly through the congruence quotients `SL(2, Z / 2Z)` and `SL(2, Z / 3Z)`. Every
quotient strictly past `A_4` — `S_4` (`|G_T| = 648`), `2T` (`|G_T| = 36,864`, `32` orbits, width `12`), `2O`
(`|G_T| = 2,654,208`), `A_5` (`3` `T`-systems of sizes `10, 10, 18`), and `2I` (`3` `T`-systems of sizes `40,
40, 72`, full action order `34748585774489121325056000`) — is **non-congruence**. In particular, on `2T`, the
`Gamma(6)` words `-(LR)^6` (`Epi(2T) = 768`) and `-(L^2 R^2)^2` (`Epi(2T) = 0`) separate modulo `8`.
2. *Punctured-torus bundle fiber decomposition:* For any hyperbolic monodromy `M in SL(2, Z)` of a
punctured-torus bundle `M_phi`, `Epi(pi_1(M_phi), 2T)` decomposes into `48` `Q_8`-fiber surjections (present
iff `tr(M)` is odd) plus `24` per `phi`-fixed `Inn(2T)`-orbit (nonzero only when `dim_{F_3} H_1 >= 2`). On
`m207 = -(LR)^2` (the unique `|w| <= 4` hyperbolic word in `Gamma(3)`), this gives `48 + 192 = 240` (`Epi(2O)
= 0`), while the `(LR)^k` tower (`k = 1..12`) cycles with period `12` through `{48, 240, 0, 768}`.
3. *`2I` zero-leak & Galois pairing:* Across all `24` signed `(LR)^k` bundles (`k = 1..12`), `2I` exhibits **`0` proper-subgroup fiber leaks** (while `2O` switches on `G`-fiber surjections only at `k = 9`, giving `1,728`), and `2I`'s two Galois-conjugate size-`40` `T`-systems satisfy exact equality `t_1 == t_2` on all `154` length-`<= 8` bundles.

---

## 3. Theorem 2: Parity-Resolved `PSL(2, Z)` Weave and `det = -1` Reciprocity Breaking

**Theorem 2.** *On the primitive hyperbolic conjugacy classes of `PSL(2, Z)` and `PGL(2, Z)` (`det = -1`):*
1. *Exact `P`-pair cancellation (`T <= 200`):* Among all `4,186` primitive `PSL(2, Z)` threads with trace `T
<= 200`, `4,164` form `2,082` `P`-conjugate pairs that split `1 : 1` between the Mayer transfer determinants
`det(1 - L_s)` and `det(1 + L_s)` and cancel identically from `det(1 - L_s) / det(1 + L_s)`, leaving the pure
`det = -1` Euler ratio (`matching Mayer to < 10^(-8) at s = 3 and < 10^(-11) at s = 4` for `t <= 50`). Zero
`P`-self-dual threads exist at continued-fraction length `0 (mod 4)`.
2. *Klein-four stabilizer hierarchy:* All `5` subgroups of `V_4 = {id, P, inv, P o inv}` populate at sharp onset traces: `V4_full` (`T = 3`), `P_inv_only` (`T = 4`), `inv_only` (`T = 15`), `trivial_chiral4` (`T = 20`, overtaking `P_inv_only` between `T = 150` and `T = 200`), and `P_only` (`T = 146`).
3. *Squaring bijection & reciprocity break (`|tr| <= 50`, `184` classes, `T <= 2,502`):* The squaring map `[g]
-> [g^2]` is a `1`-to-`1` bijection onto `P`-self-dual `PSL(2, Z)` classes (`22 / 22` at `T <= 200`).
Palindromic reciprocity holds for all `t <= 11` and breaks for the first time at **`t = 12, T = 146`** on the
inverse pair `[1, 2, 3]` and `[1, 3, 2]` over `Z[sqrt(37)]` (`Delta = 148 = 4 x 37`, norm-`-1` unit `6 +
sqrt(37)` of index `1`, `Cl(Z[sqrt(37)]) = Z / 3Z`), with `80` of `184` classes non-palindromic by `t = 50`.

---

## 4. Theorem 3: `3`-Adic Markoff Tower, `Q_216` Curvature Quotient, and Relative Open-Book Homology

**Theorem 3.** *On the `3`-adic Markoff orbit tower `O_{3^k}` and its integral lattice lifts:*
1. *Exact Kempner `3`-adic tower (`k = 3..11`):* The image `G_k` of `<L, R, C, sigma>` on `O_{3^k}` has exact `GF(3)` layer dimensions `d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14]`, cubing ranks `[2, 2, 3, 7, 7, 7, 12, 14]`, and exact order **`|G_11| = 24 * 3^68`**, certified without external tables by explicit `1,214`-step straight-line programs (`68` Hall generators, `2,278` commutators sifted with `0` residuals).
2. *Curvature quotient `Q_216 = O_243 / K_27`:* On `O_243` (`5,832` vertices), the two-generator commutator
subgroup `K_27 = <C L^12 C^-1 L^-12, C R^12 C^-1 R^-12> = Z/9Z x Z/3Z` is normal under `<L, R, C, P>` and acts
freely, yielding the `216`-vertex quotient `Q_216` with `|Fix_{Q_216}(C)| = 3`. Orientation reversal `P`
descends to an exact involution `qP` on `Q_216` swapping the two nontrivial points of `Fix(C)` while leaving
`W_6`'s Schur complement invariant and mapping `Y_1 = L + X + R^-1 + K_c + C K_c C^-1 + C^-1 K_c C` to
`Y_1^T`.
3. *Integral lift & open-book vs closed-torus gluing homology:* Lifting `(3, 3, 3)` to primitive columns `u =
(1, 0)`, `v = (1, -3)`, `w = (-2, 3)` with Dehn transvections `T_v a = a + det(v, a) v` gives `P_lift = T_w
T_v T_u = S^(-9)` (`S = T_q`, `q = (1, -1)`), full `SL(2, Z)` centralizer `+-S^n`, `3` distinct index-`3`
column lattices `S^n Lambda`, and relative double quotient `Z^2 / (Lambda + S^n Lambda) = Z / gcd(3, n) Z`
(`34` order-`3` vs `64` order-`1` signed gluings on `-24 <= n <= 24`). On the boundary `Y`, open-book homology
`H_1(Y) = Z e_1 + (Z/9Z) q` admits `3` torsion-avoiding `Z/3Z` kernels, whereas the closed torus
`H_1(Y_closed) = Z e_1 + (Z/9Z) q + Z t` admits `9` kernel planes (`2` false-positive matches if the section
coordinate `t` is omitted).

---

## 5. Theorem 4: Inner `SL(2, F_5)` Mirror Intertwining on `Q_216 x Weil(5, r)` and Schur Spectral Ceiling

**Theorem 4.** *Let `W_r` (`r in {1, 2, 3, 4}`) be the exact `5`-dimensional unitary Weil representation of `SL(2, F_5)` over `Q(zeta_5)`, and let `Y_join(r) = sum_{m in Y_1} M_{Q_216}(m) tensor W_r(m)` on `Q_216 x C^5` (`dim = 1,080`) with `15 x 15` `Fix(C) x C^5` Dirichlet-to-Neumann Schur complement `S_join(r)`:*
1. *Exact inner mirror lift:* Since `-1 == 2^2 (mod 5)`, the outer mirror `P_gl = [[0, 1], [1, 0]]` lifts to
the inner matrix `P_sl = L^2 R^2 L^2 = [[0, 2], [2, 0]] in SL(2, F_5)`. For every `r in {1, 2, 3, 4}`,
**both** the linear unitary operator `P_lin = qP tensor W_r(P_sl)` and the anti-unitary operator `P_anti = qP
tensor (W_r(S) o K)` satisfy `P Y_join(r) P^-1 = Y_join(r)^dagger` identically over `Q(zeta_5)` and `P
S_join(r) P^-1 = S_join(r)^dagger` on `Fix(C) x C^5` (`residual < 10^(-48)`).
2. *Vanishing odd skew traces:* Because linear unitary `P_lin` maps `S_join(r)` to `S_join(r)^dagger`, it anti-commutes with the Hermitian skew-part `H_skew(r) = (S_join(r) - S_join(r)^dagger) / (2i)` (`err < 10^(-48)`), locking `spec(H_skew(r)) = -spec(H_skew(r))` and forcing `Tr(H_skew(r)^3) = 0` (`err < 10^(-49)`) despite `Tr(H_skew(1)^2) = 4,726,395 / 10^6 != 0` (`and 1,877,617 / 10^6 for r = 2`).
3. *Exact Schur spectral ceiling across `O_27, O_81, Q_216`:* For every integer spectral parameter `z in {6,
7, 8, 9, 10, 12}`, `Sigma_DN(z I - W_6)` is symmetric circulant (`0` skew) across all three levels,
`Sigma_DN(z I - Y_1)` has `0` skew on flat `O_27` and `O_81` and exact nonzero rational skew on `Q_216` (`skew
/ re = 22,164 / 10^6` at `z = 6`), and the condition ratio across the entire grid obeys `kappa <= 1,071,764 /
10^6 < 12`. The normalized boundary transfer eigenvalues `lambda_sub` of `T = I - Sigma_DN(6I - W_6) / 6` are
exact rationals in `(0, 1)`: `17 / 33` (`O_27`), `6884677253 / 10378932597` (`O_81`), and `269071 / 446568`
(`Q_216`).

---

## 6. Theorem 5: Joint Automorphism Quotient of Registered Finite-Quotient Switches

**Theorem 5.** *On the explicit `1,152`-state finite carrier `Omega_joint = (Z/2Z)^6 x {Sylow-5 of SL(2, F_5)} x (Z/3Z)` encoding `(b_hand, b_tick, b_weil, b_gal, b_par, b_kramers, b_dir, b_sec)`:*
1. Under the full unanchored native automorphism group `Aut_joint = <g_P, g_Gal, g_J, g_L, g_R>` of order `480` (`PSL(2, F_5) x (Z/2Z)^3 = A_5 x (Z/2Z)^3`, since `-1 = 2^2 (mod 5)` makes `pP = pL^2 pR^2 pL^2` inner in `PSL(2, F_5)` and yields a central involution in `<g_P, g_L, g_R>`), `Omega_joint` decomposes into exactly **`24` equivalence classes** (certified independently by BFS closure, Burnside's lemma, and closed-form `P^1(F_5)` invariants), with `5` exhaustively separated countermodel axes (`I_wg = b_weil XOR b_gal`, `b_par`, `I_ht = b_hand XOR b_tick`, `b_sec != 0`, and section-anchored orientation).
2. Under the shear-`L` and pure-state anchored subgroup `Aut_rel = <g_Gal, g_L>` of order `10`, `Omega_joint` decomposes into exactly **`192` equivalence classes** (`96` orbits of size `2` and `96` of size `10`), with `7` exhaustively separated countermodel axes (`b_hand`, `b_tick`, `I_wg`, `b_par`, `b_kramers`, `I_dir`, and `b_sec`).

---

## 7. Reproducibility Index

Every theorem above reproduces directly via `python3 -I -B <script>` from the repository root with zero external data files:

| Theorem | Primary Reproducible Script | Script `SHA-256` (16 hex) | Independent Verification & Controls |
|---|---|---|---|
| Theorem 1 (`Out^+(F_2)` & `2I`) | `relays/agy_2026-12-07_w3/w3_out_f2_family_map.py` | `6aa5ec5d23091960` | `w3_control.py` (`3` faults, exit `1`), `w3_countercheck.py` (`Sym + Icosians`, `PASS`) |
| Theorem 2 (`PSL(2,Z)` Weave) | `relays/agy_2026-12-02_w2/w2_weave_parity_producer.py` | `8a41eede1ec11844` | `w2_control.py` (`3` faults, exit `1`), `w2_countercheck.py` (`PASS`) |
| Theorem 3a (`|G_11| = 24*3^68`) | `relays/agy_2026-12-02_c110/c110_kempner_inline_slp_producer.py` | `d29f1f7230a3f531` | `c110_control.py` (`3` faults, exit `1`), `c110_countercheck.py` (`PASS`) |
| Theorem 3b (`Q_216` & Open Book) | `relays/agy_2026-12-07_w4/w4_spectral_mirror_probe.py`, `relays/claims/peer/peer_q0225/verify_q0225.py` | `753fcf7aad488810`, `1085229753f14bb2` | `w4_control.py` & `control_q0225.py` (`3` faults each), `w4_countercheck.py` (`PASS`) |
| Theorem 4 (`Q_216 x Weil(5,r)`) | `relays/agy_2026-12-15_w5/w5_mirror_scale_producer.py` | `b45dd429fa91cad1` | `w5_control.py` (`3` faults, exit `1`), `w5_countercheck.py` (`SymPy + unblocked 1080x1080 + QQ + lattice`, `PASS`) |
| Theorem 5 (`Omega_joint / Aut`) | `relays/agy_2026-12-15_w6/w6_irreducible_bits_producer.py` | `13303060f110d828` | `w6_control.py` (`3` faults, exit `1`), `w6_countercheck.py` (`P^1(F_5)` invariants, `PASS`) |

0 of 19.
