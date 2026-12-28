"""Terminal checks on the run-to-height map and the retained radial response."""
from fractions import Fraction as F
from itertools import product
from math import acosh, asinh, atan, exp, log, pi, sqrt
import sys


def check(ok, why):
    if not ok:
        print("FAILED:", why)
        raise SystemExit(1)


def apex():
    # Product maps give the two real endpoints. Rational tests, no rounding.
    n = 0
    parities = set()
    for m in range(1, 6):
        for digits in product((1, 2, 7, 53), repeat=m):
            a,b,c,d = 1,0,0,1
            for h in digits:
                a,b,c,d = a*h+b,a,c*h+d,c
            parities.add((m%2, sum(digits)%2))
            h = digits[0]
            # c X^2 + (d-a)X - b: negative root in (-1,0),
            # positive root in (h,h+1), allowing the left equality in test.
            def poly(t):
                return c*t*t + (d-a)*t-b
            check(poly(-1)>0>poly(0) and poly(h)<0<poly(h+1), "endpoint strip")
            disc = (a-d)**2+4*b*c
            check((c*h)**2 < disc < (c*(h+2))**2, "apex interval")
            n += 1
    check(len(parities)==4, "lost a parity")
    print("DECISIVE: digit frames covering four parities", n)


def diagonal():
    # In log height, -d² + a² has Green kernel e^(-a|r|)/(2a).
    # K=2 times that inverse. V is the induced size part.
    a,b = F(1,2),F(3,2)
    k,v = 1/a,1/b
    check(b*b-a*a==2, "mass shift")
    # Convolve the two kernels by splitting at 0 and r. Output given
    # as coefficients of exp(-a r), exp(-b r) for r>=0.
    first = k*v*(1/(a+b)+1/(b-a))
    second = k*v*(1/(a+b)-1/(b-a))
    check((first,second)==(k,-v), "resolvent identity")
    # Check the diagonal independently by the Fourier integral
    # on a finite interval with the missing tail bounded by 4/(3 pi L^3).
    L = 100
    inside = 2/pi*(atan(L/float(a))/float(a)-atan(L/float(b))/float(b))
    check(inside < float(first+second) < inside+4/(3*pi*L**3), "Fourier diagonal")
    print("DECISIVE: return diagonal", first+second)
    return first+second


def moment(wrong):
    # Score the leading one-sided part A0 at either sign of log height.
    # Weighting by exp(r/2) is done only after screening.
    a,b = F(1,2),F(3,2)
    v = F(0) if wrong else 1/b
    # r>=0 integral over s on [0,r] and [r,infinity); r<0 only [0,infinity).
    slow = 2-2*v*(1/(b-a)+1/(b+a))
    right = 2*v/(b-a)
    left = -2*v/(b+a)
    check(slow==0, "uncancelled end pole")
    q = right/(b-a)+left/(b+a)
    check(q==1, "first moment")
    # For each remaining exponential in the binomial expansion of A,
    # test the zero weighted moment by direct integration, no transform.
    for i in range(1,151):
        c = a+2*i
        slow_c = 1-v*(1/(b-c)+1/(b+c))
        fast_c = v/(b-c)
        opposite = -v/(b+c)
        check(slow_c/(c-a)+fast_c/(b-a)+opposite/(b+a)==0, "remainder")
    print("DECISIVE: pole residue and screened moment", slow, q)
    return q


def arc_check():
    # Length in one band of the semicircle. Compare with direct angle
    # antiderivative, including the turning point and a very tall apex.
    n = 0
    for h in (5, 6, 8, 11, 23, 308):
        for low,high in ((3,4),(2,5),(4,20)):
            if h <= low:
                continue
            top = min(h,high)
            via_radius = 2*(acosh(h/low)-acosh(h/top))
            via_angle = 2*(asinh(sqrt(h*h-low*low)/low) - asinh(sqrt(h*h-top*top)/top))
            check(abs(via_angle-via_radius) < 1.e-12, "arc")
            n += 1
    print("DECISIVE: two-sided band length comparisons", n)


if __name__ == "__main__":
    check(sys.argv[1:] in ([], ['--forget-return']), "bad argument")
    apex()
    arc_check()
    p = diagonal()*moment(bool(sys.argv[1:]))/2
    width = F(1,2)
    check(p/width==F(4,3), "folded area")
    print("DECISIVE: per log height and per area divided by y", p, p/width)
