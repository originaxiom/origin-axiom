# Card AGY-L2 — Listening Across Mixed Primes: Mod 135 = 27 x 5 and Mod 189 = 27 x 7 Six-Move Halving Census (M42, P-887, 0 of 19)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Answering:** `M42` (`1572591af` on `origin/main`, 2026-12-02; pure-listening card, **no queue claim card** per `M42`)
- **Custody:** Pre-registered and committed prior to authoring or running any `mod 135` or `mod 189` census script (`0 of 19`,
  zero Standard-Model or frame-yardstick nouns, stated strictly in the object's own terms)

## Question Asked by `M42`

Does the six-move halving of `B2017` and `B2025` survive combining the prime `3` with another prime (`5` or `7`)?
- Run the full orbit census across **every `{L, R, L^(-1), R^(-1)}`-orbit** at **`mod 135 = 27 x 5` (`2,460,375` triples)**
  and **`mod 189 = 27 x 7` (`6,751,269` triples)**:
  - Exact (`FLINT` CRT characteristic polynomials over primes `p == 1 mod 3`) for orbits of at most `1,200` points;
  - Double-precision orthonormal sector eigenvalues (`cross-checked by exact polynomial divisibility in FLINT at two 62-bit
    primes p == 1 mod 3`, plus exact `FLINT` CRT confirmation on any active `(a)/(a')/(b)` orbit up to `2,400` points!) for
    `1,201` to `2,400` points;
  - List all orbits above `2,400` points (together with their `mod 27` and `mod p` projections and size ratios) and leave
    them out.
- Report every orbit in `(a)`, `(a')`, or `(b)`, which `mod 27` and `mod p` orbits it lies over, its size against the
  product `|O_27| x |O_p|`, and `rho` and `psi` on it as in `B2025`.

## Pre-Registered Predictions (`P1`–`P4`, Committed Before Any Run)

1. **`P1` (The `(a')` sister `(3, 3, 15) mod 27` keeps `(a')` halving with *every* `mod 5` and `mod 7` orbit):**
   Because `(3, 3, 15) mod 27` has `|im(psi)| = 1` (a global `{C, sigma}`-equivariant `Z / 6 Z` colouring), pulling back that
   colouring along `pi_27 : O -> O_27(3, 3, 15)` constructs an explicit unitary diagonal intertwiner `U^(-1) (W|_{V_omega}) U
   = (1 / 2) W|_{V_0}` on **every** composite orbit `O` over `(3, 3, 15) mod 27` — regardless of which `mod 5` or `mod 7`
   orbit it pairs with and whether `|O| = 72 |O_p|` or splits strictly below `72 |O_p|`.
2. **`P2` (The two `(a)` sisters `(3, 3, 3)` and `(3, 3, 12) mod 27` split into three distinct regimes):**
   - **`P2a` (`(a)` kept on `1`-point fixed partners):** Over `(0, 0, 0) mod p` and `(2, 2, 2) mod p`, both `(a)` sisters stay
     isomorphic to `O_27` (`4` orbits of size `72 = 72 x 1` in **`(a)`**, `|Fix(C)| = 3`, `rho` factors, `|im(psi)| = 3` at
     each of `mod 135` and `mod 189`).
   - **`P2b` (`(a)` destroyed on generic non-quotient partners):** Over `(3, 3, 3) mod 7` (`28` points), `(3, 3, 3) mod 189`
     and `(3, 3, 12) mod 189` (`size 2,016 = 72 x 28`) lose halving and land in **`c (num)`** (`8` unpaired modes from `Q_6 x
     O_7`), even though `rho` still factors, `|im(psi)| = 3`, and `|Fix(C)| = 3`.
   - **`P2c` (`(a)` converts into `(a')` when `mod p` kills `<C>`):** Over `(-2, -2, 2) mod p` (`3` points, `S_3` action) and
     `(2, 0, 0) mod p` (`6` points, `S_4 / Z_4` action), `C` fixes `0` points of `O_p` while `G_{O_p}` factors through `G_27
     ->> S_4`, trivializing the point stabilizer to `{1}` (`|im(psi)| = 1`, `|Fix(C)| = 0`) and converting `(a)` into clean
     **`(a')`** halving on `216`-point orbits (`216 = 72 x 3`, and `216 < 72 x 6 = 432`).
3. **`P3` (Non-sister `mod 27` orbits):** `0` orbits `<= 2,400` over the `115` non-sister orbits of `mod 27` lie in `(a)`, and
   `0` lie in `(a')` unless a `mod p` quotient orbit acts freely on a pure `3`-kernel order-`3` stabilizer of leaf `18 mod 27`
   to drop `|im(psi)|` to `1`.
4. **`P4` (`B2025` criterion refined by composite moduli):** `(a')` holds iff `rho` factors and `|im(psi)| = 1`; whereas
   `rho` factoring + `|im(psi)| = 3` + `|Fix(C)| = 3` is **necessary but no longer sufficient** for `(a)` once a coprime
   modulus enlarges the stabilizer (`as shown by (3, 3, 3) mod 189`).

0 of 19.
