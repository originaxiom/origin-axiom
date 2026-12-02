# B2025 — Listening card 32: up the 3-tower the halving spreads, and B2009's criterion read on every orbit

Written 2026-12-02, after the runs. Data-free. 0 of 19.

## How this card was kept

The line was run in main's drafts, one step at a time. Each step's expectation was written into one file and hashed
before its run, and the file was only appended to. That file is carried here verbatim (`verification/EXPECTATIONS.md`).
Its six pre-registrations are matched to the hashes printed before each run in `EXPECTATIONS_HASHED.md`. Two predictions
failed and one control failed; all three are kept as written. [CORRECTED 2026-12-02, Review 95 (reader C): three
predictions failed (E3, P1, L2) and one control (P3); a seventh pre-registration, for B2009's exceptions on other
orbits, was added after filing and is labelled so in `EXPECTATIONS_HASHED.md`.]

## Seen first, and seen late (disclosed)

- **Seen first:**
  - B2017: the census of the halving at mod 27, 25, 49 and the primes 5 to 13 (three sisters at mod 27);
  - B2005: rho passes through the small group on omega's orbit at 27, 81 and 243;
  - B2011: the sector polynomials.
- **Seen late:** main read B2004 and B2009 only after its own last step. B2004 has W = 6 Q0 sigma Q0 on the neutral
  sector and -3 Qq sigma Qq on the charged ones. B2009 derives the halving on omega's orbit by twisting with rho through
  Ind_S^G. Main's "reduction" and its proof of the clean halving (the last section of EXPECTATIONS.md) re-derive B2004, and
  the case of B2009 where rho is trivial on the stabilizer. They are restated here and credited, not claimed.

## The system

B2017's moves, leaves, orbits and categories (a), (a'), (b), (c), unchanged:
- **The moves:** L, R and their inverses, on triples mod N; the leaf is k = x^2 + y^2 + z^2 - xyz.
- **The operator:** W is the six-move sum of B2011.
- **The sectors:** C(x, y, z) = (y, z, x) commutes with W; its eigenvalue 1 gives the neutral sector, w the charged one.

Added here:
- **sigma:** sigma(x, y, z) = (y, x, xy - z), an involution.
- **The order-6 character rho:** C -> 2 and sigma -> 3 in Z/6. It is the abelianization of the modular group
  Z/2 * Z/3, read on each orbit.

## The questions, in the order run

1. **Up the 3-tower:** every orbit's category at mod 81 and mod 243, a census as B2017's. Is the object silent there?
2. **B2009's criterion on every orbit:** on every orbit at mod 27 and 81, whether rho factors through the orbit's
   permutation group, and its image on a point's stabilizer, against the category. B2009 read it on omega's orbit alone.
3. **Whether the group is needed:** a cheap form computed along the orbit's graph alone, tested on every orbit at mod 27,
   81 and 243. Then its predictions for the orbits too large for the census, checked against their spectra.
