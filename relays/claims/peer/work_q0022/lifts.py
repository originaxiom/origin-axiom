"""Separate the SU(2) and SO(3) meanings of a lift in the quaternion example.

The peripheral commutator is central in SU(2) and acts trivially on ad.
At the commuting adjoint pair A=diag(1,-1,-1), B=diag(-1,1,-1),
the commutator cocycle is (1-B)u+(A-1)v. Its three rows are independent.
Coboundaries have dimension three (the common invariant space is zero),
so restriction gives H^1(F2;ad) isomorphic to the three boundary values.
The given automorphism fixes [a,b] as a word since [ab,b(ab)]=[ab,b]=[a,b].
Its compensated return therefore acts on these values by the conjugator.
"""
from itertools import permutations, product
import sys


def qmul(q,r):
    a,b,c,d=q
    e,f,g,h=r
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)


def main():
    i,j=(0,1,0,0),(0,0,1,0)
    ai,bj=qmul(i,j),qmul(qmul(j,i),j)
    comm=qmul(qmul(ai,tuple(-v for v in i)),tuple(-v for v in j))
    if comm!=(-1,0,0,0):
        print("FAIL commutator"); return 1
    counts=[0,0]
    for p in permutations(range(3)):
        inversions=sum(p[a]>p[b] for a in range(3) for b in range(a+1,3))
        for signs in product((-1,1),repeat=3):
            if (-1)**inversions*signs[0]*signs[1]*signs[2]!=1:
                continue
            def act(q):
                v=[0,0,0]
                for k in range(3):
                    v[p[k]]=signs[k]*q[k+1]
                return (q[0],*v)
            a,b=act(ai),act(bj)
            if tuple(map(abs,a))!=i or tuple(map(abs,b))!=j:
                continue
            counts[0]+=1
            if "--identify-lifts" in sys.argv:
                a,b=tuple(map(abs,a)),tuple(map(abs,b))
            if a==i and b==j:
                counts[1]+=1
            if len({0,p[0],p[p[0]]})!=3 or signs[0]*signs[1]*signs[2]!=1:
                print("FAIL return is not a positive signed three-cycle"); return 1
    expected=[4,1]
    if counts!=expected:
        print("FAIL adjoint and exact SU(2) transport counts",counts,"expected",expected)
        return 1
    print("DECISIVE: the SU(2) commutator is minus identity")
    print("DECISIVE: adjoint conjugators and exact ordered SU(2)-pair rotations",*counts)
    print("DECISIVE: every adjoint return is a signed three-cycle with product one")
    return 0


if __name__=="__main__":
    sys.exit(main())
