"""Exact finite controls only. Standard library, no external state."""
from functools import lru_cache, reduce
from itertools import product
from math import lcm
from fractions import Fraction
from collections import Counter
import sys


def need(test, reason):
    if not test:
        raise SystemExit("FAILED: " + reason)


def mul(L, R):
    a,b,c,d = L
    x,y,z,w = R
    return tuple(v % 6 for v in (a*x+b*z, a*y+b*w, c*x+d*z, c*y+d*w))


def matrix(word):
    return reduce(mul, ((n,1,1,0) for n in word), (1,0,0,1))


def fixed(M,p):
    a,b,c,d = M
    return sum(((a-1)*i+c*j) % p == (b*i+(d-1)*j) % p == 0
               for i,j in product(range(p),repeat=2) if i or j)


def arithmetic(mode):
    A = list(product(range(6), repeat=4))
    space = lambda s: {m for m in A if (m[0]*m[3]-m[1]*m[2]) % 6 == s % 6}
    def words(n):
        return {matrix(w) for w in product(range(1,7),repeat=n)}
    n = 3 if mode=="--short" else 4
    need(words(n)==space((-1)**n), "unreachable block")
    need(words(3)<space(-1), "three digits should miss residues")
    neg = space(-1)
    need(len(neg)==144 and words(5)==neg, "odd image")
    hist = Counter()
    for M in neg:
        t = M[0]+M[3]
        a,b = fixed(M,2), fixed(M,3)
        need((a,b)==((3 if tuple(x%2 for x in M)==(1,0,0,1) else 1 if t%2==0 else 0),
                       2 if mode=="--drop-twist" or t%3==0 else 0), "character criterion")
        hist[a,b] += 1
    need(hist==Counter({(a,b):v for a,v in [(3,12),(1,36),(0,24)] for b in [0,2]}), "six classes")
    # Class survives moving the first letter of any word to its end.
    for m,n in product(neg,range(1,7)):
        p=(n,1,1,0)
        q=(0,1,1,-n)
        y=mul(mul(q,m),p)
        need(y in neg and all(fixed(m,r)==fixed(y,r) for r in (2,3)), "rotation")
    print("DECISIVE: positive and negative determinant images 144 each, fixed counts",sorted(hist.items()))


def phases(w):
    x=w if len(w)%2==0 else w+w
    a=tuple(i%2 for i,d in enumerate(x) for _ in range(d))
    return [a,tuple(1-j for j in a)] if len(w)%2==0 else [a]


def score(u,v):
    # Decompose position pairs into simultaneous-shift orbits. Count changes
    # around the circular list of mismatch signs, skipping all ties.
    from math import gcd
    n,m=len(u),len(v)
    total=0
    for r in range(gcd(n,m)):
        signs=[u[k%n]-v[(r+k)%m] for k in range(lcm(n,m))]
        s=[z for z in signs if z]
        total+=sum(x!=y for x,y in zip(s,s[1:]+s[:1]))
    return total


@lru_cache(None)
def I(c,d):
    return Fraction(sum(score(u,v)+score(u,tuple(1-j for j in reversed(v)))
                        for u in phases(c) for v in phases(d)),4)


def geometry(mode):
    small=[x for n in range(1,4) for x in product((1,2,3),repeat=n)]
    seams=edits=0
    for a,b,d in product(small[:12],small[:12],small):
        need(abs(I(a+b,d)-I(a,d)-I(b,d))<=(0 if mode=="--zero-seam" else 2)*len(d),"seam")
        seams+=1
    for d in small:
        for a in range(1,7):
            K=sum(min(a,j) for j in d)
            need(2*K-len(d)<=I((a,),d)<=2*K,"singleton remainder")
            if len(d)==1:
                need(I((a,),d)==2*K-int(a==d[0]),"single against single")
        need(I((1,),(1,2))==2,"mixed witness")
        for a in small[:12]:
            need(I(a+a,d)==2*I(a,d) and I(a,d)==I(d,a),"lifts")
    for a in product((1,2),repeat=4):
        for tail in ((1,), (3,1)):
            c=a+tail
            for shift in ((5,5,5,5),(0,5,1,3),(1,2,3,4)):
                e=tuple(x+y for x,y in zip(a,shift))+tail
                for d in small:
                    for w in (c,e):
                        K=sum(min(i,j) for i in w for j in d)
                        need(K<=I(w,d)<=2*K,"min bounds")
                    need(abs(I(c,d)-I(e,d))<=60*len(d) and I(e,d)*12>=I(c,d),"edit")
                    edits+=1
    print("DECISIVE: seams",seams,"edits",edits,"opponents",len(small))


if __name__=="__main__":
    flag=next(iter(sys.argv[1:]),"")
    need(flag in ("","--short","--drop-twist","--zero-seam") and len(sys.argv)<=2,"arguments")
    arithmetic(flag)
    geometry(flag)
