"""Exact sign-parity split of the golden polynomial on the full vector fibre."""
from itertools import product
from sympy import Matrix,zeros,eye
import sys
l=Matrix([[1,1],[0,1]]);r=l.T;c=l*r.inv()
moves=[c**j*t*c**(-j) for j in range(3) for t in (l,r)]
p=5
pts=[v for v in product(range(p),repeat=2) if any(v)]
idx={v:i for i,v in enumerate(pts)};n=len(pts)
w=zeros(n);z=zeros(n)
for j,v in enumerate(pts):
    for m in moves:
        u=m*Matrix(v);w[idx[tuple(int(t)%p for t in u)],j]+=1
    z[idx[tuple(-t%p for t in v)],j]=1
if '--identity-walk' in sys.argv:
    w=eye(n)
f=w*w-3*w+eye(n)
dims=[n-f.col_join(z-s*eye(n)).rank() for s in (1,-1)]
if dims[0]!=4:print("FAIL golden even dimension",dims);sys.exit(1)
print("DECISIVE: exact golden-polynomial kernel dimensions on even and odd vector states",*dims)
print("DECISIVE: direct sum dimension",sum(dims),"on 24 nonzero vectors mod five")
