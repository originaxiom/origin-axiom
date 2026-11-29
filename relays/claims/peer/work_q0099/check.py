"""Exterior duality compares both Spin(10) chiralities for the same finite input."""
from collections import Counter
from itertools import product
import sys
charges=(-2,-2,-2,3,3)
sectors=[Counter(),Counter()]
for mask in product((0,1),repeat=5):
    q=sum(v*b for v,b in zip(charges,mask))
    sectors[sum(mask)%2][q]+=1
even,odd=sectors
assert sum(charges)==0 and even!=odd
for k in (1,3):assert all(sum(v**k*m for v,m in sec.items())==0 for sec in sectors)
mirror=Counter({-q:n for q,n in even.items()})
if (even if '--retain-parity' in sys.argv else odd)!=mirror:
    print("FAIL charge reversal");sys.exit(1)
print("DECISIVE: even and odd Fock sectors give conjugate distinct charge histograms with vanishing linear and cubic traces")
print("DECISIVE: the same five-dimensional determinant-one input admits both exterior parities")
