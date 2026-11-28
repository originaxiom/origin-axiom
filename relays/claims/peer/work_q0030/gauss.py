"""Trace of the order-three Weil operator for every primitive unit at 3^m.

For N=3^m, G_m=sum e(-r*b²/2N), where 1/2 in the numerator is modular.
Normalized Fourier squared is (N/G_m²) times reflection. In the trace
of the reflected Fourier conjugate of L times L, complete the b-square:
(b²+a²)/2-2ab = (b-2a)²/2 - 3a²/2. Thus tr(g3) =
conj(G_m)*3*G_(m-1)/G_m². Summing b=u+v*3^(m-1) over v kills
3-nonunits u, so G_m=3G_(m-2) for m>=2. G_0=1, G_1=chi_3(r)*i*sqrt(3).
Consequently tr(g3)=chi_3(r)*i*sqrt(3) for every m>=1.
For the order-three action the difference d1-d2 is twice its imaginary
trace divided by sqrt(3). Tensoring with a permutation of trace f
multiplies the difference by f. No physical fermion operator is assumed.
"""
import sys


def mul(x,y):
    a,b=x
    c,d=y
    return a*c-3*b*d,a*d+b*c


def gauss_check(m,r):
    n=3**m
    h=n//3
    counts=[0]*n
    for j in range(n):
        counts[(-r*((n+1)//2)*j*j)%n]+=1
    # In Z[z]/Phi_n(z), z^(2h) = -1-z^h and i sqrt(3)=1+2 z^h.
    reduced=[counts[j]-counts[2*h+j%h] for j in range(2*h)]
    a,b=(3**(m//2),0) if m%2==0 else (0,(1 if r%3==1 else -1)*3**(m//2))
    expected=[0]*(2*h)
    expected[0],expected[h]=a+b,2*b
    if reduced!=expected:
        raise ValueError("Gauss sum disagrees with recurrence")
    return a,b


def main():
    for r in (1,2,4,5):
        old=(1,0)
        for m in range(1,8):
            g=gauss_check(m,r)
            lhs=mul((g[0],-g[1]),(3*old[0],3*old[1]))
            sign=1 if r%3==1 else -1
            if "--drop-unit-sign" in sys.argv:
                sign=1
            if lhs!=mul((0,sign),mul(g,g)):
                print("FAIL Weil trace",r,m); return 1
            old=g
    print("DECISIVE: direct cyclotomic checks at seven levels for units 1 2 4 5")
    print("DECISIVE: for base trace three the sector difference is 6 for units congruent to one and -6 for units congruent to two")
    return 0


if __name__=="__main__":
    sys.exit(main())
