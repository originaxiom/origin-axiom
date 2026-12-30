"""B1223 made again (its verification folder is empty): the cubic's S3 acts trivially on the three faces.
K = Q[x]/(x^3 - 12x - 5). If K is irreducible with a non-square discriminant, its Galois closure L has group S3 and
exactly one quadratic subfield, Q(sqrt(disc)). The faces are the quadratic subfields of F = Q(sqrt-3, sqrt5): Q(sqrt-3),
Q(sqrt5), Q(sqrt-15). If Q(sqrt(disc)) is none of them, L and F meet in Q, Gal(LF) = S3 x V4, a direct product, and S3
fixes each face. Triality would need the semidirect product V4 x| S3 = S4."""
from sympy import Poly, symbols, discriminant, factorint, sqrt, real_roots
x = symbols("x")
f = Poly(x**3 - 12*x - 5, x)
assert f.is_irreducible                                   # no rational root: +-1, +-5 all fail
d = int(discriminant(f))
sq = 1
for p, e in factorint(d).items():
    if e % 2: sq *= p
print("disc", d, "=", factorint(d), "; its squarefree part", sq, "; a square:", sqrt(d).is_integer)
assert d == 6237 and sq == 77 and not sqrt(d).is_integer   # Galois group S3; the resolvent is Q(sqrt77)
print("totally real:", len(real_roots(f)) == 3)
faces = {-3, 5, -15}
assert sq not in faces                                     # Q(sqrt77) is no face
print("Q(sqrt%d) is not among Q(sqrt-3), Q(sqrt5), Q(sqrt-15): L and F meet in Q, the group is S3 x V4, direct" % sq)
# the control: x^3 - 2 has disc -108 = -3 * 36, so its resolvent is Q(sqrt-3), a face; the same check must see it
g = Poly(x**3 - 2, x); dg = int(discriminant(g)); sg = 1
for p, e in factorint(dg).items():
    if e % 2: sg *= p
# factorint keeps the sign as the factor -1
assert g.is_irreducible and dg == -108 and sg == -3 and sg in faces
print("control: x^3 - 2 has the resolvent Q(sqrt%d), a face; there the S3 would move the faces" % sg)
