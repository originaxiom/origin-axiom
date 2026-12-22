# Expectation, Q0207 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0207.md on the queue's branch (fam2-v1-unset-01, audit/physical-bridge-2026-09-05 at ea43676a7; on
either Q0008 flat odd bundle the conjugate two-plane of every nonzero Dirac eigenspinor carries nonzero pointwise
temporal charge). D8: premises P-887 and Q0008; none is this seat's.

This seat will read the card and its named PROOF.md (relays/claims/physical_holonomy_charge/PROOF.md at the card's commit)
and will not open the card's check.py or its output. Its own script relays/claims/banking/q0207_own.py will compute:
1. The charge compression: in a concrete compact symmetric pair (so(p+q) = k + p, several sizes), with T_h = i ad(h) on
   p complexified, psi = (a + ib, c + id) and J psi = (c - id, -a + ib), the 2x2 charge matrix on span{psi, J psi}
   vanishes for every h in k iff [a,b]+[c,d] = [a,c]-[b,d] = [a,d]+[b,c] = 0 (random vectors and planted solutions;
   the signs as the card writes them).
2. The Jacobi pairing: under those three equations the three squared bracket norms sum to zero, so the v_i commute
   (numerical identity on random data, and the sum-of-squares form symbolically).
3. The rank bound: the commuting real span lies in an abelian subalgebra, dimension at most the rank, 8 for compact E8
   (taken as the rank fact; checked for the so(n) models that the bound is the rank).
4. The holonomy bound by own code over F_25 = F_5[d]/(d^2 - 2): U and U^T generate SL(2, F_25) (closure, order 15600);
   the diagonal torus multiplies nonzero additive characters of U by the 12 nonzero squares, every orbit has size 12, so
   any representation with -I acting as -1 has dimension at least 12, contradicting 8.
The analytic steps (maximum-rank ball, Clifford invertibility, analytic continuation, deck equivariance) are read, not
recomputed; that -I acts as -1 on W is taken from Q0008. The verdict says so.
Expected verdict: ACCEPT if 1, 2 and 4 hold and the proof reads without a gap; RETURN if a sign in 1 differs from the
card or a step is undefined; REFUSE if the orbit bound fails (a nontrivial odd representation below dimension 12).
Failing control (--control): the cross sign reversed ([a,c]+[b,d]), so the equivalence in 1 fails; exit 1, no traceback.
