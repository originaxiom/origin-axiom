"""Main's own count. A line where the two records stand at right angles is an integer form
A(x^2+y^2)+Bx+C with B^2-4AC=1; one where they are alike is a primitive one with B^2-4AC=4.
Count the lines that part a point of the history's own line from its image. No folding."""
from fractions import Fraction as F
from itertools import product
from math import gcd, sqrt, ceil
def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def act(m,z):
    a,b,c,d=m;x,q=z;n=(c*x+d)**2+c*c*q
    return ((a*x+b)*(c*x+d)+a*c*q)/n,q/(n*n)
def lines(D,z,w):
    # |F(z)|/y = sqrt(D) sinh(dist) <= sqrt(D) sinh(length); bounds on A,B by it
    x,q=z;u,r=w
    ch=1+((x-u)**2+(sqrt(q)-sqrt(r))**2)/(2*sqrt(q)*sqrt(r))
    H=sqrt(D)*float(ch)*1.01+2            # sizes |F|/y at z, and the gradient, are both <= sqrt(D) cosh
    y=sqrt(q); Am=int(2*H/y)+2
    n=0
    for A in range(-Am,Am+1):
        # B from |2A x + B| <= 2H
        lo=ceil(-2*H-2*A*float(x))-1; hi=int(2*H-2*A*float(x))+1
        for B in range(lo,hi+1):
            if (B*B-D)%4: continue
            if A==0:
                if B*B!=D: continue
                # C free: B x + C between; count C
                a,b=sorted((-B*x,-B*u))
                Cs=range(int(a//1)-1,int(b//1)+3)
            else:
                k=(B*B-D)//4
                if k%A: continue
                Cs=(k//A,)
            for C in Cs:
                if gcd(gcd(A,B),C)!=1: continue
                f=A*(x*x+q)+B*x+C; g=A*(u*u+r)+B*u+C
                assert f!=0 and g!=0
                n+= (f>0)!=(g>0)
    assert n%2==0
    return n//2


def meets(w, odd):
    """(at right angles, alike) in one round of the history of the word w, with an exchange after it if odd"""
    m = (1, 0, 0, 1)
    for s in w: m = mul(m, (1, 0, 1, 1) if s == 'L' else (1, 1, 0, 1))
    if odd: m = mul(m, (0, 1, 1, 0))
    a, b, c, d = m; mid = F(a - d, 2 * c); R = F((a + d) ** 2 - 4 * (a * d - b * c), 4 * c * c)
    t = F(int(0.1234567 * sqrt(R) * 10 ** 6), 10 ** 6); z = (mid + t, R - t * t); v = act(m, z)
    return lines(1, z, v), lines(4, z, v)


def changes(w, odd):
    return sum(x != y for x, y in zip(w, w[1:])) + ((w[-1] == w[0]) if odd else (w[-1] != w[0]))


def run(most):
    seen = bad = wrong = 0
    for n in range(1, most + 1):
        for w in map(''.join, product('LR', repeat=n)):
            if w != min(w[i:] + w[:i] for i in range(n)): continue
            for odd in (0, 1):
                if not odd and len(set(w)) < 2: continue
                got = meets(w, odd); seen += 1; bad += got != (n, n + changes(w, odd)); wrong += got == (n, n + changes(w, 1 - odd))
    return seen, bad, wrong


if __name__ == '__main__':
    print('histories, one of each round, up to five letters: %d; not (n at right angles, n + c alike): %d; right with the changes counted for the other kind (control): %d' % run(5))
    print('one tick:', meets('L', 1), ' two ticks:', meets('LR', 0))
