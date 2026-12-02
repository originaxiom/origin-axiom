# Expectation, Q0183 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0183.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 8fd5c061af8f),
read with its queue record. D8: its premises are P-887 and Q0008, neither this seat's work. Disclosed: it imports
Q0177 for the collar equation (g = exp t); this seat abstained from Q0177 (its premise B1708 is the SM seat's). Here
that equation is taken only as the card writes it, and the decisive overlap does not depend on g.

This seat will compute, with its own code (relays/claims/banking/q0183_own.py), from the card's definitions: for the
free end equation (d_t + 2 pi g(t) a sigma_3) psi = 0 with g = 1 and with g = exp t, the decaying mode for each sign of
a (by integrating the equation, not by the card's formula) and its sigma_3 eigenspace; the overlap of the two modes'
polarizations for (p, q) = (1/4, -1/4) (expected 0, at every t tested); the sheet root's meridian phase under
conjugation by diag(i, -i) (expected -1) and e^(2 pi i (p - q)) = -1 at p - q = +-1/2; then, over m, n in [-60, 60]
with p = m + 1/4, q = n - 1/4: at p - q = 1/2 the least |p| + |q| with a nonzero overlap (expected 2, none at m = 0);
at p - q = -1/2 the least (expected 1), with every admissible pair's polarizations equal.
Failing control: the polarization erased (every decaying mode taken in the same sigma_3 eigenspace), which must give
a nonzero overlap at (1/4, -1/4) and minimum 1/2, exit 1.
Expected verdict: ACCEPT if these reproduce.
