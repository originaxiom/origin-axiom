"""Reversing a hyperbolic 2x2 determinant-one matrix on a torus fibre."""
import sys
from sympy import Matrix, eye
m=Matrix([[2,1],[1,1]])
g=Matrix([[-1,-1],[2,1]])
assert g*m*g.inv()==m.inv() and g.det()==1 and g*g==-eye(2)
# At s=1/2 in the mapping torus there is no seam identification between
# two distinct points at that same height. Test a nonpuncture 3-torsion point.
v=Matrix([1,0])
power=4 if "--fourth" in sys.argv else 2
if all(int(x)%3==0 for x in (g**power-eye(2))*v):
    print("FAIL test power fixes witness");sys.exit(1)
assert g**4==eye(2)
print("DECISIVE: reversor conjugates monodromy to inverse, squares to minus identity, fourth power identity")
print("DECISIVE: square moves 3-torsion point (1,0) to (2,0) at the middle fibre")
