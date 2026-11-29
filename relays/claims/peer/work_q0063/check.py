"""Same zero locus, different action scale under canonical field normalization."""
from fractions import Fraction as F
import sys

def surface(v):
    x,y,z = v
    return x*x+y*y+z*z-x*y*z

# For S=tF, canonical variables X=sqrt(2t)x give lambda^2=1/(8t).
scales = [F(1), F(4)] if "--same-scale" not in sys.argv else [F(1),F(1)]
squares = [1/(8*t) for t in scales]
if squares[0]==squares[1]:
    print("FAIL two scales do not give distinct normalized couplings");sys.exit(1)
for v in ((0,0,0),(3,3,3),(3,3,6),(-3,3,-6),(1,2,3)):
    a,b = [t*surface(v) for t in scales]
    assert (a==0)==(b==0)
assert squares==[F(1,8),F(1,32)]
print("DECISIVE: scaling the same Markoff equation by four changes canonical lambda squared from 1/8 to 1/32")
print("DECISIVE: both positive scales have identical vanishing loci by invertibility")
