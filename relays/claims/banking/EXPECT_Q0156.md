# EXPECT — Q0156 (sm2, fam1-v1-unset-05), written before any run

- Groups.
  - |SL(2, F_25)| = 15600, perfect: expected.
  - G_E8 = (SL(2, F_25) x BD_5)/<(-I, j^2)>: order 156000; centre (Z/2 x Z/2)/Z/2 = Z/2. Commutator subgroup
    SL x <r> mapped injectively (j^2 is not in <r>), so 78000 and abelianization Z/2. All expected by hand.
- Hom tables.
  - Hom(2T, BD_5) = 1: 2T's quotients are 1, Z/3, A_4 and 2T, and BD_5 has no element of order 3.
  - Q_3 <-> BD_5 images of size 1 or 2: BD_5 has a single involution, and Q_3 has no element of order 4 and order
    prime to 5.
  - v_3(156000) = 1: 156000 = 2^5 * 3 * 5^3 * 13.
  - All expected.
- Markoff over F_25.
  - 15625 points, with kappa conserved under L, R and P (Vieta): expected.
  - The cusp leaf kappa = -2 has 25^2 + 3*25 + 1 = 701 points if the Q0150-type law carries over to F_25
    (-4 is a square there): expected.
  - The orbit partition [600, 60, 40, 1], the subgroup labels, the 2 global fixed points, m004's fibre triple in the
    600-orbit, and the Frobenius and swap fixed-point counts: no prior. I expect to compute them, realising each
    trace triple by a pair in SL(2, F_25) and taking the generated subgroup.
- B704: the minimal polynomial of sqrt(-3) + sqrt5 is x^4 - 4x^2 + 64 (my hand check). The degree-8 polynomial for
  sqrt(-3) + sqrt5 + sqrt(-7) is to be computed. "Kronecker multiplicativity across 22 odd primes" is not defined on
  the card beyond its name; I will read it as the factorization pattern mod p matching the product of Legendre
  symbols, if anything.
