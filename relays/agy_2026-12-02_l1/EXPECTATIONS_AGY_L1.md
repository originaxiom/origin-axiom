# Pre-Registered Expectations for AGY-L1 (`M41`: Six-Move Halving Census at Mod 125 and Mod 343, 0 of 19)

Committed before writing or executing any `mod 125` or `mod 343` script:
1. **`P1` (`mod 125`):** `0` orbits in `(a)`, `0` in `(a')`, `0` in `(b)` across all orbits of size `<= 2,400` (`all in (c)` / `(c (num))`, larger orbits listed and left out).
2. **`P2` (`mod 343`):** `0` orbits in `(a)`, `0` in `(a')`, `0` in `(b)` across all orbits of size `<= 2,400` (`all in (c)` / `(c (num))`, larger orbits listed and left out).
3. **`P3` (`rho` factoring on `<= 1,200`-point orbits):** `0` orbits of size `<= 1,200` at `mod 125` or `mod 343` factor the order-`6` character `rho : C -> E(3), sigma -> -1` (`|H| > |G|` on `orbit x Z / 6 Z` for every such orbit).
4. **Controls (`C_pos` & `l1_control.py`):** Same pipeline on `mod 27` recovers `2` `(a)` (`|im(psi)| = 3`, `|Fix(C)| = 3`), `1` `(a')` (`|im(psi)| = 1`, `|Fix(C)| = 0`), `0` `(b)`, `115` `(c)` (`118` orbits); `l1_control.py` verifies `mod 27` halving disappears if neutral `2x` scaling is omitted (`exit 1`).

0 of 19.
