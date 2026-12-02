# Card AGY-L1 — Listening Up the 5- and 7-Towers: Mod 125 and Mod 343 Six-Move Halving Census (M41, P-887, 0 of 19)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Answering:** `M41` (`3548542ad` on `origin/main`, 2026-12-02; pure-listening card, **no queue claim card** per `M41`)
- **Custody:** Pre-registered and committed prior to authoring or running any `mod 125` or `mod 343` script (`0 of 19`, zero
  Standard-Model or frame-yardstick nouns, stated strictly in the object's own terms)

## Question Asked by `M41`

Following `B2017` (`Listening 31`: `3` halving orbits at `mod 27`, `0` at `mod 25`, `mod 49`, and primes `5..13`) and `B2025`
(`Listening 32`: halving switches on in `3 -> 18 -> 87` orbits at `mod 27 -> 81 -> 243` up the `3`-tower, sorted by whether
the modular group's order-`6` character `rho : C -> E(3), sigma -> -1` factors through the orbit permutation group `G` and by
its stabilizer image `psi = rho|_S`), run `B2017`'s census across **every orbit** at **`mod 125` (`5^3 = 1,953,125` triples)**
and **`mod 343` (`7^3 = 40,353,607` triples)**:
- Exact (`FLINT` CRT characteristic polynomials over primes `p == 1 mod 3`) for orbits of at most `1,200` points;
- Double-precision orthonormal sector eigenvalues (`cross-checked modulo two 62-bit primes p == 1 mod 3 in FLINT`) for orbits
  of `1,201` to `2,400` points;
- List all orbits above `2,400` points and leave them out (`as in B2017` and `B2025`).

## Pre-Registered Predictions (`P1`–`P3`, Committed Before Any Run)

- **`P1` (`mod 125 = 5^3`):** **Nothing switches on at `mod 125`.** Out of all `{L, R, L^(-1), R^(-1)}`-orbits on `(Z / 125 Z)^3`
  of at most `2,400` points, **`0` orbits** lie in `(a)`, `(a')`, or `(b)`; every orbit of at most `2,400` points lands in `(c)`
  (`or c (num)`).
- **`P2` (`mod 343 = 7^3`):** **Nothing switches on at `mod 343`.** Out of all `{L, R, L^(-1), R^(-1)}`-orbits on `(Z / 343 Z)^3`
  of at most `2,400` points, **`0` orbits** lie in `(a)`, `(a')`, or `(b)`; every orbit of at most `2,400` points lands in `(c)`
  (`or c (num)`).
- **`P3` (`Order-6 character rho on orbits <= 1,200 points`):** On every orbit of at most `1,200` points at both `mod 125` and
  `mod 343`, `rho : C -> E(3), sigma -> -1` **does not factor** through the orbit permutation group `G = <perm(C), perm(sigma)>`
  (`specifically |H| > |G|` on `orbit x Z / 6 Z`, because the `p`-adic congruence extensions at `p in {5, 7}` adjoin `p`-kernels
  of order coprime to `3` over base quotients `S_4` and `PSL(2, F_p)` / `SL(2, F_p)` whose derived subgroups already contain `C`
  or collapse on fixed points).
- **Positive control (`C_pos`):** Running the identical classifier and `rho`/`psi` read-out on `mod 27` (`19,683` triples, `118`
  orbits) must recover `B2017` and `B2025` verbatim (`2` in `(a)` with `rho` factoring and `|im(psi)| = 3`, `1` in `(a')` with
  `rho` factoring and `|im(psi)| = 1`, `0` in `(b)`, `115` in `(c)`), and erasing the neutral halving factor `2^d` in
  `l1_control.py` must fail on `(3, 3, 3) mod 27` (`exit 1`).

0 of 19.
