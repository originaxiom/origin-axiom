"""Controls for re-equilibrating a whole finite catalogue, with all digits in each box."""
from itertools import product
from math import exp, log, sqrt
import sys


def check(ok, why):
    if not ok:
        print('FAILED:', why)
        raise SystemExit(1)


def lifts(ds):
    s = tuple(i%2 for i,d in enumerate(ds*(1+len(ds)%2)) for _ in range(d))
    return [s] if len(ds)%2 else [s,tuple(1-t for t in s)]


def score(x,y):
    ans = 0
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            if a==b:
                continue
            h = 1
            while x[(i+h)%len(x)] == y[(j+h)%len(y)]:
                h += 1
            ans += x[(i+h)%len(x)]==b
    return ans


def I(x,y):
    return sum(score(u,v)+score(u,tuple(1-t for t in v[::-1]))
               for u,v in product(lifts(x),lifts(y)))/4


def dot(a,b):
    return sum(s*t for s,t in zip(a,b))


def inverse(A):
    n = len(A)
    R = [r+[float(i==j) for j in range(n)] for i,r in enumerate(A)]
    for j in range(n):
        p = R[j][j]
        check(p>0,"bad pivot")
        R[j] = [a/p for a in R[j]]
        for i in range(n):
            if i!=j:
                q = R[i][j]
                R[i] = [a-q*b for a,b in zip(R[i],R[j])]
    return [r[n:] for r in R]


def trace_value(x,A):
    # Direct determinant by Cholesky, no response matrix.
    n = len(x)
    L = [[0.]*n for i in range(n)]
    for i in range(n):
        for j in range(i+1):
            z = (i==j)+sqrt(x[i]*x[j])*A[i][j]-dot(L[i],L[j])
            L[i][j] = sqrt(z) if i==j else z/L[j][j]
    return sum(x[i]*A[i][i]/2-log(L[i][i]) for i in range(n))


def box(N,repeat):
    rings = [s for m in range(1,N+1) for s in product(range(1,N+1),repeat=m)
             if all(s<=s[j:]+s[:j] for j in range(1,m))]
    n = len(rings)
    k = 1/1000
    z = [1/sum(s==s[j:]+s[:j] for j in range(len(s))) if repeat else 1. for s in rings]
    A = [[k*I(x,y) for y in rings] for x in rings]
    check(A==list(map(list,zip(*A))),"asymmetric interaction")
    # Bounded additive word probe, including powers. This tests the
    # derivative on finite boxes, not an estimate of a high cusp limit.
    b = [sum(v/(v+1) for v in s) for s in rings]
    h = 0.0002
    check(max(map(sum,A))*exp(h*max(b))<0.9,"outside contraction")
    def solve(t):
        y = z[:]
        for _ in range(500):
            Y = [v*exp(t*q-dot(r,y)) for v,q,r in zip(z,b,A)]
            if max(abs(a-c) for a,c in zip(y,Y))<2.e-15:
                return Y
            y = Y
        raise RuntimeError("rest failed")
    x = solve(0.)
    J = inverse([[a+(i==j)/x[i] for j,a in enumerate(row)] for i,row in enumerate(A)])
    dx = [dot(u,b) for u in J]
    r = [dot(v,[dot(row,v) for row in J])/2 for v in A]
    derivative = dot(dx,r)
    def diff(t):
        return (trace_value(solve(t),A)-trace_value(solve(-t),A))/(2*t)
    central = (4*diff(h/2)-diff(h))/3
    check(abs(central-derivative)<2.e-10,"stationary trace derivative")
    check(abs(central-dot([v*q for v,q in zip(x,b)],r))>1.e-9,"omission invisible")
    return n


def terminal(wrong):
    count = 0
    for N in (11,91,917):
        for shape in (0,1,2):
            # g[n] between n^(-1/2) and twice that. Force from
            # V[n] in [1,4]/n², checking arbitrarily distorted ends.
            def g(n):
                return 1/sqrt(n)+(0 if wrong else n/(N*sqrt(N)))
            for n in range(4,N+1):
                v = [1, 1+3*(n>N//2), 1+((13*n+7)%4)][shape]/(n*n)
                lhs = 2*g(n)-g(n+1)-g(n-1)+v*g(n)
                check(lhs>=0.1*v/sqrt(n),"interior barrier")
                count += 1
            check(g(N+1)>g(N),"wrong outward difference")
    return count


if __name__=="__main__":
    check(sys.argv[1:] in ([],["--no-terminal-correction"]),"bad argument")
    print("DECISIVE: re-equilibrated derivative by box sizes for two activities",
          *(box(N,z) for N,z in product((2,3),(False,True))))
    print("DECISIVE: positive barriers through distorted ends",terminal(bool(sys.argv[1:])))
