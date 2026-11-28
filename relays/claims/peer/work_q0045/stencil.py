"""A regular rank-one analytic map that passes the stated angle criterion."""
from fractions import Fraction as F
import sys


def main():
    h=F(1,100000)
    curvature=0 if "--linear" in sys.argv else 10**6
    # Positive outputs can be exp(t) and exp(K*t^3): these are their logs.
    # t is centered at the test modulus. Duplicate components to reach ten.
    def logs(x,y):
        t=x+2*y
        return (t,curvature*t**3)
    gx=[(a-b)/(2*h) for a,b in zip(logs(h,0),logs(-h,0))]
    gy=[(a-b)/(2*h) for a,b in zip(logs(0,h),logs(0,-h))]
    n0,n1=(gx[0]**2+gy[0]**2),(gx[1]**2+gy[1]**2)
    det=gx[0]*gy[1]-gx[1]*gy[0]
    if min(n0,n1)<=F(1,10**16) or det**2<=F(1,10**6)*n0*n1:
        print("FAIL stencil does not pass the claimed angle threshold"); return 1
    print("DECISIVE: exact squared sine of central-difference rows",det**2/(n0*n1))
    print("DECISIVE: true differential has rank one everywhere by single-coordinate factorization")
    return 0


if __name__=="__main__":
    sys.exit(main())
