"""The lift bit at every k=5 mod 8 rung, and its explicit reversing involution."""
from itertools import product
import sys

def f(v):
    x,y,z = v
    return x*x+y*y+z*z-x*y*z

for a in range(3,6):
    n = 2**a
    for k in range(5,n,8):
        seen = [0,0]
        for v in product(range(n),repeat=3):
            if (f(v)-k)%n:
                continue
            odd = [i for i,x in enumerate(v) if x%2]
            assert len(odd)==1
            i = odd[0]
            w = list(v)
            w[i] = (w[i]+(n if "--full-turn" in sys.argv else n//2))%n
            bit = (f(v)-k)//n%2
            if (f(w)-k)%(2*n) != n*(1-bit):
                print("FAIL lift-bit reversal");sys.exit(1)
            seen[bit] += 1
        assert seen[0]==seen[1]>0
    print("DECISIVE: all leaves 5 mod 8 paired by translating the unique odd coordinate at modulus",n)
# For every a>=3 one odd coordinate x, y,z even: the half-shift changes
# (F-k)/2^a by x-yz/2+2^(a-2), odd. Changing a lift by 2^a leaves
# this parity invariant since the gradient is even. The half-shift is
# involutive modulo 2^a, so it pairs the two classes exactly.
