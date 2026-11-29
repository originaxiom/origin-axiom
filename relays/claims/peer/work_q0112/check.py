"""Leading minor and exact CRT row symmetry on the nonprincipal lattice."""
import sys
from itertools import product

# Coordinates X,Y have denominator 15.  Record q^(k/15) when
# 2 X^2 + X Y + 2 Y^2 = 15 k.  Since this quadratic form is at
# least 3/2 (X^2+Y^2), a box [-12,12]^2 includes every term for k<=12.
limit = 12
series = {(a,b): [0]*(limit+1) for a,b in product(range(3),range(5))}
for j in range(15):
    for x,y in product(range(-12,13),repeat=2):
        if (x-4*j)%15 or (y+j)%15:
            continue
        k, rem = divmod(2*x*x+x*y+2*y*y,15)
        assert rem==0
        if k<=limit:
            series[j%3,j%5][k]+=1
# Swap sends (4,-1) to (-1,4), i.e. eleven times the generator mod 15.
mult = 1 if "--identity-swap" in sys.argv else 11
if (4*mult % 15, -mult % 15) != (14,4):
    print("FAIL action on discriminant generator")
    sys.exit(1)
assert mult%3==2 and mult%5==1
def coeff_product(left,right,k):
    return sum(left[i]*right[k-i] for i in range(k+1))
minor = [coeff_product(series[0,0],series[1,1],k)
         -coeff_product(series[0,1],series[1,0],k) for k in range(limit+1)]
lead = next(i for i,v in enumerate(minor) if v)
assert (lead,minor[lead])==(2,1)
print("DECISIVE: exact isometry exchanges CRT rows one and two and fixes every column")
print("DECISIVE: the two by two minor starts with coefficient 1 at q to the power 2/15")
