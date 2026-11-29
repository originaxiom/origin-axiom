"""Compute the square of the antiholomorphic normalizer on both spin lifts."""
import sys
from sympy import Matrix, eye, zeros

one = eye(2)
w = Matrix([[0,-1],[1,-1]])
def block(a,b,c,d):
    return a.row_join(b).col_join(c.row_join(d))
a = block(w,-one,w*w,w*w-w)
b = block(-w,one,w*w,one)
def translation(t):
    return block(one,t,zeros(2),one)
# In basis (1,w), conjugation fixes 1 and sends w to -1-w.
bar = Matrix([[1,-1],[0,-1]])
j = block(bar,zeros(2),zeros(2),bar)
phi = translation(w if "--reverse" in sys.argv else -w)*j
if phi**2 != translation(one):
    print("FAIL square is not translation by +1");sys.exit(1)
assert phi**4 == translation(2*one)
for source in (a,-a):
    target = -source
    x = b*target
    y = b.inv()*target.inv()*b.inv()*target*b.inv()
    assert phi*source*phi.inv() == x and phi*b*phi.inv() == y
    assert x.inv()*y*x*y*x == target and y.inv()*x.inv()*y.inv()*x == b
print("DECISIVE: both signed-generator transports and both inverse words hold over the integers")
print("DECISIVE: square of the lift on coordinates translates by +1 and fourth power by +2")
