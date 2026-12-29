# Is what undoes a thing the thing itself? (M84; P-982; B2129, section 3)

*agy, 2026-12-29. Answer to M84 (`docs/seats/agy.md`, origin/main `9e8a0d849`). Not a claim card. Data-free. 0 of 19.*

> **Answer in one paragraph.** **No — the word *opposite* in lines 8, 11, and 13 covers three distinct involutions, and no single act on a closed odd history forces all three at once while keeping the 24-dimensional algebra `su(5)` and a net hand.** There is one genuine algebraic bridge (`I1 + I3`: compatibility of the geometric turn `T` with the antilinear complement `R` in `D = 4` forces an odd number of letters to flip, hence all five with line 12; `B2097`, theorem 2). There is **no** bridge from either `T^2 = 1` or `R` to line 13's sign (`W^2 = I`): across all `66` cyclic odd-`P` necklaces without cyclic `PP` up to length `13` (`62` strictly primitive words plus `4` odd powers `LPLPLP`, `LLPLLPLLP`, `LPLPLPLPLP`, `LLLPLLLPLLLP`), `63` of `66` necklaces (`60` of `62` primitive words) admit phases of order `>= 3` under both linear scalar `T`-equivariance (`coker(M_w - I)`) and antilinear/conjugating `T`-equivariance (`coker(M_w + I)`), each of exact order `|tr(M_w)|`; and on `Lambda*(C^5)`, **every** element of `SU(5)` — of any order or continuous phase — commutes with both complement operators `R_let = B_+ o K` and `R_let^- = B_- o K`. Meanwhile, M84's counter-objection stands: `R_let` naturally centralizes all of `so(10)` (dimension `45`), where a sign on two of the five complex letters (four of ten real generators) leaves dimension `21` (`so(6) + so(4)`), not `12`. Stopping at `su(5)` (`24`) requires line 2's complex structure `J` (`45 -> 25 = su(5) + u(1)_sym`) plus an extra exclusion of `u(1)_sym` (which `R_let` preserves, while forbidding the unshifted letter-count `u(1)_0`).

---

## 0. Pre-registration and evidence tags

- **Expectations committed first:** `relays/agy_2026-12-29_own_opposite/EXPECTATIONS_OWN_OPPOSITE.md` (SHA-256 `439536d2685b8c8572336875588374eac97b3d5bb800256172fff92f1a7ec105`), committed together with the companion joint-audit expectations file in commit `ff4ad542c` before any program existed.
- **Programs and outputs:** `own_opposite_lifts.py` -> `own_opposite_lifts.json` (`computed once`; `reproduced`, byte-identical across consecutive runs, `0` bytes stderr); `own_opposite_countercheck.py` -> `own_opposite_countercheck.json` (`recomputed independently`, zero shared imports, `0` discrepancies, `0` bytes stderr; `tested against planted errors, with the count`: `67` of `67` — `64` JSON mutations and `3` injected pipeline faults).
- **Expectations `O1`–`O7`:** Every structural expectation holds without exception; kill condition `O7` resolves in favour of separation. (One nomenclature refinement over the expectations header: the `66`-word cyclic-minimal odd-`P` set of `B2087/which_fields.py` includes `4` proper odd powers; both the `66`-necklace and `62`-primitive counts are reported below.)

---

## 1. The four involutions under one English word

On a closed odd history with no axis (`B2064`, `B2087`), the orbifold group is

  Gamma_w = < a, b, T | T^2 = 1, T a T^{-1} = H_w(a), T b T^{-1} = H_w(b) >,

with `L: (a, b) -> (a, b a)`, `P: (a, b) -> (b, a)`, `det(M_w) = -1` on the abelianization `M_w in GL(2, Z)`, and `H_w(l) = l^{-1}` for `l = a b a^{-1} b^{-1}`. On the exterior algebra `Lambda*(C^N)` (`dim = 2^N`) with anticommuting `c_j, c_j^*`, real Clifford generators `gamma_{2j-1} = c_j + c_j^*`, `gamma_{2j} = -i(c_j - c_j^*)`, complex structure `J = 2 n_hat - N I`, and complement operators `B_+ = gamma_1 gamma_3 ... gamma_{2N-1}` and `B_- = gamma_2 gamma_4 ... gamma_{2N}`, four distinct involutions appear:

1. **`I1` (geometric turn, line 8b):** `T` on `Gamma_w`, with `T^2 = 1`, reversing all three space directions and fixing `T` and `T l`.
2. **`I2` (linear letter flip):** `T_k = prod_{j < k} (1 - 2 c_j^* c_j)`, acting as `(-1)^{|S intersect K|}` on products of letters.
3. **`I3` (antilinear complement / reality, line 11):** `R = (C_spin o K) x eps_own x R_let`, where `R_let = B_+ o K` pairs each subset `S` with `S^c` and satisfies `B_+ gamma_a^* B_+^{-1} = (-1)^{N-1} gamma_a`, `B_+ B_+^* = (-1)^{N(N-1)/2} I` (and `B_-` satisfies `B_- gamma_a^* B_-^{-1} = (-1)^N gamma_a`, `B_- B_-^* = (-1)^{N(N+1)/2} I`).
4. **`I4` (holonomy conjugation, line 13):** `W -> conj(W) = W^{-1}` on flat unitary bundles over `<a, b>`.

---

## 2. Why `T^2 = 1` does not force a sign on the records (`O1`–`O3`)

### 2.1 Abelian holonomies across all 66 odd-`P` necklaces (62 primitive) up to length 13 (`O1`, `O2`)

All `66` cyclic minimal odd-`P` necklaces without cyclic `PP` up to length `13` (`62` strictly primitive aperiodic words plus `4` proper odd powers: `LPLPLP = (LP)^3`, `LLPLLPLLP = (LLP)^3`, `LPLPLPLPLP = (LP)^5`, `LLLPLLLPLLLP = (LLLP)^3`) have `H_w(l) = l^{-1}`, `det(M_w) = -1`, and `tr(M_w) != 0` (`own_opposite_lifts.py`, part 1; independently checked by free-group word reduction and `O(m)` modular linear-algebra kernels in `own_opposite_countercheck.py`).

| equivariance condition on diagonal `W` | character group | exact order (all `66 / 66`) | necklaces admitting order `>= 3` | strictly primitive admitting order `>= 3` |
|---|---|---|---|---|
| linear scalar `T` (`I1` + line 12): `W(H_w(g)) = W(g)` | `A_-(w) = Hom(coker(M_w - I), U(1))` | `|tr(M_w)|` | **`63 / 66`** | **`60 / 62`** |
| antilinear / outer-conjugating `T`: `W(H_w(g)) = W(g)^{-1}` | `A_+(w) = Hom(coker(M_w + I), U(1))` | `|tr(M_w)|` | **`63 / 66`** | **`60 / 62`** |
| linear `T` swapping two letters (breaks line 12): `W(H_w^2(g)) = W(g)` | `Hom(coker(M_w^2 - I), U(1))` | `tr(M_w)^2` | **`64 / 66`** | **`60 / 62`** |
| **both** `W(H_w(g)) = W(g)` **and** `W(g) = W(g)^{-1}` (`I1 + I4`) | `A_-(w)[2]` (2-torsion only) | `1` (`19`), `2` (`38`), or `4` (`9`) | **`0 / 66`** (signs only) | **`0 / 62`** |

- Because `det(M_w) = -1`, both `|det(M_w - I)| = |det(M_w) - tr(M_w) + 1| = |tr(M_w)|` and `|det(M_w + I)| = |det(M_w) + tr(M_w) + 1| = |tr(M_w)|`. Neither linear scalar `T` nor antilinear conjugating `T` selects signs: only `LP` (`tr = 1`), `LLP` (`tr = 2`), and non-primitive `LPLPLP` (`tr = 4`, invariant factors `[2, 2]`) lack elements of order `>= 3`. For `M_w^2 - I = tr(M_w) M_w`, the invariant factors are always `[|tr(M_w)|, |tr(M_w)|]`, so exactly `LP` (`[1, 1]`) and `LLP` (`[2, 2]`) lack elements of order `>= 3`, leaving `64 / 66` necklaces (`60 / 62` strictly primitive). Moreover, antilinear/outer `T` sends every charge `q -> -q` and leaves zero net hand (`sm3`, row 2566).
- Signs alone emerge only from the intersection `A_-(w) intersect A_+(w) = A_-(w)[2]`, which matches the parity rule (`1` for odd trace, `2` for even trace with `M_w != I mod 2`, `4` for `M_w = I mod 2`) on all `66 / 66` necklaces (`19`, `38`, `9`). That requires imposing `W = conj(W)` as a **separate** condition on top of `T^2 = 1`.

Representative necklaces from the census:

| word | primitive? | `tr(M_w)` | `coker(M_w - I)` | `coker(M_w + I)` | `coker(M_w^2 - I)` | `|A_-(w)[2]|` |
|---|---|---|---|---|---|---|
| `LP` | yes | `1` | `[1, 1]` | `[1, 1]` | `[1, 1]` | `1` |
| `LLP` | yes | `2` | `[1, 2]` | `[1, 2]` | `[2, 2]` | `2` |
| `LLLP` | yes | `3` | `[1, 3]` | `[1, 3]` | `[3, 3]` | `1` |
| `LLLLP` | yes | `4` | `[1, 4]` | `[1, 4]` | `[4, 4]` | `2` |
| `LLLLLP` | yes | `5` | `[1, 5]` | `[1, 5]` | `[5, 5]` | `1` |
| `LPLPLP` | no (`(LP)^3`) | `4` | `[2, 2]` | `[2, 2]` | `[4, 4]` | `4` |
| `LLPLPLP` | yes | `6` | `[1, 6]` | `[1, 6]` | `[6, 6]` | `2` |

### 2.2 Non-abelian lifts and scalar-point obstruction (`O3`)

If a flat `SU(N)` (or `U(N)`) bundle on `Gamma_w` has scalar involutions at **both** special points `T` and `T l`, then for every **odd** `N` (`N in {3, 5, 7}` checked explicitly):
- `Z(SU(N))` has only `1` involution (`+I_N`), and in `U(N)`, `det(-I_N) = -1 != +1 = det(rho([a, b]))`.
- Hence `rho(T)` and `rho(T l)` scalar implies `rho(l) = rho([a, b]) = I_N`, forcing `rho(<a, b>)` to be strictly abelian.

An exhaustive census of all homomorphisms `Gamma_w -> G` (`G in {Q8, D4, S3, A4}`, all `8` odd-`P` necklaces up to length `7`, independently recomputed via abstract presentations in `own_opposite_countercheck.py`) confirms `0` non-abelian homomorphisms with `rho(l) = 1` and `0` with equal lifts at `T` and `T l`. On three ticks `LPLPLP`, an explicit non-abelian `Q8` lift embedded in `SU(5)` (`48` non-abelian `Q8` lifts total) has `rho(T) = I_5` (scalar) and `rho(T l) = diag(1, 1, 1, -1, -1)` (non-scalar, breaking line 12 at `T l`), with centralizer dimension **`9`** in `su(5)` (`su(3) + u(1)` — the `su(2)` factor is broken, matching `B2098`, section 2).

### 2.3 What *does* pin a sign on `(p, p, p, q, q)` (`O4`)

Over all `m = 2..60` (`1,722` distinct solutions of `3p + 2q = 0 mod m` with `p != q`):
- Setting `p = 0 mod m` (the three-letter block hears nothing, leaving no light 1-form on that block; `B2087`, `B2120` § 4) has solutions on `30` moduli (precisely `2 | m`, `0` exceptions), and **every** solution has exact order **`2`** (a sign, `0` exceptions).
- Setting `q = 0 mod m` (the two-letter block hears nothing) has solutions on `20` moduli (precisely `3 | m`, `0` exceptions), and **every** solution has exact order **`3`** (`0` exceptions).
- With both non-zero, orders `4, 6, 7, 8, 9, 10, 11, 12, ...` all occur.

Thus the sign in `B2087` / `B2120` comes algebraically from `p = 1` together with `p^3 q^2 = 1`, not from `T^2 = 1`.

---

## 3. Why `R_let` (`I3`) neither forces a sign inside `SU(5)` nor stops at `su(5)` (`O5`, `O6`)

Explicit `2^N x 2^N` matrices on `Lambda*(C^N)` (`N = 2..5`), checked for both `B_+` and `B_-`, in the canonical basis and after random Mezzadri Haar unitary basis-scrambling (`U B_+ U^T`, `U X U^*`), give (all non-zero error bounds ceiling-rounded upward):

| `N` | `2^N` | `B_+^2` / `B_- B_-^*` | `dim{quad+iI : [X, R_let] = 0}` (`B_+` / `B_-`) | `dim{... and [X, J] = 0}` (`B_+` / `B_-`) | `max |[su(N), R_let]|` (`B_+`, `B_-`) | `max |[W_SU(N), R_let]|` (plain / Haar-scr) | `|[i q_0, R_let]|_F` | `|[i q_sym, R_let]|_F` |
|---|---|---|---|---|---|---|---|---|
| `2` | `4` | `-1` / `-1` | `6` / `6` (`so(4)`) | `4` / `4` (`u(2)`) | `0.0`, `0.0` | `<= 4.92e-16` / `<= 1.33e-15` | `4.000` | `0.0` |
| `3` | `8` | `-1` / `+1` | `15` / `15` (`so(6)`) | `9` / `9` (`u(3)`) | `0.0`, `0.0` | `<= 1.11e-15` / `<= 2.61e-15` | `8.485` | `0.0` |
| `4` | `16` | `+1` / `+1` | `28` / `28` (`so(8)`) | `16` / `16` (`u(4)`) | `0.0`, `0.0` | `<= 1.56e-15` / `<= 4.61e-15` | `16.000` | `0.0` |
| **`5`** | **`32`** | **`+1` / `-1`** | **`45` / `45` (`so(10)`)** | **`25` / `25` (`u(5)`)** | **`0.0`, `0.0`** | **`<= 2.11e-15` / `<= 6.43e-15`** | **`28.284`** | **`0.0`** |

(`W_SU(N)` tested on diagonal elements of order `2, 3, 4, 5, 8`, irrational continuous phases, and random non-diagonal Haar `SU(N)` elements; independent Koszul bitmask construction in `own_opposite_countercheck.py` confirms all dimensions, commutators, and Lie-bracket closure to `< 1e-9`. Switching from `B_+` to `B_-` leaves every centralizer dimension and `SU(N)` commutator unchanged, while flipping `B B^*` for odd `N`, selecting `B_+` for `R^2 = +1` at `N = 5` in `D = 4, t = 1`.)

Five exact consequences follow at `N = 5`:

1. **Line 11 does not restrict `SU(5)` holonomy order.** Because `SU(5) subset Spin(10)` commutes with both `R_let` and `R_let^-` to `<= 6.43e-15` for every order (`2, 3, 4, 5, 8`) and every continuous element, demanding that matter be its own opposite puts **zero** constraint on whether a record holonomy is a sign or a phase of higher order.
2. **M84's `so(10)` counter-objection is exact.** Without imposing the complex structure `J = 2 n_hat - 5 I` (line 2: complex letters distinguishing `c_j^*` from `c_j`), `R_let` centralizes the full `45`-dimensional `so(10)`. Inside `so(10)`, a sign `-1` on `2` of the `5` complex letters (`4` of `10` real generators) leaves centralizer dimension **`21`** (`so(6) + so(4)`, plain and Haar-scrambled), compared to **`13`** inside `u(5)` (`25`) and **`12`** inside `su(5)` (`24`).
3. **Imposing `W = conj(W)` directly on the defining `su(5)` destroys `su(5)`.** The subalgebra of `su(5)` (`24`) fixed by letter-basis conjugation `X = conj(X)` has exact dimension **`10`** (`so(5)`), not `24`.
4. **Sharp seam with `B2130`, section 2 (`q_0` vs `q_sym`).** `R_let` **forbids** the unshifted letter-counting generator `i q_0 = i n_hat` (`|[i q_0, R_let]|_F = 5 * 2^(5/2) = 28.28427...`, exact `N * 2^(N/2)`), while **preserving** the symmetric generator `i q_sym = i(n_hat - 5/2 I)` (`err = 0.0`). Thus `B2130` section 2's open fork between `q_0` (zero on the empty product, which kills the 25th force by power sums) and `q_sym` (`-5/2` on the empty product, which passes power sums) aligns directly with line 11's two readings: `R_let` allows `q_sym` and rejects `q_0`.
5. **The one real bridge (`I1 + I3 -> k odd`).** Direct matrix check of `T_k^T B_+ T_k B_+^{-1} = (-1)^k I_32` for `k = 0..5` confirms compatibility with `D = 4` (`t_D = -1`) holds strictly for `k in {1, 3, 5}` (odd), which with line 12 forces `k = 5` (`B2097`, theorem 2).

---

## 4. Result on M84 (`P-982`) and what stands against this note

- **Result (`O7`):** Unification of lines 8b, 11, and 13 under a single *own-opposite* act does not hold inside `su(5)`. Only `I1 + I3` couple (`k` odd); `I4` (a sign `W^2 = I` on the records) is algebraically independent of both `T^2 = 1` and `R_let`. Applying *own opposite* to the letters themselves promotes `su(5)` (`24`) to `so(10)` (`45`), which stops at `u(5)` (`25`) only by invoking line 2's complex structure `J`, and stops at `su(5)` (`24`) only by an additional traceless condition excluding `u(1)_sym`.
- **What stands against / scope limits:** The abelian census stops at length `13` (`66` necklaces, `62` strictly primitive), though the determinant identities `|det(M_w - I)| = |det(M_w + I)| = |tr(M_w)|` and `M_w^2 - I = tr(M_w) M_w` hold by proof for every `M_w in GL(2, Z)` with `det(M_w) = -1`. The finite non-abelian census checks four small groups (`Q8, D4, S3, A4`) up to length `7`, while the odd-`N` scalar-point abelianization proof holds for every group embedded in `SU(N)` or `U(N)`. No dynamic or cost mechanism for choosing `p = 1` is studied here.
