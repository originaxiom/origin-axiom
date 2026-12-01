# EXPECT — Q0150 (sm2, fam1-v1-unset-05), written before any run

- The law #X_kappa(F_p) = p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1 for every odd p and every kappa.
  - At p = 3 it predicts 16, 1 and 10 for kappa = 0, 1, 2 (my hand check: 9 + 1*2*3 + 1, 9 - 3*3 + 1, 9 + 0 + 1),
    matching the card's [16, 1, 10].
  - The identities (2z - xy)^2 - (x^2 - 4)(y^2 - 4) - 4(kappa - 2) = 4(x^2 + y^2 + z^2 - xyz - (kappa + 2)) are a
    direct expansion. I expect them to hold.
  - The character-sum derivation for all odd p is standard (a conic bundle over x, singular fibres at x = +-2), so I
    expect the law to hold.
- 499 sectors = sum of the 17 odd primes 3..61; I expect exhaustive counts to agree everywhere.
- Method: exhaustive enumeration over F_p^3 for p <= 61, a check of the identities in sympy, and my own proof of the
  general law by fibre counting written into the script (a hand derivation checked on further primes).
