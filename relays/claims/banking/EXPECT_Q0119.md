# EXPECT — Q0119 (sm2, fam1-v1-unset-05), written before any run

- The census rests on definitions not on the card. Its orderings, domains, restrictions, pass rule and dating rule are
  A94 sections 2 to 6, sealed at dd9b784d8 on the producer's branch; that commit is not on main. The card gives only
  short summaries.
- Its numbers rest on a SnapPy 3.3.2 / snappy_manifolds extraction and knot tables to 12 crossings (2977 Alexander
  polynomials, exceptional slopes, arithmetic invariants). SnapPy is not among the rerun's allowed packages, and the
  card's decisive script reads the extraction's files and checks their consistency rather than computing the census.
- I therefore expect not to be able to recompute the thirteen orderings within the allowed packages, which would mean a
  RETURN. What I can check from main's own frozen census (tetrahedra, volumes) and from standard facts:
  - M1: m003 and m004 tie at 2 tetrahedra, so m004 is not alone without "a knot complement".
  - M2: m003 and m004 have the same volume, so the same holds.
  - M7: the figure-eight has 10 exceptional slopes, the most of any one-cusped hyperbolic manifold, so it is near last
    under fewest-first.
  These agree with the card's direction.
- The dating rule rests on main's git history; whether every restriction's first match lies in main's oldest root
  commit is checkable with git. I expect to check it.
