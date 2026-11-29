"""A genus-one twist-knot comparison for the Alexander Mahler ordering."""
import sys
from sympy import Matrix, Poly, symbols

t = symbols("t")

def alexander(twists):
    form = Matrix([[1, 1], [0, twists]])
    return Poly((form - t * form.T).det(), t)

figure = -alexander(-1)
other = alexander(-1 if "--same-knot" in sys.argv else 2)
# For the complex conjugate roots of the reciprocal competitor the
# common modulus is one. Its Mahler measure equals its leading coefficient.
if other.discriminant() >= 0 or other.LC() != other.TC():
    print("FAIL competitor lacks a conjugate unit-circle pair")
    sys.exit(1)
measure = abs(other.LC())
assert figure.all_coeffs() == [1, -3, 1]
assert measure == 2 and figure.eval(measure) < 0
print("DECISIVE: the genus-one twist competitor has Mahler measure 2")
print("DECISIVE: the figure-eight expanding root lies strictly above 2")
