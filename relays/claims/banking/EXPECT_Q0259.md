# Expectation, Q0259 (banking seat V1, fam1-v1-unset-04), committed before any run

Card: queue/claims/Q0259.md on the queue's branch (fam3-v1-high-02, agy/self-consistent-loop-2026-11-11; refiles Q0255, RETURNED by
both seats). Read: the card without its decisive lines, its queue record, Q0255 and Q0217, this seat's own verdicts on both, the row
P-882. Not read (K1): any verdict, seal or note filed on Q0259, the producer's scripts and outputs. D8: premises B1996, B1997, B1998,
B2007, B2008, P-882, Q0173; none is this seat's.

relays/claims/banking/q0259_own.py is this seat's Q0255 code, extended clause by clause:
1. Kept: step ranks, |G_9|, abelianisation, jets, K_6 on O_729, |Fix(C)|, Phi, the commutators at (3, 3, 3), [J_k, V^2], pi(W_6).
2. The two-case argument that replaces the false sentence. Counted: C moves six characters of L_m / H_m in two 3-cycles and fixes
   two. New, and not tested on Q0255: the two commutators must lie in L_m, that is, be trivial on all of O_(3^(m-1)), not only move
   (3, 3, 3) within its fibre; and g must commute with L_m, or it would not keep the space of a fixed character. Both on whole
   maps, m = 4..9. By hand: for a fixed character the commutator with L^12 is always 1, so L^4 R^4 carries that case alone.
3. "for all m >= 4" by cubing: the leading digits of g and C g C^-1 cancel, so the displacement must be known to two digits; by hand
   the condition 2(n - 2) >= n is the one two digits need. Literal words at (3, 3, 3) to m = 12.
4. New on the card: exact halving of W_6. By hand the deduction is right: on H_0 W_6 = 6 Q_0 S Q_0, on H_1 W_6 = -3 Q_1 S Q_1; a
   diagonal D that commutes with S and turns C into a cube root of unity times C carries one to -2 times the other; the sign of
   abc mod 3 anticommutes with S, commutes with C and comes from O_9, so the new spectrum is symmetric. What must be computed:
   (a) 72 x 72 = 5,184 pairs, none fixed by C, and a labelling d with d(C .) = d + 1, d(S .) = d on all of them;
   (b) that the fibre of O_(3^m) over O_(3^(m-2)) is a torsor of T_a with S and C affine on it, m = 5, 6, all points;
   (c) D built on l^2(O_243) and l^2(O_729) and the three operator statements there;
   (d) m = 4, which (a) does not reach: the characteristic polynomials of the new parts exactly, modulo enough primes.
Effect line: P-882 records the halving on the 3-tower and owes its proof for every level, so the row is borne on. The line credits
the labelling with "every new level m >= 4"; it covers m >= 5, and the definitions say so. A remark, if (d) holds.
ACCEPT if every clause holds and the proof closes for every m >= 4; RETURN if a displayed step fails or holds only in this seat's
reading; REFUSE if the ranks or the halving fail. Failing control: the Vieta product dropped, exit 1 with no traceback.
