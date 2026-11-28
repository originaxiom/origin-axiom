"""Peripheral characters of the exterior-square block in the cyclic-four case.

The geometric 13 has one zero label and six opposite pairs of distinct
nonzero labels on the full unipotent plane. The spectator three sees a
half-turn with signs +,--, so the four unipotent-trivial vector entries
have signs 0,0,beta,beta. Odd spinor coefficients see j^2=-1 on the
square of some peripheral element; an odd-order phase cannot cancel it.
All input peripheral data factor through reduction mod 20 (orders 5,2,4).
Both elementary shears of level 20 preserve these data. Their only common
fixed integral vector, even up to sign, is zero. Thus ker(beta) specifies
a mod-two line, and does not pick a unique primitive integral slope.
"""
from itertools import combinations
from math import gcd
import sys


def main():
    points = {(a,b) for a in range(5) for b in range(5)}
    sq = {((a*a+2*b*b)%5,2*a*b%5) for a,b in points}
    for beta in (1,2,3):
        vector = [(a,b,0) for a,b in sq] + [(0,0,0),(0,0,beta),(0,0,beta)]
        totals = [0]*4
        for (a,b,s),(c,d,t) in combinations(vector,2):
            if (a+c)%5==0 and (b+d)%5==0:
                totals[s^t]+=1
        if totals[0]!=8 or totals[beta]!=4 or sum(totals)!=12:
            print("FAIL exterior-square counts",totals)
            return 1
    # Adapt basis to beta(m,l)=m mod 2. The vectors are primitive and
    # congruent mod 20, hence have identical entire peripheral images.
    l0,l1=(0,1),(20,1)
    modulus = 21 if "--change-modulus" in sys.argv else 20
    if any(gcd(*v)!=1 for v in (l0,l1)) or tuple(x%modulus for x in l0)!=tuple(x%modulus for x in l1):
        print("FAIL equal full peripheral residue"); return 1
    print("DECISIVE: for each nonzero beta exterior-square sign multiplicities are 8 at zero and 4 at beta")
    print("DECISIVE: distinct primitive slopes in ker beta coincide modulo 20; determinant",abs(l0[0]*l1[1]-l0[1]*l1[0]))
    return 0


if __name__=="__main__":
    sys.exit(main())
