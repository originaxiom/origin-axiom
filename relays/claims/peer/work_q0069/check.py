"""Separate the central sign of triality from its conjugation on the walks."""
from collections import Counter
import sys

def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def inv(x):
    a,b,c,d=x
    return d,-b,-c,a
def neg(x):
    return tuple(-a for a in x)
def conj(g,x):
    return mul(mul(g,x),inv(g))
i=(1,0,0,1)
l=(1,1,0,1)
r=(1,0,1,1)
written=(1,1,-1,0)
c=neg(mul(inv(r),l))
if "--correct-display" in sys.argv:
    written=c
if written==c or mul(mul(written,written),written)!=neg(i):
    print("FAIL displayed matrix no longer witnesses the central-sign defect");sys.exit(1)
assert mul(mul(c,c),c)==i
powers=[i,c,mul(c,c)]
wp=[conj(g,l) for g in powers]
wm=[conj(g,r) for g in powers]
expected=Counter(conj(g,t) for g in powers for t in (mul(l,r),mul(r,l)))
expected[i]+=3
assert Counter(mul(a,b) for a in wp for b in wm)==expected
assert Counter(mul(b,a) for a in wp for b in wm)==expected
assert all(conj(c,t)==conj(written,t) for t in (l,r))
print("DECISIVE: displayed triality cubes to minus identity; minus R inverse L cubes to plus identity")
print("DECISIVE: both walk products equal three identities and the same six systoles over the integers")
