"""Finite controls for the order proof. Exact arithmetic except no floating inputs."""
from fractions import Fraction as F
from itertools import product
import sys


def require(ok, label):
    if not ok:
        print("FAILED:", label)
        raise SystemExit(1)


def readings(ds):
    w = ''.join(("0" if j % 2 == 0 else "1")*n
                for j, n in enumerate(ds*(1+len(ds)%2)))
    return [w] if len(ds)%2 else [w, w.translate(str.maketrans("01", "10"))]


def contact(c, d):
    # Four times the folded count. At each disagreement check the previous
    # disagreement for reversed type, in each orbit of the simultaneous shift.
    ans = 0
    for x,y in product(readings(c), readings(d)+readings(d[::-1])):
        from math import gcd
        p,q = len(x),len(y)
        g = gcd(p,q)
        for j in range(g):
            gaps = [x[i%p] for i in range((p//g)*q) if x[i%p]!=y[(i+j)%q]]
            ans += sum(v!=gaps[a-1] for a,v in enumerate(gaps))
    return ans


def saturation():
    opp = [ds for m in (1,2,3) for ds in product((1,2,4),repeat=m)]
    rests = [(), (1,), (1,1), (3,1,2), (21,1), (4,7,4), (1,4,1,4)]
    total = short = 0
    for d,rest in product(opp, rests):
        j = 2*max(d)+2
        def defect(a):
            ds = (a,)+rest
            return 8*sum(min(x,y) for x in ds for y in d)-contact(ds,d)
        u = defect(j)
        require(0<=u<=4*(len(rest)+1)*len(d), "outside mixed bound")
        require(all(defect(a)==u for a in (j+1,j+7,3*j)), "replacement threshold")
        short += defect(1)!=u
        total += 1
    require(short>0, "premature saturation invisible")
    print("DECISIVE: fixed remainder tests and early failures",total,short)


def moment(wrong):
    # The input is constant B from N on. Shoot from zero. The solution
    # returning to B has tail B+C/(n+1) in this exact model.
    totals = 0
    for N in (2,3,11,42):
        for B in (F(0),F(1),F(-5,3)):
            f = [F((n*n+3*n)%7-2,3) for n in range(N)]+[B]
            def V(n):
                return F(2,n*(n+2))
            def shoot(t1):
                t = [F(0),F(t1)]
                for n in range(1,N+1):
                    t.append(2*t[-1]-t[-2]+V(n)*(t[-1]-f[n]))
                return t,(N+2)*(t[-1]-B)-(N+1)*(t[-2]-B)
            a = shoot(0)[1]
            t,res = shoot(-a/(shoot(1)[1]-a))
            require(res==0,"unmatched tail")
            C = (N+1)*(t[N]-B)
            for n in (N+1,N+4,1009):
                def h(i):
                    return B+C/(i+1)
                require(2*h(n)-h(n+1)-h(n-1)==V(n)*(B-h(n)), "tail equation")
            short = sum(n*V(n)*(f[n]-t[n]) for n in range(1,N+1))
            require(short==t[N]-N*(t[N+1]-t[N]), "first moment boundary")
            # Infinite remainder by summing -2C/((n+1)(n+2)) for n>N.
            tail = -2*C/(N+2) if not wrong else 0
            require(short+tail==B, "lost the infinite tail")
            for i in range(1,N+1):
                z = sum(min(i,n)*V(n)*(f[n]-t[n]) for n in range(1,N+1))
                # Sum -2C/[n(n+1)(n+2)] by two neighbouring differences.
                require(z-i*C/((N+1)*(N+2))==t[i], "min kernel")
            totals += 1
    print("DECISIVE: exact screened moments with terminal tail",totals)


def length():
    def matrix(ds):
        a,b,c,d = 1,0,0,1
        for n in ds:
            a,b,c,d = n*a+b,a,n*c+d,c
        return a,b,c,d
    total = 0
    for m in range(1,6):
        for ds in product((1,2,5,23),repeat=m):
            a,b,c,d = matrix(ds)
            u,v,w,_ = matrix(ds[1:])
            n = ds[0]
            # Larger positive eigenvalue is between n*u and (n+3)*u.
            require(a+d==n*u+w+v, "trace split")
            def poly(t):
                return t*t-(a+d)*t+(-1)**m
            require(poly(n*u)<0<poly((n+3)*u), "length cut bracket")
            total += 1
    print("DECISIVE: geometric cutoff brackets",total)


if __name__ == "__main__":
    require(sys.argv[1:] in ([],["--truncate-tail"]), "bad argument")
    saturation()
    length()
    moment(bool(sys.argv[1:]))
