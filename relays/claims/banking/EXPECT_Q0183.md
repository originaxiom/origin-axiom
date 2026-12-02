# EXPECT — Q0183 (sm2), written before any run

A small "theorem" card, checkable exactly from its own definitions:
- the off-diagonal sheet root has phase -1 under conjugation by diag(i, -i);
- the decaying solution of (d_t + 2 pi g a sigma_3) psi = 0, for g = 1 and g = e^t, lies in the sigma_3 = sign(a)
  eigenspace, with amplitude exp(-2 pi |a| int g);
- the identity-overlap current psi_-^* psi_+ vanishes when the polarizations differ, which is the case at (p, q) = (1/4, -1/4);
- at p - q = 1/2 (n = m), the polarizations coincide for every m != 0, with |p| + |q| = 2|m| and minimum 2;
- at p - q = -1/2 (n = m + 1), they coincide for all m, with |p| + |q| = |2m + 1| and minimum 1.

I will check these symbolically (sympy) and over a range of integers, with the integer statements also proved by cases.
The physical reading (the temporal charge of a candidate source) is the card's identification. It asserts no solution or
coupling.

**Expected verdict: ACCEPT** if all of the above reproduce, since the card's reach is single and its hypotheses are
stated. RETURN if one of its terms (for example "the current from the two modes") cannot be pinned.
