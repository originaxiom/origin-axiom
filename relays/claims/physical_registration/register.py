"""Exact finite controls for registration. No data or external packages."""
from fractions import Fraction as Q
from itertools import product, permutations
from functools import lru_cache
import sys


def need(ok, reason):
    if not ok:
        print("FAILED:", reason)
        raise SystemExit(1)


@lru_cache(None)
def frames(n):
    # L^n R^n and its cyclic conjugates. Polynomial at fixed points.
    a,b,c,d = 1+n*n,n,n,1
    res = []
    for i in range(2*n):
        res.append((i>=1 and i<=n,c,d-a,-b))
        if i<n:
            a,b,c,d = a-c,a+b-c-d,c,c+d
        else:
            a,b,c,d = a+b,b,c+d-a-b,d-b
    need((a,b,c,d)==(1+n*n,n,n,1),"rotation")
    return res


def measured(i,j):
    # Both readings of L^j R^j are the same up to cyclic rotation.
    # Sum links between boundary pairs, with each double weighted by 1/2.
    ans = 0
    for s,a,b,c in frames(i):
        for t,A,B,C in frames(j):
            if s==t:
                continue
            v,w = a*B-A*b,a*C-A*c
            ans += c*v*v-b*v*w+a*w*w < 0
    need(ans%2==0,"normalization")
    return ans//2


def inverse(A):
    n = len(A)
    B = [[Q(u) for u in r]+[Q(i==j) for j in range(n)] for i,r in enumerate(A)]
    det = 1
    for j in range(n):
        pivot = next((i for i in range(j,n) if B[i][j]),None)
        need(pivot is not None,"singular")
        if pivot!=j:
            B[j],B[pivot]=B[pivot],B[j]
            det=-det
        p=B[j][j]
        det*=p
        B[j]=[x/p for x in B[j]]
        for i in range(n):
            if i!=j:
                q=B[i][j]
                B[i]=[x-q*y for x,y in zip(B[i],B[j])]
    return det,[r[n:] for r in B]


def multiply(A,v):
    return tuple(sum(x*y for x,y in zip(row,v)) for row in A)


def rank_tests(A,omit):
    for n in range(1,len(A)+1):
        C = [[A[i][j]+int(omit and i==j) for j in range(n)] for i in range(n)]
        d,B = inverse(C)
        need(d==(-1)**(n//2),"integral unit determinant")
        u=tuple(row[-1] for row in B)
        need(multiply(C,u)==(0,)*(n-1)+(1,),"endpoint signal")
        need(sum(x*x for x in u)==4*(n//2)+1,"gain")
        need(all(x.denominator==1 for row in B for x in row),"lattice")
    need(all(a==2*min(i,j)-(i==j) for i,row in enumerate(A,1)
             for j,a in enumerate(row,1)),"contact formula")
    print("DECISIVE: endpoint contact pairs and inverse tests",len(A)**2,len(A))


def tick(A,route,p,pack,invert=False):
    n=len(route)
    regs=list(p)
    result=[None]*n
    for i in range(n):
        j,v=pack[route[i] if invert else i]
        if not invert and i==j:
            v+=p[i]
        regs[i]+=(-1 if invert else 1)*A[i][j]*v
        if invert and i==j:
            v-=regs[i]
        result[i if invert else route[i]]=(j,v)
    return tuple(regs),tuple(result)


def runs(A):
    count=0
    for n in range(2,7):
        for perm in permutations(range(1,n)):
            order=(0,)+perm
            route=dict(zip(order,order[1:]+order[:1]))
            p=tuple(i+2 for i in range(n))
            v=tuple(2*i+3 for i in range(n))
            packets=tuple(enumerate(v))
            for _ in range(3):
                v=tuple(x+y for x,y in zip(p,v))
                target=tuple(x+y for x,y in zip(p,multiply(A[:n],v)))
                for _ in range(n):
                    old=(p,packets)
                    p,packets=tick(A,route,p,packets)
                    need(tick(A,route,p,packets,True)==old,"lost information")
                need(p==target and packets==tuple(enumerate(v)),"wrong global return")
                count+=1
    print("DECISIVE: reversible full returns over all directed cycles",count)


def tail(A):
    # Every pair meets, yet the measured self fraction at a large digit drops.
    for m in range(1,9):
        for v in product((0,1,2),repeat=m):
            if not sum(v):
                continue
            n=m+1
            actual=sum(x*y for x,y in zip(A[n-1],v))
            need(actual==2*sum(i*t for i,t in enumerate(v,1)),"saturated witness")
    print("DECISIVE: complete-contact finite baths",sum(3**m-1 for m in range(1,9)))


if __name__=="__main__":
    need(sys.argv[1:] in ([],["--drop-defect"]),"usage")
    A=[[measured(i,j) for j in range(1,25)] for i in range(1,25)]
    rank_tests(A,bool(sys.argv[1:]))
    runs(A)
    tail(A)
