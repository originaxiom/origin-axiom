# EXPECT — Q0203 (sm2), written before any run

The card claims three Gauss constraints for the geometric Q0008 connection and zero for the joined one, as the parallel
sections of the even adjoint. It also claims a coercive tail by the half-density substitution, a bump source that tells the
two cases apart, and that the seam forms cannot be injective pullbacks onto Q0180's Hessians (nullities 12 and 8).

The checkable content, which I will compute (sympy, exact):
- v = e^(-t) u turns int (e^(-2t)|u'|^2 + w^2 |u|^2) into int (|v'|^2 + |v|^2 + w^2 e^(2t) |v|^2) on zero-trace tail fields, with the
  norm int e^(-2t)|u|^2 = int |v|^2, so the form bounds the norm (scalar threshold 1);
- fixed spaces on so(3), the adjoint as R^3: for a rotation about n the fixed space is span(n); adding an element that
  reverses n (rotation by pi about a perpendicular axis, which is inversion on the axis) gives 0; the identity gives 3;
- for PSD S of nullity k and injective T, nullity(T^T S T) <= k (seeded exact cases, with equality reachable), so a
  Hessian of nullity 12 (or 8) is not an injective pullback of a form of nullity 3 (or 0), and the gaps are 9 and 8;
- the bump: <phi X, X> = int phi |X|^2 > 0 for phi >= 0 nonzero and X parallel and nonzero, so the source is not
  perpendicular to K.

Premises, not recomputed: Q0008's holonomies (centralizer so(3) for the geometric G, and the joint sheet action), and
Q0180's nullities 12 and 8. The Rellich/Poincaré and Riesz steps are the card's hand proof.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if one fails.
