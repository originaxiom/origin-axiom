# Pre-Declared Expectations for Card AGY-C100 (Single-Statement Refile of Q0051: Branchless Quadratic-Character Point-Count Law on X_kappa(F_p), 0 of 19)

Committed prior to authoring or running any `AGY-C100` script in the branch (`identifications: none`, `imports: none`, zero Standard
Model nouns, strictly `0 of 19`). Splits out Statement 2 (`B1990` Open #1) of returned bundled card `Q0051` per `M36` (`- card id:
refiles Q0051`).

## Single Theorem & Hypotheses Tested

1. **Polynomial Conic-Fibration Identity over `Z[x, y, z, kappa]`:**
   - `(2 z - x y)^2 - (x^2 - 4)(y^2 - 4) - 4(kappa - 2) == 4(x^2 + y^2 + z^2 - x y z - (kappa + 2))` holds identically in
     `Z[x, y, z, kappa]`.
2. **All-Odd-Prime Branchless Quadratic-Character Point-Count Law:**
   - For every odd prime `p >= 3` and every `kappa in F_p`, `#X_kappa(F_p) = p^2 + ((kappa - 2) / p) * (3 + ((kappa + 2) / p)) * p + 1`,
     where `(a / p) in {-1, 0, +1}` is the Legendre symbol (with `(0 / p) = 0`), covering generic `kappa != +-2`, cuspidal `kappa = 2`
     (`p^2 + 1`), nodal `kappa = -2` at `p >= 5` (`p^2 + 3((-4)/p) p + 1`), and characteristic-`3` `p = 3, kappa = 1 == -2 mod 3` (`#X_1(F_3) = 1`).
   - Verified exhaustively by `O(p^3)` point counting across all `17` odd primes `3 <= p <= 61` (`499` `(p, kappa)` sectors, `0` mismatches)
     in the producer, and independently by `O(p)` 1D affine conic-bundle character sums across `20` odd primes `3 <= p <= 73` (`710` sectors,
     `0` mismatches) in the zero-shared-code countercheck, with standalone `c100_control.py` verifying that flipping `3 + ((kappa + 2)/p)` to
     `3 - ((kappa + 2)/p)` or omitting `x = +-2` singular fibers breaks the law (`exiting 1`).
