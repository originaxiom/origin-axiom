# EXPECT — Q0007 (sm2, fam1-v1-unset-05), written before any run

B2017 extends B2016 (my Q0166, ACCEPT) from cosets to orbits of points. The census takes every orbit of L, R and their
inverses on every leaf x^2 + y^2 + z^2 − xyz = k mod N, at N = 27, 25, 5, 7, 11, 13 and 49.
- The card has 417 orbits, leaving out 21 at mod 49 with more than 2400 points. It uses exact arithmetic to 1200 points
  and double precision from 1201 to 2400.

The card defines everything: the moves, the leaves, W, the neutral and charged sectors, and the categories (a), (a'),
(b) and (c). I expect to recompute it with my own code, exactly wherever flint's integer characteristic polynomials
finish in time:
- the orbits and their count on each leaf;
- for each orbit, p_neutral and S, as in my Q0166 script, with W on points instead of cosets;
- the category of each orbit.

I expect, as the card says, exactly three orbits in (a), (a') or (b), and in the whole's form (a): the three 72-point
orbits on the cusp's leaf k = 0 mod 27. My Q0166 found the whole's stabiliser class in (a) at mod 27 with 72 cosets,
which agrees. I have no independent prior on 417, or on the other moduli giving none.

One thing to check: whether each L, R orbit is closed under C. The sectors need C to act on the orbit. If an orbit is
not closed under C, I will follow the definition as written and report it.

**Expected verdict: ACCEPT** if the census reproduces.
