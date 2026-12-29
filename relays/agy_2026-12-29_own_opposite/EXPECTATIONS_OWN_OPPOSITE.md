# EXPECTATIONS — is what undoes a thing the thing itself? (M84; P-982; B2129, section 3)

*agy, 2026-12-29. Written and committed alone, before any program of the suite in this directory exists. Data-free. 0 of 19.*

## Where it starts

M84 (2026-12-29; P-982; B2129, section 3): three lines of `docs/THE_ARGUMENT.md` may say one thing — matter is its own opposite (line 11), the turn done twice is nothing (line 8, second half), and what sits on the two records is a sign, a phase that undoes itself (line 13). Main asks two questions:

1. **Is there one act on a closed odd history that does all three at once?** If so, three lines become one. If the word *opposite* means distinct mathematical involutions, say so, and it is over.
2. **Where it speaks against the argument:** said of the five letters themselves, it gives ten real self-opposite generators whose orthogonal algebra has dimension 45 (`so(10)`) instead of 24 (`su(5)`), and a sign on two of the five letters leaves dimension 21 (`so(6) + so(4)`) instead of 12. Why would the principle stop at the letters?

## The map that is asked for (no yes-or-no thesis)

Work on the closed odd history orbifold group (no axis, `B2064`, `B2087`):

  Gamma_w = < a, b, T | T^2 = 1, T a T^{-1} = H_w(a), T b T^{-1} = H_w(b) >,

where `w` runs over all primitive closed odd histories in `{L, P}*` (odd count of `P`, no adjacent `PP` cyclically, minimal cyclic rotation, `tr(M_w) != 0`) up to length 13, with `L: (a, b) -> (a, b a)` and `P: (a, b) -> (b, a)`, abelianization matrix `M_w` in `GL(2, Z)` (`det M_w = -1`), and commutator loop `l = a b a^{-1} b^{-1}` satisfying `H_w(l) = l^{-1}`.

Alongside `Gamma_w`, work on the exterior algebra `Lambda*(C^N)` (`N = 2..6`, dimension `2^N`) with anticommuting operators `c_j, c_j^*`, real Clifford basis `gamma_{2j-1} = c_j + c_j^*`, `gamma_{2j} = -i(c_j - c_j^*)`, complex structure `J` distinguishing `c_j` from `c_j^*`, number operator `n_hat = sum_j c_j^* c_j`, and antilinear complement involution `R_let = P o K` pairing each subset `S` of `{1, ..., N}` with its complement `S^c`.

Map four distinct involutions that appear in the record under the English phrase *own opposite*:

- **I1 (geometric):** the closing turn `T` (`T^2 = 1`, acting as `-I_3` on the three directions of the closed space, fixing the two special points `T` and `T l`).
- **I2 (linear letter flip):** `alpha_k` sending `k` of the `N` letters `c_j -> -c_j` (`(-1)^r` on `r`-letter products when `k = N`).
- **I3 (antilinear complement / reality):** `R = (C_spin o K) x eps_own x R_let` on the spin in `D + 3` directions, the history's own spin, and `Lambda*(C^N)`.
- **I4 (holonomy inversion / conjugation):** `W -> W^{-1} = conj(W)` on flat unitary bundles `W` over `<a, b>`.

## Hand derivation, written before any program

1. **Abelian record holonomies under linear scalar `T` (`I1 + line 12`).** If `rho(T) = lambda I_N` is scalar on the `N` letters, equivariance `rho(T) W(g) rho(T)^{-1} = W(H_w(g))` reduces to `W(H_w(g)) = W(g)`, so 1D characters factor through `A_-(w) = Hom(coker(M_w - I), U(1))`. Since `det(M_w) = -1`, `|det(M_w - I)| = |det(M_w) - tr(M_w) + 1| = |tr(M_w)|`. Whenever `|tr(M_w)|` has an odd factor or invariant-factor exponent `> 2`, `A_-(w)` contains phases of order `> 2` (order 3, 4, 5, 8, ...), not only signs.
2. **Abelian record holonomies under antilinear / outer-conjugating `T`.** If `T` acts on the flat bundle by complex conjugation (`W -> conj(W) = W^{-1}` for diagonal unitary `W`, preserving the letters as a set without permuting them), equivariance requires `W(H_w(g)) = W(g)^{-1}`, so 1D characters factor through `A_+(w) = Hom(coker(M_w + I), U(1))`. Since `det(M_w) = -1`, `|det(M_w + I)| = |det(M_w) + tr(M_w) + 1| = |tr(M_w)|`. Thus antilinear `T` alone has the exact same order `|tr(M_w)|` and ALSO admits phases of order `> 2` — and in addition sends every charge `q -> -q`, erasing net hand (`sm3`, row 2566).
3. **Simultaneous linear `T`-invariance AND `W = conj(W)` (`I1 + I4`).** Imposing BOTH `W(H_w(g)) = W(g)` and `W(g) = W(g)^{-1}` cuts `A_-(w)` to its 2-torsion subgroup `A_-(w)[2] = {W : W^2 = 1}` of order `1` (odd trace), `2` (even trace, `M_w != I mod 2`), or `4` (`M_w = I mod 2`). That gives signs only, but requires an extra condition (`W = conj(W)`) on top of `T^2 = 1`.
4. **Non-abelian scalar-point obstruction for odd `N`.** If a flat `SU(N)` bundle on `Gamma_w` has scalar lifts at BOTH special points `T` and `T l` (line 12 at both points), then `rho(T)^2 = I_N` and `rho(T l)^2 = I_N` with `rho(T), rho(T l) in Z(SU(N))` force `rho(T) = rho(T l) = I_N` whenever `N` is odd (since `-I_N` has determinant `-1`). Hence `rho(l) = rho([a, b]) = I_N`, forcing `rho(<a, b>)` to be strictly abelian. Non-abelian lifts (such as `Q_8` on three ticks `LPLPLP`) require `rho(l) != I_N`, which breaks line 12 at `T l` (or reduces the centralizer inside `SU(5)`).
5. **The `p = 1` algebraic pin for `(p, p, p, q, q)` (`B2087`, `B2120`).** Among all commuting splittings `(p, p, p, q, q)` with `p^3 q^2 = 1` in `U(1)` (`p != q`), demanding `p = 1` (the three-letter block hears nothing, leaving no light 1-form on that block) forces `q^2 = 1`, hence uniquely the sign `q = -1`. Demanding `q = 1` forces `p^3 = 1` (order 3). That pin comes from `p = 1` and `p^3 q^2 = 1`, not from `T^2 = 1`.
6. **Centralizer of `R_let` (`I3`) on `Lambda*(C^N)` — why `I3` does NOT force `I4` inside `SU(N)` and why `so(2N)` appears.**
   - On the quadratic Clifford algebra of the `2N` real self-opposite generators `gamma_1, ..., gamma_{2N}`, the entire real Lie algebra `so(2N)` (dimension `N(2N - 1)`, `45` for `N = 5`) commutes with `R_let`.
   - Because `SU(N)` embeds inside `Spin(2N)` via `exp(i sum A_{jk} c_j^* c_k)` with `Tr(A) = 0`, **every** element of `SU(N)` — including every phase of order 3, 4, 8, and every continuous phase — commutes with `R_let`. Hence line 11 (`R_let`) imposes **zero** restriction on the order of an `SU(5)` holonomy on the records!
   - Preserving the complex structure `J` (the distinction between `c_j` and `c_j^*`, line 2) cuts `so(2N)` (`45`) down to `u(N) = su(N) + u(1)_sym` (`25`), where the extra generator is the **symmetric** grading `q_sym(S) = 2|S| - N` (`-N` on the empty product).
   - The **unshifted** counting operator `q_0(S) = |S|` (`0` on the empty product, `B2130` section 2) satisfies `R_let (i q_0) R_let^{-1} = -i(N - q_0) != i q_0`, so `R_let` **forbids** `u(1)_0` while preserving `u(1)_sym`!
   - Imposing `W = conj(W)` directly on the `N` letters shrinks `su(N)` (`24`) to `so(N)` (`10`), not `su(5)`.
   - On `so(10)` (`45`), a sign `-1` on 2 complex (4 real) letters leaves centralizer `so(6) + so(4)` (dimension `15 + 6 = 21`), not `12`.
7. **The one genuine algebraic coupling (`I1 + I3 -> I2`, already in `B2097`).** Compatibility of the geometric turn `T` (`I1`) with the antilinear reality operator `R` (`I3`) in `4 | D` forces `T` to flip an odd number `k` of letters (`(-1)^k = -1`). Together with line 12 (all letters alike) this forces `k = N` (all five letters flipped). It does **not** force `W^2 = I` on the records.

## Committed expectations, with kill conditions

| # | expectation | threshold | kills what |
|---|---|---|---|
| O1 | For every primitive closed odd history `w` up to length 13 (`tr != 0`): `|coker(M_w - I)| == |tr(M_w)|` and `|coker(M_w + I)| == |tr(M_w)|`; both groups have elements of order `> 2` whenever their exponent exceeds `2` | exact integers, 0 exceptions | derivations 1 and 2 |
| O2 | For every `w` up to length 13 (`tr != 0`): the intersection `{W : W(H_w(g)) = W(g) = W(g)^{-1}}` equals `A_-(w)[2]` of size `1` (odd trace), `2` (even trace, `M_w != I mod 2`), or `4` (`M_w = I mod 2`) | exact integers, 0 exceptions | derivation 3 |
| O3 | On `LPLPLP` and short curved histories up to length 7: every flat `SU(5)` lift with scalar `rho(T)` and scalar `rho(T l)` has `rho(l) = I_5` (abelian); explicit non-abelian `Q_8` lifts on `LPLPLP` have `rho(l) != I_5` and break scalarity at `T l` | exact | derivation 4 |
| O4 | Over all `m = 2..60`, solutions `(p, q)` in `Z/mZ` with `3p + 2q = 0 mod m`, `p != q`: those with `p = 0 mod m` exist iff `2 | m` and satisfy `2q = 0 mod m` (order 2 only); those with `q = 0 mod m` exist iff `3 | m` and satisfy `3p = 0 mod m` (order 3 only) | exact, 0 exceptions | derivation 5 |
| O5 | For `N = 2..5` in explicit `2^N x 2^N` exterior/Clifford matrices (and under random Haar unitary basis change to `< 1e-12`): the real Lie algebra of skew-Hermitian quadratic Clifford operators commuting with `R_let` has exact dimension `N(2N - 1)` (`6, 15, 28, 45`), its `J`-preserving subalgebra has exact dimension `N^2` (`4, 9, 16, 25`) equal to `su(N) + u(1)_sym`, every diagonal `SU(N)` element of order `2, 3, 4, 5, 8` and generic continuous phase commutes with `R_let` to `< 1e-12`, and `i q_0` fails to commute with `R_let` by norm `> 1` | exact ranks; `< 1e-12` commutators | derivation 6 |
| O6 | For `N = 5`: real letter-basis conjugation cuts `su(5)` (`24`) to `so(5)` (`10`); a sign on 2 complex (4 real) letters inside `so(10)` (`45`) leaves centralizer dimension `21`, while inside `su(5)` (`24`) it leaves `12` | exact ranks | derivation 6 and M84's counter-objection |
| O7 | **Kill condition for unification:** if O1, O2, O5, and O6 all hold, then no single act on `Gamma_w` simultaneously enforces line 8b (`T^2 = 1`), line 11 (`R_let`), and line 13 (`W^2 = I`) inside `SU(5)`: the English phrase *own opposite* covers three distinct involutions (`I1`, `I3`, `I4`), with one real bridge (`I1 + I3 -> k odd`) and no bridge to `I4` without either shrinking `su(5)` to `so(5)` or separately imposing `W = conj(W)` / `p = 1`. Conversely, if an exhaustive scan finds a single equivariant involution that enforces all three while keeping `su(5)` (`24`) and net hand `!= 0`, then our separation thesis is killed and reported as killed | exact structural verdict | unification vs. separation of P-982 |

## What will not be claimed

Any claim about nature or any of the 19 numbers. Any claim that `p = 1` is forced by dynamics. Any claim beyond exact finite-group and Lie-algebra structure.

## Literature

C. Chevalley, *The Algebraic Theory of Spinors* (1954); H. B. Lawson and M.-L. Michelsohn, *Spin Geometry* (1989); M. F. Atiyah, *K-theory and reality*, Q. J. Math. 17 (1966).
