"""Trace obstruction and its precise projective ambiguity at odd level."""
from sympy import Matrix,eye
import sys
sig=Matrix([[1,1],[1,0]])
g=Matrix([[-1,-1],[2,1]])
assert g*sig*g.inv()==-sig.inv() and g*g==-eye(2)
for n in (3,5,9,15,25):
    a=(sig.trace()-sig.inv().trace())%n
    if '--forget-sign' in sys.argv:a=(sig.trace()+sig.inv().trace())%n
    if not a:print("FAIL marked linear trace distinction");sys.exit(1)
print("DECISIVE: g conjugates sigma exactly to minus its inverse over the integers")
print("DECISIVE: marked traces differ at all odd N>1; quotienting central sign identifies the two conjugacy classes")
