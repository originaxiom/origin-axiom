"""Independent finite controls for the odd-length sharpening. No model sampling."""
from itertools import product
from math import gcd
import sys

def require(x,msg):
    if not x:
        raise SystemExit('FAIL: '+msg)

def repeated(w):
    return any(w[i:]+w[:i]==w for i in range(1,len(w)))

def shifts(m,n):
    seen = {}
    for w in product(range(1,4),repeat=m):
        if not repeated(w):
            continue
        for i in range(m):
            u=w[:i]+(w[i]+n,)+w[i+1:]
            require(not repeated(u) and u not in seen, 'lost injection')
            seen[u]=w
    return len(seen)

def bottom(n,short):
    count=0
    for x,y in product(range(n),repeat=2):
        if gcd(x,y,n)!=1:
            continue
        d=0 if short else next(t for t in range(n) if gcd(x-y*t,n)==1)
        b=(x-y*d)%n
        require(gcd(b,n)==1,'nonunit')
        c=((y-1)*pow(b,-1,n))%n
        require(((b+(1+b*c)*d)%n,(1+b*c)%n)==(x,y),'bottom row')
        # The rows of the product are (1+c*d,c) and (x,y) before the upper shear.
        require(((1+c*d)*y-c*x)%n==1,'top row')
        count+=1
    return count

if __name__=='__main__':
    mode=sys.argv[1:]
    require(mode in ([],['--even'],['--no-choice'],['--no-edit']),'arguments')
    m=4 if mode==['--even'] else 9
    w=(1,)*m
    v=tuple(2 if j%(m//(2 if m==4 else 3))==0 else 1 for j in range(m))
    require(repeated(w) and repeated(v) and sum(x!=y for x,y in zip(w,v))>=3,'distance')
    print('DECISIVE: distinct edited powers',sum(shifts(m,n) for m in (3,5,7,9) for n in ((0,) if mode==['--no-edit'] else (1,2,6,12))))
    print('DECISIVE: unimodular rows through modulus 60',sum(bottom(n,mode==['--no-choice']) for n in range(2,61)))
