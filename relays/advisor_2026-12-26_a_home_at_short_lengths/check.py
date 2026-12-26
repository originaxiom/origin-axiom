"""What a turn may do inside E8, and how many copies it leaves. Exact: roots in halves, phases as whole numbers mod N.

    python3 check.py

(1) The roots of E8 as 112 + 128; under SU(5) x SU(5)': 24 + 24' + (10, 5) + (5bar, 10) and conjugates; under SO(10) x SU(4): (16, 4), (10, 6).
(2) A turn T acts on the forces by an element of E8 that leaves SU(5) (or SO(10)) alone. Done twice it has to be 1 on the forces that are left
    and -1 on the matter (because the three directions turned over give -1 on every spin). Per point, the net number of tens and of fivebars.
(3) The same turn on the spin of all eleven directions: which numbers of directions can be turned over so that twice is nothing."""
import itertools, collections
from fractions import Fraction as F
H=F(1,2)
R=[tuple(F(s)*(k==i)+F(t)*(k==j) for k in range(8)) for i in range(8) for j in range(i) for s in (1,-1) for t in (1,-1)]
R+=[v for v in itertools.product((H,-H),repeat=8) if sum(x<0 for x in v)%2==0]
assert len(R)==240 and all(sum(x*x for x in r)==2 for r in R)
# SO(10) on the first five, SU(4) = SO(6) on the last three: count
c=collections.Counter()
for r in R:
    a,b=r[:5],r[5:]
    c["45" if not any(b) else "15" if not any(a) else "(10,6)" if all(x.denominator==1 for x in r) else ("(16,4)" if sum(x<0 for x in a)%2==0 else "(16bar,4bar)")]+=1
print("SO(10) x SU(4):",dict(c)); assert (c["45"],c["15"],c["(10,6)"],c["(16,4)"],c["(16bar,4bar)"])==(40,12,60,64,64)
# the grading: the sum of two roots that is a root; phases must add up
S=set(R); kind=lambda r: ("0" if not any(r[5:]) or not any(r[:5]) else "2" if all(x.denominator==1 for x in r) else "1" if sum(x<0 for x in r[:5])%2==0 else "3")
bad=0
for r in R:
    for s in R:
        t=tuple(x+y for x,y in zip(r,s))
        if t in S and (int(kind(r))+int(kind(s))-int(kind(t)))%4: bad+=1
print("(16,4) in degree 1, (10,6) in 2, (16bar,4bar) in 3, forces in 0, adding up mod 4: exceptions",bad); assert bad==0
# n copies of one thing X with the same phase z: E8 > E7xSU(2), E6xSU(3), SO(10)xSU(4), SU(5)xSU(5): z^n = 1; asked: z^2 = -1
print("copies n with z^n = 1 and z^2 = -1:",[n for n in (2,3,4,5) if any((n*k)%4==0 for k in (1,3))])
# (2) per point. h = phases on the five of SU(5)' (whole numbers mod N, sum 0). tens: h_j; fivebars: h_j + h_k. Matter lives where twice is -1: phase +-N/4.
def table(N,tens,bars,free,total=None):
    out=collections.Counter(); hand=lambda p: {N//4:1,3*N//4:-1}.get(p%N,0)
    for h in free(N):
        t=sum(hand(x) for x in tens(h)); b=sum(hand(x) for x in bars(h))
        out[t,b]+=1
    return out
def su5(N):
    for h in itertools.combinations_with_replacement(range(N),4):
        yield h+((-sum(h))%N,)
pairs=lambda h:[a+b for a,b in itertools.combinations(h,2)]
for N in (4,8,16,24,40):
    o=table(N,lambda h:h,pairs,su5); ok=sorted({t for t,b in o if t==b}); print("E8, phases of order",N,": whole families per point (tens = fivebars):",ok)
def so10(N):                      # SU(4) phases x4 with sum 0, the centre of Spin(10) phase c (0..3 quarter turns) on the 16, -> (16,4): c + x
    for x in itertools.combinations_with_replacement(range(N),3): yield x+((-sum(x))%N,)
for N in (4,8,24):
    s=set()
    for x in so10(N):
        for c_ in range(4):
            p=[(c_*N//4+y)%N for y in x]
            s.add((sum({N//4:1,3*N//4:-1}.get(q,0) for q in p), all(q in (N//4,3*N//4) for q in p)))
    print("E8 with SO(10) left, order",N,": net sixteens per point",sorted({a for a,_ in s}),"; if no copy is lost:",sorted({a for a,f in s if f}))
# E7 and E6 by themselves
def e7(N):
    for u in range(N):
        for h in itertools.combinations_with_replacement(range(N),2): yield (u,)+h+((-sum(h))%N,)
o=table(24,lambda v:[v[0]+x for x in v[1:]],lambda v:[2*v[0]-x for x in v[1:]]+[-3*v[0]],e7); print("E7, order 24:",sorted({t for t,b in o if t==b}))
def e6(N):
    for a in range(N):
        for b in range(N): yield (a,b)
o=table(24,lambda v:v,lambda v:[v[0]+v[1]],e6); print("E6, order 24:",sorted({t for t,b in o if t==b}))
# (3) k directions turned over: (G1...Gk)^2 = (-1)^(k(k-1)/2) for G^2 = +1
print("eleven directions, k turned over, twice is nothing for k =",[k for k in range(1,11) if (k*(k-1)//2)%2==0])
