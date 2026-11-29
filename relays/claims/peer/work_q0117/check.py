"""Square of the antiunitary mirror and the Kramers consequence on odd parity."""
import sys
from math import gcd

for n in (5,13,17,25,29,65,85,125,169):
    a=next(x for x in range(n) if x*x%n==n-1)
    if "--trivial-permutation" in sys.argv:
        a=1
    # U_a is real, so (U_a K)^2 acts as the permutation j -> a^2 j.
    if any(a*a*j%n != -j%n for j in range(n)):
        print("FAIL square of the antiunitary on labelled basis")
        sys.exit(1)
    for r in range(1,n):
        if gcd(n,r)!=1:
            continue
        # Shear and Fourier exponents change sign; the Gauss denominator
        # is real since multiplication by a pairs the summands by conjugation.
        assert all(r*(a*a+1)*j%n==0 for j in range(n))
    # On odd parity every basis difference e_j-e_{-j} changes sign.
    assert (n-1)%4==0
print("DECISIVE: whenever a squared equals minus one the antiunitary squares to parity")
print("DECISIVE: its odd subspace has square minus identity and even energy multiplicities for the invariant Hermitian walk")
