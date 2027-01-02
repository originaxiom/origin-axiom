"""Exact regression on the two reported centre errors. No joint-event calculation."""
import sys
from itertools import product
from fractions import Fraction as F
from match import act, mul, conj, trace, axis, inter, need
from blocks import G,P,T0,T1,digits


def row(r,m):
    x,y=r
    a,b,c,d=m
    return x*a+y*c,x*b+y*d


def check(w,old):
    m=act(digits(w))
    a,b,c,d=m
    x=F(2)+F(a+d if old else a-d,2*b)
    need(x==axis(conj(T0,m))[0],('centre',w,x,axis(conj(T0,m))[0]))
    need(0<a-b-d<2*b,'centre bounds')
    for t,centre in ((T0,x),(T1,5-x)):
        z=conj(t,m)
        need(axis(z)[0]==centre,'reflected centre')
        if w==w[::-1]:
            need(inter(G,z)==P,'hit')
            dx=P[0]-centre
            dot=dx+P[1]
            n=2*trace(mul(G,z))-trace(G)*trace(z)
            need(13*(trace(z)**2-4*(-1)**len(w))*dot**2==
                 n*n*(1+P[1])*(dx*dx+P[1]),'angle square')
    X,Y=sorted(row((1,1),m),reverse=True)
    rev=[]
    while (X,Y)!=(1,1):
        digit=(X-1)//Y
        rev.append(digit)
        X,Y=Y,X-digit*Y
    need(tuple(reversed(rev))==digits(w),'unordered reconstruction')


def main(old):
    check((3,),old)
    for x,t,z in product(range(1,6),repeat=3):
        s=(x,1,1,-z)
        need(mul(act((x,t,z)),s)==mul(s,act((x+z+(1+x*z)*t,))),'intertwiner')
        need(mul(act((x+z,)),s)==mul(s,act((x+z,))),'sum')
    for n in range(1,9):
        for w in product((1,2,3),repeat=n):
            check(w,old)
    for j in range(3,33):
        for k in (0,2):
            check((3,)*(j+k)+(1,)+(3,)*(j-k),old)
    need(row((1,1),act(digits((1,3))))==row((8,3),act(digits((3,)))),'seed collision')
    print('PASS centres, bounds, squared angles at hits, chart change and row controls')


if __name__=='__main__':
    need(sys.argv[1:] in ([],['--old']),'argument')
    main(bool(sys.argv[1:]))
