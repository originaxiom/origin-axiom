"""A marked flat torus gives an exact joint-covariant witness of cusp direction.

The observable is the least squared length |(a+m)tau+b+n|²/Im(tau)
over integer m,n. Unimodularity carries the lattice and the mark together.
Its coefficient of y at tau=iy as y tends to infinity is dist(a,Z)^2.
At (g(iy),v) that coefficient therefore uses v*g at the source.
The transformation carrying a source mark FORWARD is v*g^{-1}.
"""
from fractions import Fraction as F
import sys


def carry(v,g):
    a,b=v
    return (a*g[0]+b*g[2],a*g[1]+b*g[3])


def leading(v):
    a=v[0]%1
    return min(a,1-a)**2


def main():
    v=(F(8,30),F(1,30))
    g=(2,1,1,1)
    inverse=(1,-1,-1,2)
    source=carry(v,inverse if "--reverse" in sys.argv else g)
    # Directly at tau'=g(iy), multiplying by (iy+1) gives leading
    # imaginary coefficient 2(a+m)+(b+n); these shifts cover every integer.
    k=(2*v[0]+v[1])%1
    direct=min(k,1-k)**2
    if leading(source)!=direct or carry(source,inverse)!=v:
        print("FAIL cusp transfer uses the wrong inverse"); return 1
    print("DECISIVE: leading squared-length coefficient on the image cusp",direct)
    print("DECISIVE: forward-carried mark at the original cusp gives",leading(carry(v,inverse)))
    return 0


if __name__=="__main__":
    sys.exit(main())
